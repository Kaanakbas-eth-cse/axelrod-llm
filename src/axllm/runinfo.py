"""Result folders that record how they were produced."""

import json
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

from axllm.config import Experiment

ROOT = Path(__file__).resolve().parents[2]


def _git(*args: str) -> str:
    done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return done.stdout.strip()


def new_run(config: Experiment) -> Path:
    """Create results/<name>/<timestamp>/ with the configuration and environment."""
    folder = Path(config.results_root) / config.name / datetime.now().strftime("%Y%m%d-%H%M%S")
    folder.mkdir(parents=True)
    text = yaml.safe_dump(config.model_dump(), sort_keys=False, allow_unicode=True)
    (folder / "config.yaml").write_text(text, encoding="utf-8", newline="\n")
    freeze = subprocess.run(
        [sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True
    ).stdout.splitlines()
    info = {
        "git_commit": _git("rev-parse", "HEAD"),
        # Results and figures are outputs; only changes to inputs matter here.
        "uncommitted_code": bool(_git("status", "--porcelain", "src", "configs", "strategies")),
        "python": platform.python_version(),
        "platform": platform.system(),
        "seeds": "derived from experiment, pair, noise level and repetition (axllm.seeds)",
        # Editable and local installs would leak paths of the machine.
        "packages": [p for p in freeze if "==" in p],
    }
    (folder / "run.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    return folder


def latest_run(name: str, root: str | Path = "results") -> Path | None:
    """Most recent complete run of an experiment, if any."""
    runs = sorted(p.parent for p in Path(root).glob(f"{name}/*/DONE"))
    return runs[-1] if runs else None


def finish(folder: Path) -> Path:
    (folder / "DONE").write_text("", encoding="utf-8")
    return folder
