"""Figures, drawn only from result files. Labels follow the article."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, TwoSlopeNorm
from matplotlib.ticker import FuncFormatter

from axllm.config import NetworkConfig
from axllm.runinfo import latest_run

INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
NEUTRAL = "#b4b4b4"
# One colour per strategy in every figure. The order keeps neighbours distinguishable.
STRATEGY_COLOURS = {
    "TitForTat": COLOURS[0],
    "GTFT": COLOURS[1],
    "WinStayLoseShift": COLOURS[2],
    "Grudger": COLOURS[3],
    "Defector": COLOURS[7],
    "Cooperator": COLOURS[5],
}
SHORT = {
    "TitForTat": "TFT",
    "WinStayLoseShift": "WSLS",
    "TitFor2Tats": "TF2T",
    "SuspiciousTitForTat": "STFT",
    "ZDExtort2": "ZD-Extort2",
    "ZDGTFT2": "ZD-GTFT2",
}
GRAPHS = {
    "von_neumann": "Torus, 4 neighbours",
    "moore": "Torus, 8 neighbours",
    "small_world_0.01": "Small world, p = 0.01",
    "small_world_0.1": "Small world, p = 0.1",
    "scale_free": "Scale-free",
    "complete": "Complete graph",
}
RULES = {
    "imitation": "Imitation",
    "fermi_0.1": "Fermi, β = 0.1",
    "fermi_1": "Fermi, β = 1",
    "fermi_10": "Fermi, β = 10",
}
DIVERGING = LinearSegmentedColormap.from_list("d", ["#dc3c3d", "#efefef", "#1b64be"])
SEQUENTIAL = LinearSegmentedColormap.from_list("s", ["#ffffff", "#9dc8f7", "#257de0", "#0e3d7e"])

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlesize": 9,
        "axes.titlelocation": "left",
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "axes.grid": False,
        "legend.frameon": False,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
    }
)


def short(name: str) -> str:
    return SHORT.get(name, name)


def decimal(value: float, digits: int = 2) -> str:
    return f"{value:.{digits}f}"


def plain_axis(axis, which: str = "both") -> None:
    """Tick labels without trailing zeros."""
    formatter = FuncFormatter(lambda v, _: f"{v:.4g}".replace("-", "−"))
    if which in ("x", "both"):
        axis.xaxis.set_major_formatter(formatter)
    if which in ("y", "both"):
        axis.yaxis.set_major_formatter(formatter)


def strategy_colours(names: list[str]) -> dict[str, str]:
    """Fixed colours for the classical subset, two spare hues, then grey."""
    spare = iter([COLOURS[6], COLOURS[4], *[NEUTRAL] * len(names)])
    return {s: STRATEGY_COLOURS.get(s) or next(spare) for s in names}


def family_colours(models: list[str]) -> dict[str, str]:
    others = sorted(m for m in set(models) if m != "classical")
    return {"classical": NEUTRAL} | dict(zip(others, COLOURS, strict=False))


def _save(figure, output: Path, name: str) -> list[Path]:
    output.mkdir(parents=True, exist_ok=True)
    paths = [output / f"{name}.pdf", output / f"{name}.png"]
    # Fixed metadata keeps the files identical from one run to the next.
    figure.savefig(paths[0], metadata={"CreationDate": None})
    figure.savefig(paths[1])
    plt.close(figure)
    return paths


def _read(run: Path, file: str) -> pd.DataFrame:
    return pd.read_parquet(run / file) if file.endswith("parquet") else pd.read_csv(run / file)


def e1_ranking(run: Path, output: Path) -> list[Path]:
    table = _read(run, "ranking.csv")
    table = table[(table["variant"] == "fixed") & (table["noise"] == 0)].sort_values("score")
    colours = family_colours(table["model"].tolist())
    figure, axis = plt.subplots(figsize=(5.6, 0.6 + 0.21 * len(table)))
    y = np.arange(len(table))
    axis.hlines(y, table["score_low"], table["score_high"], color=MUTED, lw=1)
    axis.scatter(table["score"], y, s=34, c=[colours[m] for m in table["model"]], zorder=3)
    axis.set_yticks(y, [short(s) for s in table["strategy"]])
    for position, value, high in zip(y, table["score"], table["score_high"], strict=True):
        axis.annotate(decimal(value), (high, position), (7, 0), textcoords="offset points",
                      va="center", fontsize=7.5, color=MUTED)  # fmt: skip
    axis.set_xlabel("Mean payoff per round (ε = 0)")
    plain_axis(axis, "x")
    axis.tick_params(axis="y", length=0)
    axis.grid(axis="x", color=GRID, lw=0.6)
    axis.set_axisbelow(True)
    axis.margins(x=0.1)
    if len(colours) > 1:
        for model, colour in colours.items():
            label = "reference" if model == "classical" else model
            axis.scatter([], [], s=34, c=colour, label=label)
        axis.legend(loc="lower right")
    return _save(figure, output, "e1_ranking")


def e2_noise(run: Path, output: Path) -> list[Path]:
    """One panel per highlighted strategy or LLM group, the others in grey behind it."""
    table = _read(run, "ranking.csv")
    table = table[table["variant"] == "fixed"]
    classical = table[table["model"] == "classical"]
    wide = classical.pivot(index="noise", columns="strategy", values="score")
    panels = [
        ("TitForTat", wide["TitForTat"]),
        ("GTFT", wide["GTFT"]),
        ("WinStayLoseShift", wide["WinStayLoseShift"]),
        ("Grudger", wide["Grudger"]),
        ("TitFor2Tats", wide["TitFor2Tats"]),
        ("ZDGTFT2", wide["ZDGTFT2"]),
    ]
    llm = table[table["model"] != "classical"]
    for key, group in llm.groupby(["model", "condition"]):
        panels.append((" ".join(key), group.groupby("noise")["score"].median()))
    rows = int(np.ceil(len(panels) / 3))
    figure, axes = plt.subplots(
        rows, 3, figsize=(6.8, 1.9 * rows), sharex=True, sharey=True, squeeze=False
    )
    for axis, (name, line) in zip(axes.flat, panels, strict=False):
        axis.plot(100 * wide.index, wide.to_numpy(), color="#d9d9d9", lw=0.8)
        axis.plot(100 * line.index, line.to_numpy(), color=COLOURS[0], lw=2, marker="o", ms=4)
        axis.set_title(short(name))
        axis.grid(axis="y", color=GRID, lw=0.6)
        plain_axis(axis)
    for axis in list(axes.flat)[len(panels) :]:
        axis.set_visible(False)
    figure.supxlabel("Noise ε (%)", fontsize=8.5)
    figure.supylabel("Mean payoff per round", fontsize=8.5)
    figure.tight_layout()
    return _save(figure, output, "e2_noise")


def tournament_versus_evolution(e2: Path, e3: Path, output: Path) -> list[Path]:
    """Tit for Tat, its forgiving variant and WSLS, judged in three ways."""
    ranking, ecology = _read(e2, "ranking.csv"), _read(e2, "ecology.csv")
    fixation = _read(e3, "fixation.csv")
    n = yaml.safe_load((e3 / "config.yaml").read_text(encoding="utf-8"))["population"]
    names = ["TitForTat", "GTFT", "WinStayLoseShift"]
    figure, axes = plt.subplots(1, 3, figsize=(6.8, 2.5))
    for name in names:
        colour = STRATEGY_COLOURS[name]
        line = ranking[(ranking["strategy"] == name) & (ranking["variant"] == "fixed")]
        axes[0].plot(100 * line["noise"], line["score"], color=colour, lw=2, marker="o", ms=4)
        line = ecology[ecology["strategy"] == name]
        axes[1].plot(100 * line["noise"], line["self_score"], color=colour, lw=2, marker="o",
                     ms=4, label=short(name))  # fmt: skip
    for name in names[1:]:
        for mutant, resident, style in ((name, names[0], "-"), (names[0], name, (0, (4, 2)))):
            line = fixation[(fixation["mutant"] == mutant) & (fixation["resident"] == resident)]
            x, y = 100 * line["noise"], n * line["fixation"]
            axes[2].plot(x, y, color=STRATEGY_COLOURS[name], lw=2, ls=style, marker="o", ms=4)
            axes[2].fill_between(x, n * line["low"], n * line["high"], lw=0, alpha=0.12,
                                 color=STRATEGY_COLOURS[name])  # fmt: skip
    axes[2].axhline(1, color=MUTED, lw=1, ls=(0, (6, 4)))
    axes[2].annotate("neutral", (10, 1), (0, 3), textcoords="offset points", ha="right",
                     fontsize=7, color=MUTED)  # fmt: skip
    axes[2].plot([], [], color=INK, lw=1.5, label="invades TFT")
    axes[2].plot([], [], color=INK, lw=1.5, ls=(0, (4, 2)), label="invaded by TFT")
    titles = ("a. Tournament, 14 opponents", "b. Against its copy", "c. Duel, fixation × N")
    for axis, title in zip(axes, titles, strict=True):
        axis.set_title(title)
        axis.set_xlabel("Noise ε (%)")
        axis.grid(axis="y", color=GRID, lw=0.6)
        plain_axis(axis)
    axes[0].set_ylabel("Mean payoff per round")
    axes[2].set_ylim(0, None)
    handles, labels = axes[1].get_legend_handles_labels()
    more, text = axes[2].get_legend_handles_labels()
    figure.legend(handles + more, labels + text, ncols=5, loc="lower center",
                  bbox_to_anchor=(0.5, -0.08))  # fmt: skip
    figure.tight_layout()
    return _save(figure, output, "tournament_evolution")


def e3_heatmap(run: Path, output: Path) -> list[Path]:
    """Fixation probability times N: 1 is neutral, colours on a log scale."""
    table = _read(run, "fixation.csv")
    config = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))
    n = config["population"]
    levels = [e for e in (0.0, 0.05) if e in set(table["noise"])]
    size = table["mutant"].nunique()
    side = max(3.2, 0.2 * size + 0.8)
    figure, axes = plt.subplots(1, len(levels), figsize=(side * len(levels), side), squeeze=False)
    order = (
        table[table["noise"] == levels[0]].groupby("resident")["fixation"].mean().sort_values()
    ).index
    for column, (axis, noise) in enumerate(zip(axes.flat, levels, strict=True)):
        wide = table[table["noise"] == noise].pivot(
            index="mutant", columns="resident", values="fixation"
        )
        wide = wide.loc[order, order]
        values = np.log10(np.clip(wide.to_numpy() * n, 0.02, None))
        image = axis.imshow(values, cmap=DIVERGING, norm=TwoSlopeNorm(0, -1.7, np.log10(n)))
        names = [short(s) for s in order]
        axis.set_xticks(range(size), names, rotation=90)
        axis.set_yticks(range(size), names if column == 0 else [])
        axis.tick_params(length=0)
        axis.set_xlabel("Resident")
        axis.set_title(f"ε = {decimal(noise)}")
        for spine in axis.spines.values():
            spine.set_visible(False)
    axes[0, 0].set_ylabel("Mutant")
    bar = figure.colorbar(image, ax=axes, shrink=0.7, pad=0.02)
    bar.set_ticks([-1.7, -1, 0, 1, np.log10(n)], labels=["0", "0.1", "1", "10", str(n)])
    bar.set_label("Fixation probability × N")
    bar.outline.set_visible(False)
    return _save(figure, output, "e3_fixation")


def e4_shares(run: Path, output: Path, rule: str = "fermi_1") -> list[Path]:
    """Mean share of each type over time, by graph (columns) and noise (rows)."""
    table = _read(run, "trajectories.parquet")
    table = table[(table["rule"] == rule) & (table["payoff"] == "mean")]
    graphs = [g for g in GRAPHS if g in set(table["graph"])]
    noises = sorted(table["noise"].unique())
    figure, axes = plt.subplots(
        len(noises), len(graphs), figsize=(1.45 * len(graphs), 1.6 * len(noises)),
        sharex=True, sharey=True, squeeze=False,
    )  # fmt: skip
    names = list(dict.fromkeys(table["strategy"]))
    colours = strategy_colours(names)
    for i, noise in enumerate(noises):
        for j, graph in enumerate(graphs):
            axis = axes[i, j]
            part = table[(table["noise"] == noise) & (table["graph"] == graph)]
            for name in names:
                line = part[part["strategy"] == name]
                axis.plot(line["generation"] + 1, 100 * line["share"], color=colours[name], lw=1.5,
                          label=short(name))  # fmt: skip
            axis.set_xscale("log")
            axis.grid(axis="y", color=GRID, lw=0.6)
            if i == 0:
                axis.set_title(GRAPHS[graph].replace(", ", "\n"), fontsize=7.5)
            if j == 0:
                axis.set_ylabel(f"ε = {decimal(noise)}\nShare (%)")
    figure.supxlabel("Generation + 1 (log scale)", fontsize=8.5)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    figure.legend(handles, labels, ncols=6, loc="lower center", bbox_to_anchor=(0.5, -0.06))
    figure.tight_layout()
    return _save(figure, output, "e4_shares")


def e4_invasions(run: Path, output: Path) -> list[Path]:
    """Final share of reciprocators seeded in a population of defectors."""
    table = _read(run, "invasions.csv")
    table = table[(table["resident"] == "Defector") & (table["payoff"] == "mean")]
    graphs = [g for g in GRAPHS if g in set(table["graph"])]
    rules = [r for r in RULES if r in set(table["rule"])]
    noises = sorted(table["noise"].unique())
    invaders = list(dict.fromkeys(table["invader"]))
    figure, axes = plt.subplots(
        len(noises), len(rules),
        figsize=(1.75 * len(rules) + 0.6, (0.21 * len(invaders) + 0.55) * len(noises) + 0.6),
        squeeze=False,
    )  # fmt: skip
    for i, noise in enumerate(noises):
        for j, rule in enumerate(rules):
            axis = axes[i, j]
            part = table[(table["noise"] == noise) & (table["rule"] == rule)]
            wide = part.pivot(index="invader", columns="graph", values="share")
            wide = 100 * wide.loc[invaders, graphs]
            axis.imshow(wide, cmap=SEQUENTIAL, vmin=0, vmax=100, aspect="auto")
            for (r, c), value in np.ndenumerate(wide.to_numpy()):
                axis.text(c, r, f"{value:.0f}", ha="center", va="center", fontsize=6,
                          color="white" if value > 45 else INK)  # fmt: skip
            labels = [g.replace("Torus, ", "").replace(" graph", "").replace("Small world", "SW")
                      for g in map(GRAPHS.get, graphs)]  # fmt: skip
            bottom = i == len(noises) - 1
            axis.set_xticks(range(len(graphs)), labels if bottom else [], rotation=90)
            axis.set_yticks(range(len(invaders)), map(short, invaders) if j == 0 else [])
            axis.tick_params(length=0)
            for spine in axis.spines.values():
                spine.set_visible(False)
            if i == 0:
                axis.set_title(RULES[rule])
            if j == 0:
                axis.set_ylabel(f"ε = {decimal(noise)}")
    figure.tight_layout()
    return _save(figure, output, "e4_invasions")


def e4_snapshots(run: Path, output: Path, noise: float = 0.01) -> list[Path]:
    """Two runs replayed from their stored seeds on the Moore torus, at several times.

    Top: Tit for Tat invading defectors. Bottom: six types mixed at random.
    """
    from axllm.network import build_graph, evolve, invader_nodes, select_specs
    from axllm.payoff_matrix import compute_payoffs
    from axllm.seeds import derive_seed

    config = NetworkConfig(**yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8")))
    specs = select_specs(config)  # the same types as the run being replayed
    names = [s.id for s in specs]
    palette = strategy_colours(names)
    payoffs = compute_payoffs(specs, noise, config.turns, config.payoff_repetitions, config.jobs)
    graph = build_graph("moore", config.nodes, derive_seed(config.name, "moore", 0))
    side = int(round(config.nodes**0.5))
    label = [config.name, noise, "moore", "fermi_1", "mean"]

    seed_invasion = derive_seed(*label, "invasion", "TitForTat", "Defector", 0)
    start_invasion = np.ones(graph.n, int)
    start_invasion[invader_nodes("moore", graph, config.invaders)] = 0
    seed_mix = derive_seed(*label, "mix", "", "", 0)
    balanced = np.arange(graph.n) % len(names)
    start_mix = np.random.default_rng(seed_mix).permutation(balanced)
    rows = [
        ("Invasion", [0, 5, 15, 30, 60], ["TitForTat", "Defector"], start_invasion, seed_invasion),
        ("Mixture", [0, 20, 80, 250, 500], names, start_mix, seed_mix),
    ]
    figure, axes = plt.subplots(2, 5, figsize=(6.8, 3.2))
    for row, (title, times, kinds, start, seed) in enumerate(rows):
        index = [names.index(k) for k in kinds]
        block = np.ix_(index, index)
        colours = ListedColormap([palette[k] for k in kinds])
        for axis, time in zip(axes[row], times, strict=True):
            # The random stream does not depend on the horizon, so a shorter run is a prefix.
            types = start
            if time:
                types = evolve(
                    graph, start, payoffs.mean[block], payoffs.coop[block], 1.0, time, seed
                )[0]
            axis.imshow(types.reshape(side, side), cmap=colours, vmin=-0.5, vmax=len(kinds) - 0.5)
            axis.set_xticks([])
            axis.set_yticks([])
            for spine in axis.spines.values():
                spine.set_visible(False)
            axis.set_title(f"generation {time}", fontsize=7.5)
        axes[row, 0].set_ylabel(title)
    handles = [plt.Rectangle((0, 0), 1, 1, color=palette[n]) for n in names]
    figure.legend(handles, map(short, names), ncols=6, loc="lower center",
                  bbox_to_anchor=(0.5, -0.06), handlelength=1)  # fmt: skip
    figure.tight_layout(h_pad=0.6, w_pad=0.4)
    return _save(figure, output, "e4_snapshots")


def _sample(run: Path, table: pd.DataFrame, pilot_wanted: bool) -> pd.DataFrame:
    """Generated rows of the pilot, or of the second sample; references are kept."""
    from axllm.llm_study import is_pilot

    pilot = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8")).get("pilot") or {}
    if not pilot:
        return table if pilot_wanted else table.iloc[0:0]
    keep = [m == "classical" or is_pilot(s, pilot) == pilot_wanted
            for m, s in zip(table["model"], table["strategy"], strict=True)]  # fmt: skip
    return table[keep]


def llm_overview(run: Path, output: Path) -> list[Path]:
    """Every pilot strategy as a point, by model (rows) and condition."""
    from axllm.llm_study import slopes

    panel, behaviour = _read(run, "panel.csv"), _read(run, "behaviour.csv")
    panel = _sample(run, panel, True)
    table = slopes(panel).merge(panel[panel["noise"] == 0][["strategy", "score"]], on="strategy")
    references = table[table["model"] == "classical"].set_index("strategy")
    table = table.merge(behaviour[["strategy", "distance_to_tft"]], on="strategy")
    measures = [
        ("score", "a. Payoff without noise"),
        ("slope", "b. Slope against ε"),
        ("distance_to_tft", "c. Distance to TFT"),
    ]
    return _strategy_points(table, references, measures, output, "llm_overview")


def llm_levels(run: Path, output: Path) -> list[Path]:
    """Second sample: the three levels of robustness at 5% noise."""
    panel = _sample(run, _read(run, "panel.csv"), False)
    if not (panel["model"] != "classical").any():
        return []
    at = panel[panel["noise"] == 0.05]
    duels = _read(run, "duels.csv")
    mutant = duels[(duels["noise"] == 0.05) & (duels["opponent"] == "GTFT")]
    table = at.merge(mutant[["strategy", "invaded"]], on="strategy", how="left")
    references = at[at["model"] == "classical"].set_index("strategy")[["score", "self_score"]]
    references["invaded"] = np.nan
    references.loc["GTFT", "invaded"] = 1 / 20  # a neutral mutant
    measures = [
        ("score", "a. Against the references"),
        ("self_score", "b. Against its own copy"),
        ("invaded", "c. Taken over by GTFT"),
    ]
    table = table[table["model"] != "classical"]
    models = sorted(table["model"].unique())
    figure, axes = plt.subplots(1, 3, figsize=(6.8, 0.5 * len(models) + 1.1))
    shift = np.random.default_rng(0)
    for j, (axis, (column, title)) in enumerate(zip(axes, measures, strict=True)):
        for k, model in enumerate(models):
            part = table[table["model"] == model]
            neutral = part["condition"] == "P0"
            for rows, colour, order in (
                (part[~neutral], NEUTRAL, 2),
                (part[neutral], COLOURS[0], 3),
            ):
                y = k + shift.uniform(-0.26, 0.26, len(rows))
                axis.scatter(rows[column], y, s=11, color=colour, alpha=0.75, lw=0, zorder=order)
            if neutral.any():
                middle = part.loc[neutral, column].median()
                axis.plot([middle] * 2, [k - 0.4, k + 0.4], color=INK, lw=1.8, zorder=4)
        axis.set_title(title)
        _reference_lines(axis, references, column)
        axis.set_yticks(range(len(models)), models if j == 0 else [])
        axis.set_ylim(len(models) - 0.5, -0.5)
        axis.tick_params(axis="y", length=0)
        axis.grid(axis="x", color=GRID, lw=0.6)
        axis.set_axisbelow(True)
        plain_axis(axis, "x")
    handles, labels = axes[0].get_legend_handles_labels()
    dot = {"ls": "", "marker": "o", "ms": 4}
    handles += [plt.Line2D([], [], color=COLOURS[0], **dot),
                plt.Line2D([], [], color=NEUTRAL, **dot),
                plt.Line2D([], [], color=INK, lw=1.8)]  # fmt: skip
    figure.legend(handles, [*labels, "P0", "P1 to P4", "median of P0"], ncols=5,
                  loc="upper center", bbox_to_anchor=(0.5, 0.02))  # fmt: skip
    figure.tight_layout()
    return _save(figure, output, "llm_levels")


def llm_models(run: Path, output: Path) -> list[Path]:
    """Third sample: each model on its own, with a 95% interval for its median."""
    from axllm.balanced import MEASURES, fresh_sample, model_level
    from axllm.config import BalancedConfig

    config = BalancedConfig(**yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8")))
    table, tests = _read(run, "strategies.csv"), _read(run, "tests.csv")
    bar = tests.drop_duplicates("measure").set_index("measure")["median_second"]
    levels = model_level(table, bar, config)
    once = fresh_sample(table, config).drop_duplicates(["model", "behaviour_id"])
    titles = ("a. Against the references", "b. Against its own copy", "c. Taken over by GTFT")
    figure, axes = plt.subplots(1, 3, figsize=(6.8, 0.5 * len(levels) + 1.1))
    shift = np.random.default_rng(0)
    for j, (axis, measure, title) in enumerate(zip(axes, MEASURES, titles, strict=True)):
        for k, (model, level) in enumerate(levels.items()):
            values = once.loc[once["model"] == model, measure]
            y = k + 0.18 + shift.uniform(-0.14, 0.14, len(values))
            axis.scatter(values, y, s=10, color=COLOURS[0], alpha=0.55, lw=0, zorder=2)
            part = level[measure]
            axis.plot([part["low"], part["high"]], [k - 0.22] * 2, color=INK, lw=1.8, zorder=3)
            axis.scatter([part["median"]], [k - 0.22], s=24, color=INK, zorder=4)
        axis.axvline(bar[measure], lw=1.5, color=STRATEGY_COLOURS["GTFT"], ls=(0, (4, 2)))
        axis.set_title(title)
        axis.set_yticks(range(len(levels)), list(levels) if j == 0 else [])
        axis.set_ylim(len(levels) - 0.5, -0.5)
        axis.tick_params(axis="y", length=0)
        axis.grid(axis="x", color=GRID, lw=0.6)
        axis.set_axisbelow(True)
        plain_axis(axis, "x")
    handles = [
        plt.Line2D([], [], color=STRATEGY_COLOURS["GTFT"], lw=1.5, ls=(0, (4, 2))),
        plt.Line2D([], [], color=INK, lw=1.8, marker="o", ms=4.5),
        plt.Line2D([], [], color=COLOURS[0], lw=0, marker="o", ms=3.5, alpha=0.55),
    ]
    names = ["GTFT (neutral value 1/20 in c)", "median, 95% interval", "one behaviour"]
    figure.legend(handles, names, ncols=3, loc="lower center", bbox_to_anchor=(0.5, -0.06))
    figure.tight_layout()
    return _save(figure, output, "llm_models")


def _reference_lines(axis, references, column: str) -> None:
    if column in references:
        for ref in ("TitForTat", "GTFT"):
            if pd.notna(references.loc[ref, column]):
                axis.axvline(references.loc[ref, column], lw=1.5, label=short(ref),
                             color=STRATEGY_COLOURS[ref], ls=(0, (4, 2)))  # fmt: skip


def _strategy_points(table, references, measures, output: Path, name: str) -> list[Path]:
    models = sorted(table["model"].unique())
    conditions = sorted(table["condition"].unique())
    figure, axes = plt.subplots(
        len(models), 3, figsize=(6.8, 1.75 * len(models) + 0.3), sharex="col", squeeze=False
    )
    shift = np.random.default_rng(0)
    for i, model in enumerate(models):
        for j, (column, title) in enumerate(measures):
            axis = axes[i, j]
            for k, condition in enumerate(conditions):
                part = table[(table["model"] == model) & (table["condition"] == condition)]
                y = k + shift.uniform(-0.2, 0.2, len(part))
                axis.scatter(part[column], y, s=16, color=COLOURS[0], alpha=0.65, lw=0)
                if len(part):
                    axis.plot([part[column].median()] * 2, [k - 0.36, k + 0.36], color=INK, lw=1.5)
            _reference_lines(axis, references, column)
            axis.set_yticks(range(len(conditions)), conditions if j == 0 else [])
            axis.set_ylim(len(conditions) - 0.5, -0.5)
            axis.tick_params(axis="y", length=0)
            axis.grid(axis="x", color=GRID, lw=0.6)
            axis.set_axisbelow(True)
            plain_axis(axis, "x")
            if i == 0:
                axis.set_title(title)
        axes[i, 0].set_ylabel(model)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    handles.append(plt.Line2D([], [], color=INK, lw=1.5))
    figure.legend(handles, [*labels, "median of the group"], ncols=3, loc="lower center",
                  bbox_to_anchor=(0.5, -0.06))  # fmt: skip
    figure.tight_layout()
    return _save(figure, output, name)


def rejection_rates(strategies: Path, output: Path) -> list[Path]:
    from axllm.summary import read_metas

    metas = read_metas(strategies)
    if metas.empty:
        return []
    metas["rejected_first"] = metas["first_reason"] != ""
    wide = metas.groupby(["condition", "model"])["rejected_first"].mean().unstack() * 100
    figure, axis = plt.subplots(figsize=(5, 2.6))
    width = 0.8 / len(wide.columns)
    for k, model in enumerate(wide.columns):
        x = np.arange(len(wide)) + (k - (len(wide.columns) - 1) / 2) * width
        axis.bar(x, wide[model], width * 0.9, color=COLOURS[k], label=model)
    axis.set_xticks(range(len(wide)), wide.index)
    axis.set_ylabel("Rejected at first attempt (%)")
    axis.grid(axis="y", color=GRID, lw=0.6)
    axis.set_axisbelow(True)
    axis.legend(ncols=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=7)
    return _save(figure, output, "rejections")


def draw_all(results: Path, output: Path) -> list[Path]:
    """Draw what the available runs allow."""
    drawn: list[Path] = []
    jobs = {
        "e1": [e1_ranking],
        "e2": [e2_noise],
        "e3": [e3_heatmap],
        "e4": [e4_shares, e4_invasions, e4_snapshots],
    }
    for name, functions in jobs.items():
        run = latest_run(name, results)
        for function in functions if run else []:
            drawn += function(run, output)
    e2, e3 = latest_run("e2", results), latest_run("e3", results)
    if e2 and e3:
        drawn += tournament_versus_evolution(e2, e3, output)
    run = latest_run("llm", results)
    if run:
        drawn += llm_overview(run, output)
        drawn += llm_levels(run, output)
        config = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))
        drawn += rejection_rates(Path(config["llm_root"]), output)
    run = latest_run("balanced", results)
    if run:
        drawn += llm_models(run, output)
    return drawn
