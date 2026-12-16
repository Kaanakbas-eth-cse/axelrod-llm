"""Write results/SUMMARY.md and article/numbers.json from the latest complete runs.

The article reads its numbers from that file, so none of them is typed by hand.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from axllm.analysis import compare_groups
from axllm.plots import GRAPHS, RULES, decimal, short
from axllm.runinfo import latest_run

NUMBERS = Path("article/numbers.json")


def read_metas(root: str | Path) -> pd.DataFrame:
    rows = []
    for path in sorted(Path(root).glob("*/*/*/meta.json")):
        meta = json.loads(path.read_text(encoding="utf-8"))
        keep = ("model", "condition", "sample_id", "status", "reason", "attempts", "corrected")
        rows.append({k: meta[k] for k in keep} | {"first_reason": meta["attempt_log"][0]["reason"]})
    return pd.DataFrame(rows)


HEADERS = {
    "graph": "Graphe", "payoff": "Gain", "rule": "Règle", "noise": "ε", "strategy": "Stratégie",
    "nearest": "Plus proche", "distance": "Distance", "distance_to_tft": "Distance à TFT",
    "nice": "Gentille", "provocable": "Rancunière", "forgiving": "Indulgente", "envy": "Envieuse",
    "start": "Envahisseurs", "ours": "axllm", "axelrod_runs": "Exécutions", "p_value": "p",
    "model": "Modèle", "condition": "Condition",
}  # fmt: skip
VALUES = {True: "oui", False: "non", "mean": "moyen", "sum": "cumulé"}


def markdown(table: pd.DataFrame) -> str:
    """Small table with French headers and decimals."""
    table = table.rename(
        columns=lambda c: f"ε = {decimal(c)}" if isinstance(c, float) else HEADERS.get(c, c)
    )

    def cell(value: object) -> str:
        if isinstance(value, float):
            return "" if np.isnan(value) else decimal(value, 3)
        return VALUES.get(value, str(value)) if isinstance(value, bool | str) else str(value)

    lines = ["| " + " | ".join(map(str, table.columns)) + " |", "|" + "---|" * table.shape[1]]
    lines += ["| " + " | ".join(map(cell, row)) + " |" for row in table.itertuples(index=False)]
    return "\n".join(lines)


def interval(row: pd.Series, value: str, low: str, high: str, digits: int = 3) -> str:
    middle, lower, upper = (decimal(row[k], digits) for k in (value, low, high))
    return f"{middle} [{lower} ; {upper}]"


def _controls(run: Path) -> tuple[str, dict]:
    data = json.loads((run / "controls.json").read_text(encoding="utf-8"))
    table = pd.DataFrame(data["cross_validation"])
    shares = data["nowak_may"]["shares"]
    text = [
        "Nowak et May, part finale de coopérateurs selon b : "
        + " ; ".join(f"{b.replace('.', ',')} : {decimal(s, 3)}" for b, s in shares.items())
        + f". Valeur attendue entre 1,8 et 2 : {decimal(data['nowak_may']['theory_1.8_to_2'], 3)}.",
        f"Mutant neutre : fixation {decimal(data['neutral']['fixation'], 4)}, attendu 0,05 "
        f"(p = {decimal(data['neutral']['p_value'], 2)}).",
        f"Defector dans Cooperator : {decimal(data['defector_into_cooperator']['simulated'], 3)} "
        f"simulé, {decimal(data['defector_into_cooperator']['exact'], 3)} exact.",
        markdown(table),
    ]
    return "\n\n".join(text), data


def _e1(run: Path) -> tuple[str, dict]:
    table = pd.read_csv(run / "ranking.csv")
    behaviour = pd.read_csv(run / "behaviour.csv")
    fixed = table[table["variant"] == "fixed"]
    other = table[table["variant"] == "prob_end"].set_index("strategy")
    view = pd.DataFrame(
        {
            "Rang": fixed["rank"].astype(int),
            "Stratégie": fixed["strategy"],
            "Gain [IC 95 %]": [
                interval(r, "score", "score_low", "score_high") for _, r in fixed.iterrows()
            ],
            "Coopération": fixed["coop"],
            "Victoires": fixed["win"],
            "Rang, fin aléatoire": [int(other.loc[s, "rank"]) for s in fixed["strategy"]],
        }
    )
    rho = fixed.set_index("strategy")["rank"].corr(other["rank"], method="spearman")
    data = {
        "ranking": {r["strategy"]: {k: r[k] for k in ("rank", "score", "score_low", "score_high",
                                                       "coop", "win")}
                    for _, r in fixed.iterrows()},
        "spearman_prob_end": rho,
        "behaviour": behaviour.set_index("strategy").to_dict("index"),
    }  # fmt: skip
    text = markdown(view) + (
        f"\n\nCorrélation de Spearman entre les deux classements : {decimal(rho, 3)}."
        "\n\nComportement mesuré :\n\n"
        + markdown(behaviour.drop(columns=["model", "condition"]))
        + _llm_comparisons(fixed, "score")
    )
    return text, data


def _llm_comparisons(table: pd.DataFrame, value: str) -> str:
    """Tests between models and conditions, one value per strategy. Empty without LLM data."""
    llm = table[table["model"] != "classical"]
    text = ""
    for group in ("model", "condition"):
        overall, pairs = compare_groups(llm, group, value)
        if len(pairs):
            text += (
                f"\n\nComparaison par {'modèle' if group == 'model' else 'condition'} "
                f"(Kruskal-Wallis p = {decimal(overall, 4)}) :\n\n" + markdown(pairs)
            )
    return text


def _e2(run: Path) -> tuple[str, dict]:
    ecology = pd.read_csv(run / "ecology.csv")
    table = pd.read_csv(run / "ranking.csv")
    slopes = pd.read_csv(run / "slopes.csv")
    ranks = table.pivot(index="strategy", columns="noise", values="rank")
    ranks = ranks.sort_values(ranks.columns[0])
    view = ranks.astype(int).rename(columns=lambda e: f"ε = {decimal(e)}")
    view.insert(0, "Stratégie", view.index)
    slope = slopes.set_index("strategy")
    view["Pente [IC 95 %]"] = [
        interval(slope.loc[s], "slope", "slope_low", "slope_high", 2) for s in view["Stratégie"]
    ]
    data = {
        "rank": {f"{e:g}": ranks[e].to_dict() for e in ranks},
        "score": {
            f"{e:g}": g.set_index("strategy")["score"].to_dict() for e, g in table.groupby("noise")
        },
        "coop": {
            f"{e:g}": g.set_index("strategy")["coop"].to_dict() for e, g in table.groupby("noise")
        },
        "slope": slope[["slope", "slope_low", "slope_high"]].to_dict("index"),
    }
    text = "Rang selon le bruit, et pente du gain en fonction de ε :\n\n" + markdown(view)
    captions = {
        "self_score": "Gain contre sa propre copie",
        "beats_tft": "Part des compositions d'adversaires tirées au hasard où la stratégie bat TFT",
        "first": "Part des compositions où elle est première",
    }
    for column, caption in captions.items():
        wide = ecology.pivot(index="strategy", columns="noise", values=column)
        data[column] = {f"{e:g}": wide[e].to_dict() for e in wide}
        text += f"\n\n{caption} :\n\n" + markdown(wide.reset_index())
    return text + _llm_comparisons(slopes, "slope"), data


def _e3(run: Path) -> tuple[str, dict]:
    table = pd.read_csv(run / "fixation.csv")
    n = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))["population"]
    counts = table.groupby(["noise", "selection"]).size().unstack(fill_value=0).reset_index()
    # Resistance of a resident: how few mutants are favoured against it.
    favoured = table[table["selection"] == "favoured"]
    invaded = favoured.groupby(["resident", "noise"]).size().unstack(fill_value=0)
    invaded = invaded.reindex(sorted(table["resident"].unique()), fill_value=0)
    view = invaded.rename(columns=lambda e: f"ε = {decimal(e)}")
    view.insert(0, "Résident", view.index)
    into_d = table[table["resident"] == "Defector"].pivot(
        index="mutant", columns="noise", values="fixation"
    )
    view_d = into_d.rename(columns=lambda e: f"ε = {decimal(e)}")
    view_d.insert(0, "Mutant", view_d.index)
    gap = (table["fixation"] - table["exact_mean_payoff"]).abs()
    key = table["mutant"] + ">" + table["resident"] + "/" + table["noise"].map("{:g}".format)
    data = {
        "fixation": dict(zip(key, table["fixation"], strict=True)),
        "pairs": len(table),
        "population": n,
        "invaders_favoured": {f"{e:g}": invaded[e].to_dict() for e in invaded},
        "into_defector": {f"{e:g}": into_d[e].to_dict() for e in into_d},
        "counts": {f"{r['noise']:g}": r.drop("noise").to_dict() for _, r in counts.iterrows()},
        "mean_gap_to_formula": gap.mean(),
        "max_gap_to_formula": gap.max(),
    }
    text = (
        f"{len(table)} couples mutant-résident. Écart absolu moyen à la formule calculée sur "
        f"les gains moyens : {decimal(gap.mean(), 4)} (maximum {decimal(gap.max(), 3)}).\n\n"
        "Nombre de mutants favorisés (fixation supérieure à 1/N, p < 0,05 après Holm) contre "
        "chaque résident :\n\n" + markdown(view) + "\n\nFixation d'un mutant dans une population "
        "de Defector (valeur neutre 0,05) :\n\n" + markdown(view_d)
    )
    return text, data


def _e4(run: Path) -> tuple[str, dict]:
    invasions, mixes = pd.read_csv(run / "invasions.csv"), pd.read_csv(run / "mixes.csv")
    name = {**GRAPHS, **RULES}
    data: dict = {"invasion": {}, "mix": {}}
    for _, r in invasions.iterrows():
        key = "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["payoff"], r["invader"],
                        r["resident"]])  # fmt: skip
        data["invasion"][key] = {k: r[k] for k in ("share", "low", "high", "extinct", "takeover")}
    for _, r in mixes.iterrows():
        key = "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["payoff"], r["strategy"]])
        data["mix"][key] = {k: r[k] for k in ("share", "low", "high", "cooperation")}
    series = pd.read_parquet(run / "trajectories.parquet")
    series = series[series["payoff"] == "mean"]
    peaks = series.loc[series.groupby(["noise", "graph", "rule", "strategy"])["share"].idxmax()]
    data["peak"] = {
        "/".join([f"{r['noise']:g}", r["graph"], r["rule"], r["strategy"]]): {
            "share": r["share"], "generation": r["generation"],
        }
        for _, r in peaks.iterrows()
    }  # fmt: skip
    coop = mixes.drop_duplicates(["noise", "graph", "rule", "payoff"])
    coop = coop.pivot_table(index=["graph", "payoff", "rule"], columns="noise",
                            values="cooperation").reset_index()  # fmt: skip
    coop["graph"], coop["rule"] = coop["graph"].map(name), coop["rule"].map(name)
    coop = coop.rename(columns={"graph": "Graphe", "payoff": "Gain", "rule": "Règle"})
    into = invasions[invasions["resident"] == "Defector"]
    wide = into.pivot_table(index=["graph", "payoff", "rule", "noise"], columns="invader",
                            values="share").reset_index()  # fmt: skip
    wide["graph"], wide["rule"] = wide["graph"].map(name), wide["rule"].map(name)
    wide = wide.rename(columns=lambda c: short(str(c)))
    back = invasions[invasions["invader"] == "Defector"]
    wide_back = back.pivot_table(index=["graph", "payoff", "rule", "noise"], columns="resident",
                                 values="share").reset_index()  # fmt: skip
    wide_back["graph"] = wide_back["graph"].map(name)
    wide_back["rule"] = wide_back["rule"].map(name)
    wide_back = wide_back.rename(columns=lambda c: short(str(c)))
    text = (
        "Coopération finale dans les populations mixtes, selon ε :\n\n"
        + markdown(coop)
        + "\n\nPart finale des envahisseurs partis de 25 nœuds sur 900, résidents Defector :\n\n"
        + markdown(wide)
        + "\n\nPart finale de Defector parti de 25 nœuds, selon le résident :\n\n"
        + markdown(wide_back)
    )
    return text, data


def _generation(root: str) -> str:
    metas = read_metas(root)
    if metas.empty:
        return (
            "**Aucune stratégie n'a encore été générée par un LLM.** Le jalon J6 attend l'accord "
            "de l'auteur sur les modèles et le budget. Tous les résultats ci-dessous portent sur "
            "les stratégies classiques de référence ; ils ne disent rien des LLM."
        )
    groups = metas.groupby(["model", "condition"])
    table = groups.agg(
        stratégies=("status", "size"),
        valides=("status", lambda s: int((s == "valid").sum())),
        corrigées=("corrected", "sum"),
        rejets_premier_essai=("first_reason", lambda s: float((s != "").mean())),
    ).reset_index()
    reasons = metas.loc[metas["first_reason"] != "", "first_reason"].value_counts().reset_index()
    return markdown(table) + "\n\nMotifs de rejet au premier essai :\n\n" + markdown(reasons)


SECTIONS = {
    "controls": ("Contrôles", _controls),
    "e1": ("E1 : tournoi sans bruit", _e1),
    "e2": ("E2 : effet du bruit", _e2),
    "e3": ("E3 : processus de Moran", _e3),
    "e4": ("E4 : réseaux", _e4),
}


def write_summary(results: Path) -> Path:
    runs = {name: latest_run(name, results) for name in SECTIONS}
    llm_root = "strategies/llm"
    if runs["e1"]:
        config = yaml.safe_load((runs["e1"] / "config.yaml").read_text(encoding="utf-8"))
        llm_root = config["llm_root"]
    parts = [
        "# Résultats",
        "Fichier produit par `python -m axllm figures`. Ne pas modifier à la main. Les "
        "intervalles sont des intervalles bootstrap à 95 %, sauf mention contraire.",
        "## Stratégies générées",
        _generation(llm_root),
    ]
    numbers = {}
    for name, (title, function) in SECTIONS.items():
        if runs[name]:
            text, numbers[name] = function(runs[name])
            parts += [f"## {title}", f"Source : `{runs[name].as_posix()}`", text]
    path = results / "SUMMARY.md"
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")
    if results == Path("results"):  # the article only reads real results
        text = json.dumps(numbers, indent=1, ensure_ascii=False, default=float)
        NUMBERS.write_text(text + "\n", encoding="utf-8", newline="\n")
    return path
