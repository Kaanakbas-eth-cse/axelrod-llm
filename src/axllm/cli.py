"""Command line. ``python -m axllm --help`` lists everything."""

import json
from pathlib import Path
from typing import Annotated

import pandas as pd
import typer
from dotenv import load_dotenv

from axllm.config import ModelsFile, MoranConfig, NetworkConfig, TournamentConfig, load

app = typer.Typer(add_completion=False, no_args_is_help=True)
ConfigOption = Annotated[Path, typer.Option("--config", help="YAML configuration file")]
EXPERIMENTS = {
    "controls": "controls.yaml",
    "e1": "e1_tournament.yaml",
    "e2": "e2_noise.yaml",
    "e3": "e3_moran.yaml",
    "e4": "e4_networks.yaml",
    "llm": "llm.yaml",
    "balanced": "balanced.yaml",
    "probes": "probes.yaml",
    "long": "long.yaml",
}


@app.command()
def generate(
    config: ConfigOption = Path("configs/models.yaml"),
    dry_run: Annotated[bool, typer.Option(help="Show calls and cost, then stop")] = False,
    yes: Annotated[bool, typer.Option(help="Skip the confirmation question")] = False,
) -> None:
    """Ask the models for strategies that are not in the cache yet."""
    from axllm.generate import estimate, generate_all

    load_dotenv()
    models = load(config, ModelsFile)
    table = pd.DataFrame(estimate(models))
    typer.echo(table.to_string(index=False))
    if table["usd"].isna().any() and any(m.provider != "mock" for m in models.models):
        typer.echo("Cost unknown for some models: fill in their prices.")
    if dry_run:
        return
    local = ("http://localhost", "http://127.0.0.1")
    paid = any(
        m.provider != "mock" and not (m.base_url or "").startswith(local) for m in models.models
    )
    if paid and not yes:
        typer.confirm("These calls may be billed. Continue?", abort=True)
    metas = generate_all(models)
    valid = sum(m["status"] == "valid" for m in metas)
    typer.echo(f"{len(metas)} generated, {valid} valid")


@app.command(name="top-up")
def top_up(
    config: ConfigOption = Path("configs/models.yaml"),
    plan: Annotated[Path, typer.Option()] = Path("configs/top_up.yaml"),
) -> None:
    """Complete the groups of the third plan. Local models only."""
    from axllm.config import TopUp
    from axllm.generate import top_up as complete

    models = load(config, ModelsFile)
    if any(not (m.base_url or "").startswith("http://localhost") for m in models.models):
        raise typer.BadParameter("top-up has no cost estimate and is limited to local models")
    complete(models, load(plan, TopUp))


@app.command()
def recheck(root: Annotated[Path, typer.Option()] = Path("strategies/llm")) -> None:
    """Apply the corrected checks to rejected programs, next to the original verdict."""
    from axllm.generate import recheck_rejected

    metas = recheck_rejected(root)
    accepted = sum(m["recheck"]["status"] == "valid" for m in metas)
    typer.echo(f"{len(metas)} rejected programs, {accepted} accepted by the corrected checks")


@app.command()
def validate(root: Annotated[Path, typer.Option()] = Path("strategies/llm")) -> None:
    """Check the cached strategies again."""
    from axllm.generate import revalidate

    for meta in revalidate(root):
        name = f"{meta['model']}/{meta['condition']}/{meta['sample_id']}"
        typer.echo(f"{name}: {meta['status']} {meta['reason']}")


def _run_tournament(path: Path) -> Path:
    from axllm import tournament
    from axllm.classify import classify
    from axllm.registry import classical_specs, llm_specs
    from axllm.runinfo import finish, new_run

    config = load(path, TournamentConfig)
    folder = new_run(config)
    matches = tournament.play_tournament(config)
    matches.to_parquet(folder / "matches.parquet", index=False)
    long = tournament.long_format(matches)
    tournament.per_repetition(long).to_csv(folder / "repetitions.csv", index=False)
    tournament.ranking(long).to_csv(folder / "ranking.csv", index=False)
    if len(config.noise) > 1:
        tournament.noise_slopes(long).to_csv(folder / "slopes.csv", index=False)
        tournament.ecology(long).to_csv(folder / "ecology.csv", index=False)
    else:
        specs = classical_specs(config.classical) + llm_specs(config.llm_root)
        classify(specs, config.jobs).to_csv(folder / "behaviour.csv", index=False)
    return finish(folder)


def _run_moran(path: Path) -> Path:
    from axllm.moran import run_moran
    from axllm.runinfo import finish, new_run

    config = load(path, MoranConfig)
    folder = new_run(config)
    run_moran(config).to_csv(folder / "fixation.csv", index=False)
    return finish(folder)


def _run_networks(path: Path) -> Path:
    from axllm.network import run_networks, summarise_invasions, summarise_mixes
    from axllm.runinfo import finish, new_run

    config = load(path, NetworkConfig)
    folder = new_run(config)
    runs, series = run_networks(config)
    runs.to_parquet(folder / "runs.parquet", index=False)
    series.to_parquet(folder / "trajectories.parquet", index=False)
    summarise_invasions(runs).to_csv(folder / "invasions.csv", index=False)
    summarise_mixes(runs).to_csv(folder / "mixes.csv", index=False)
    return finish(folder)


def _run_study(path: Path) -> Path:
    from axllm.config import LLMStudyConfig
    from axllm.llm_study import (
        confirmatory_tests,
        is_pilot,
        median_strategies,
        planned_tests,
        run_study,
    )
    from axllm.runinfo import finish, new_run

    config = load(path, LLMStudyConfig)
    folder = new_run(config)
    study = run_study(config)
    tables = {
        "panel": study.panel,
        "behaviour": study.behaviour,
        "duels": study.duels,
        "invasions": study.invasions,
        "failures": study.failures,
        "tests": planned_tests(study.panel, study.behaviour, config.pilot),
        "confirmatory": confirmatory_tests(study.panel, study.behaviour, study.duels, config.pilot),
        # The median strategies belong to the first plan, so they come from the pilot.
        "medians": median_strategies(
            study.panel[
                [
                    m == "classical" or not config.pilot or is_pilot(s, config.pilot)
                    for m, s in zip(study.panel["model"], study.panel["strategy"], strict=True)
                ]
            ]
        ),  # fmt: skip
    }
    for name, table in tables.items():
        table.to_csv(folder / f"{name}.csv", index=False)
    return finish(folder)


def _run_balanced(path: Path) -> Path:
    from axllm.balanced import primary_tests, sensitivity, strategy_table
    from axllm.config import BalancedConfig
    from axllm.llm_study import run_study
    from axllm.runinfo import finish, new_run

    config = load(path, BalancedConfig)
    folder = new_run(config)
    study = run_study(config)
    table, bar = strategy_table(study.panel, study.behaviour, study.duels)
    tables = {
        "panel": study.panel,
        "behaviour": study.behaviour,
        "duels": study.duels,
        "failures": study.failures,
        "strategies": table,
        "tests": primary_tests(table, bar, config),
        "sensitivity": sensitivity(table, bar, config),
    }
    for name, content in tables.items():
        content.to_csv(folder / f"{name}.csv", index=False)
    return finish(folder)


def _run_probes(path: Path) -> Path:
    from axllm.config import ProbesConfig
    from axllm.followup import run_probes

    return _store(load(path, ProbesConfig), run_probes)


def _run_long(path: Path) -> Path:
    from axllm.config import LongConfig
    from axllm.followup import run_long

    return _store(load(path, LongConfig), run_long)


def _store(config, function) -> Path:
    from axllm.runinfo import finish, new_run

    folder = new_run(config)
    for name, table in function(config).items():
        table.to_csv(folder / f"{name}.csv", index=False, float_format="%.6g")
    return finish(folder)


def _run_controls(path: Path) -> Path:
    from axllm.config import Experiment
    from axllm.controls import run_controls
    from axllm.runinfo import finish, new_run

    config = load(path, Experiment)
    folder = new_run(config)
    text = json.dumps(run_controls(config.jobs), indent=2)
    (folder / "controls.json").write_text(text + "\n", encoding="utf-8")
    return finish(folder)


RUNNERS = {
    "controls": _run_controls,
    "e1": _run_tournament,
    "e2": _run_tournament,
    "e3": _run_moran,
    "e4": _run_networks,
    "llm": _run_study,
    "balanced": _run_balanced,
    "probes": _run_probes,
    "long": _run_long,
}


@app.command()
def run(
    experiment: Annotated[str, typer.Argument(help=" | ".join(EXPERIMENTS))],
    config: Annotated[Path | None, typer.Option("--config")] = None,
) -> None:
    """Run one experiment and store it in results/<name>/<timestamp>/."""
    if experiment not in RUNNERS:
        raise typer.BadParameter(f"choose one of {', '.join(RUNNERS)}")
    path = config or Path("configs/experiments") / EXPERIMENTS[experiment]
    typer.echo(f"{experiment}: {RUNNERS[experiment](path)}")


@app.command()
def figures(
    results: Annotated[Path, typer.Option()] = Path("results"),
    output: Annotated[Path, typer.Option()] = Path("figures"),
) -> None:
    """Draw every figure and write SUMMARY.md from the latest runs."""
    from axllm.plots import draw_all
    from axllm.summary import write_summary

    for path in draw_all(results, output):
        typer.echo(path)
    typer.echo(write_summary(results))


@app.command(name="all")
def run_all(
    config: Annotated[Path, typer.Option("--config", help="Folder of experiment files")] = Path(
        "configs/experiments"
    ),
) -> None:
    """Run every experiment from the cached strategies, then draw the figures."""
    for name, file in EXPERIMENTS.items():
        run(name, config / file)
    figures()
