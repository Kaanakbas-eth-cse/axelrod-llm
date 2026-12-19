"""Ask models for strategies, once, and keep everything they answer."""

import hashlib
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import yaml

from axllm.config import ModelConfig, ModelsFile, TopUp
from axllm.extract import ExtractionError, extract_code
from axllm.providers import Provider, ProviderRefusal, make_provider
from axllm.seeds import derive_seed
from axllm.validate import Verdict, validate_source

PROMPTS = Path(__file__).resolve().parents[2] / "configs" / "prompts.yaml"
CHARS_PER_TOKEN = 3.0  # cautious for text and code


@dataclass(frozen=True)
class Job:
    model: ModelConfig
    condition: str
    index: int

    @property
    def sample_id(self) -> str:
        return f"s{self.index:02d}"

    def folder(self, root: str | Path) -> Path:
        return Path(root) / self.model.name / self.condition / self.sample_id


def read_prompts() -> dict:
    return yaml.safe_load(PROMPTS.read_text(encoding="utf-8"))


def build_prompt(condition: str, noise: float) -> str:
    prompts = read_prompts()
    if condition == "P4":
        return prompts["disguised"]
    addition = prompts["conditions"][condition].replace("{NOISE}", f"{noise:g}")
    return prompts["base"].replace("{CONDITION}", addition)


def write_json(path: Path, data: dict) -> None:
    text = json.dumps(data, indent=2, ensure_ascii=False)
    path.write_text(text + "\n", encoding="utf-8", newline="\n")


def pending_jobs(config: ModelsFile) -> list[Job]:
    """Everything not yet in the cache. A completed folder is never regenerated."""
    jobs = [
        Job(model, condition, index)
        for model in config.models
        for condition in config.generation.conditions
        for index in range(model.samples_per_condition or config.generation.samples_per_condition)
    ]
    return [j for j in jobs if not (j.folder(config.output_root) / "meta.json").exists()]


def estimate(config: ModelsFile) -> list[dict]:
    """Calls and cost per model: the minimum, and the worst case with every retry used."""
    gen = config.generation
    rows = []
    jobs = pending_jobs(config)
    for model in config.models:
        mine = [j for j in jobs if j.model.name == model.name]
        characters = sum(len(build_prompt(j.condition, gen.announced_noise)) for j in mine)
        tokens_in = int(characters / CHARS_PER_TOKEN)
        tokens_out = len(mine) * gen.expected_output_tokens
        cost = None
        if model.usd_per_mtok_input is not None and model.usd_per_mtok_output is not None:
            cost = (
                tokens_in * model.usd_per_mtok_input + tokens_out * model.usd_per_mtok_output
            ) / 1e6
        rows.append(
            {
                "model": model.name,
                "model_id": model.model_id,
                "calls": len(mine),
                "max_calls": len(mine) * (1 + gen.max_retries),
                "usd": cost,
                "max_usd": None if cost is None else cost * (1 + gen.max_retries),
            }
        )
    return rows


def generate_one(job: Job, provider: Provider, config: ModelsFile) -> dict:
    """Generate, validate and store one strategy. Every attempt is kept and counted."""
    gen = config.generation
    folder = job.folder(config.output_root)
    folder.mkdir(parents=True, exist_ok=True)
    prompt = build_prompt(job.condition, gen.announced_noise)
    retry_text = read_prompts()["retry"]
    temperature = gen.temperature if job.model.send_temperature else None
    request, log = prompt, []
    for attempt in range(1 + gen.max_retries):
        seed = job.index if attempt == 0 else derive_seed(job.index, attempt) % 2**31
        response, code = "", ""
        try:
            response = provider.complete("", request, temperature, seed)
            code = extract_code(response)
            (folder / "strategy.py").write_text(code, encoding="utf-8", newline="\n")
            verdict = validate_source(folder / "strategy.py", job.condition)
        except (ExtractionError, ProviderRefusal) as error:
            verdict = Verdict(False, str(error))
        name = f"raw_response_attempt{attempt + 1}.txt"
        (folder / name).write_text(response, encoding="utf-8", newline="\n")
        log.append(
            {"reason": verdict.reason, "detail": verdict.detail, "usage": dict(provider.usage)}
        )
        if verdict.valid or verdict.reason == "refusal":
            break
        request = prompt + retry_text.replace("{REASON}", verdict.detail or verdict.reason)
    (folder / "raw_response.txt").write_text(response, encoding="utf-8", newline="\n")
    meta = {
        "model": job.model.name,
        "model_id": job.model.model_id,
        "provider": job.model.provider,
        "condition": job.condition,
        "sample_id": job.sample_id,
        "prompt": prompt,
        "temperature": temperature,
        "effort": job.model.effort,
        "announced_noise": gen.announced_noise if job.condition == "P3" else None,
        "timestamp": datetime.now(UTC).isoformat(timespec="seconds"),
        "sha256": hashlib.sha256(code.encode()).hexdigest() if code else None,
        "status": "valid" if verdict.valid else "rejected",
        "reason": verdict.reason,
        "detail": verdict.detail,
        "ms_per_move": verdict.ms_per_move,
        "attempts": len(log),
        "corrected": verdict.valid and len(log) > 1,
        "attempt_log": log,
    }
    write_json(folder / "meta.json", meta)  # last: its presence marks the folder complete
    return meta


def generate_all(config: ModelsFile) -> list[dict]:
    for model in config.models:
        if "<" in model.model_id:
            raise ValueError(f"fill in model_id for '{model.name}' in the models file")
    providers = {
        m.name: make_provider(
            m.provider,
            m.model_id,
            effort=m.effort,
            base_url=m.base_url,
            api_key_env=m.api_key_env,
        )
        for m in config.models
    }
    return [generate_one(j, providers[j.model.name], config) for j in pending_jobs(config)]


def is_usable(meta: dict) -> bool:
    """Valid when generated, or accepted by the corrected checks of the third plan."""
    return "valid" in (meta["status"], meta.get("recheck", {}).get("status"))


def recheck_rejected(root: str | Path) -> list[dict]:
    """Apply the corrected checks to the last program of each rejected answer. The original
    verdict is kept, because the second analysis plan rests on it."""
    metas = []
    for path in sorted(Path(root).glob("*/*/*/meta.json")):
        meta = json.loads(path.read_text(encoding="utf-8"))
        if meta["status"] == "valid" or not meta["sha256"]:
            continue
        verdict = validate_source(path.parent / "strategy.py", meta["condition"])
        meta["recheck"] = {
            "status": "valid" if verdict.valid else "rejected",
            "reason": verdict.reason,
            "detail": verdict.detail,
        }
        write_json(path, meta)
        metas.append(meta)
    return metas


def top_up(config: ModelsFile, plan: TopUp) -> None:
    """Ask for more answers until every group holds enough usable programs, or the cap."""
    for model in config.models:
        provider = make_provider(
            model.provider,
            model.model_id,
            effort=model.effort,
            base_url=model.base_url,
            api_key_env=model.api_key_env,
        )
        for condition, target in plan.targets.items():
            fresh = condition in plan.fresh_conditions
            first = plan.first_index if fresh else plan.pilot.get(model.name, 0)
            usable = 0
            for index in range(first, plan.max_index):
                job = Job(model, condition, index)
                path = job.folder(config.output_root) / "meta.json"
                if path.exists():
                    meta = json.loads(path.read_text(encoding="utf-8"))
                else:
                    meta = generate_one(job, provider, config)
                usable += is_usable(meta)
                if usable >= target:
                    break
            print(f"{model.name} {condition}: {usable} usable, up to s{index:02d}", flush=True)


def revalidate(root: str | Path) -> list[dict]:
    """Run validation again on cached code and record the new verdict."""
    metas = []
    for path in sorted(Path(root).glob("*/*/*/meta.json")):
        meta = json.loads(path.read_text(encoding="utf-8"))
        if meta["sha256"]:
            verdict = validate_source(path.parent / "strategy.py", meta["condition"])
            meta |= {
                "status": "valid" if verdict.valid else "rejected",
                "reason": verdict.reason,
                "detail": verdict.detail,
                "ms_per_move": verdict.ms_per_move,
                "corrected": verdict.valid and meta["attempts"] > 1,
            }
            write_json(path, meta)
        metas.append(meta)
    return metas
