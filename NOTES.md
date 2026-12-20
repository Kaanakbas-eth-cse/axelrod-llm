# Notes: deviations and limits

## Deviations from the specification

| Planned | Done | Reason |
|---|---|---|
| Prompts in French | Prompts in English | The whole repository is in English. Changed before any strategy was generated. |
| Same temperature for every model | Temperature optional, set per model | Recent Claude models reject the parameter. Models may therefore not all be sampled in the same way. |
| Replay the matches at every Moran step | Draw from 50 stored matches per pair | Same distribution up to sampling error, far cheaper; 1,000 repetitions instead of the 500 required. |
| Compare with the library's graph process | Comparison limited to deterministic strategies without noise | One library run takes about a minute, so it is given the match scores. Selection and replacement remain its own. |
| Vectorised dynamics | Loops compiled with numba | Easier to read, and one code path for every graph. |
| Summed or averaged payoffs | Averages everywhere, sums also on the scale-free network | Degrees differ little elsewhere. |
| GTFT and WSLS overtake TFT under noise (criterion of J3) | Criterion partly met | See below. |

### Criterion of J3

In the tournament, GTFT overtakes TFT at 1, 2 and 5% noise but not at 10%. WSLS never does.
The expected effect does exist: it appears against a copy of oneself and in evolutionary
duels. The tournament measures something else, the payoff against fourteen opponents, several
of which exploit leniency. Parameters were not tuned to obtain the expected order; the
mismatch became a result of the article.

### Generated strategies

- They are not mixed with the references. Each one is judged alone against the fixed panel, so
  that its score does not depend on the other samples and the baseline stays unchanged.
- The loss of payoff per unit of noise, chosen in advance, is a poor measure of robustness. It
  depends on the starting level (rank correlation about -0.9 with the payoff without noise).
  The planned tests are reported as announced, with the payoff at each noise level beside them.
- Validation plays few situations. A program that passes it and crashes later is left out of
  every table and listed in the summary. The rule was added after such a crash stopped the first
  run, before any score was computed.
- A random strategy differs from Tit for Tat by construction, so its distance is inflated.

## Second analysis plan (fixed before the second sample)

Written on 19 December 2026, after the pilot was analysed and before any strategy of the second
sample was generated. The commit that adds this section comes before the first new answer.

**Why a second sample.** The first sample (10 strategies per model and condition, Qwen2.5-Coder
7B and Llama 3.1 8B) showed that the planned robustness measure, the slope of payoff against
noise, mostly reflects the payoff without noise. It also had little power. It becomes a pilot:
its planned tests are still reported as announced, but it enters none of the tests below.

**Sample.** Ten more strategies per condition from the two pilot models (samples 10 to 19, seeds
never used), and twenty per condition from four more open models served by Ollama:
Qwen2.5-Coder 14B, Mistral 7B, Gemma 2 9B and DeepSeek-Coder-V2 16B (default quantised
versions). Same prompts, temperature 1, same checks, at most two corrections. 500 answers.

Revision, same day, before any answer of the second sample was analysed: at the author's request
the four new models give twenty strategies per condition instead of ten (500 answers instead of
300). Nothing else changed.
Programs that crash during the study are left out, as in the pilot.

**Robustness to noise, measured by levels.** At ε = 0.05, three levels, each compared with GTFT:

1. tournament: mean payoff against the fourteen references;
2. own copy: mean payoff against a copy of oneself;
3. mutant: probability that a single GTFT mutant takes over a population of 20 (Moran process),
   compared with the neutral value 1/20.

**Primary tests,** models pooled, Holm correction over the seven:

| # | Question | Groups | Measure | Test |
|---|---|---|---|---|
| 1 | Less robust than GTFT, tournament | P0 | payoff, ε = 0.05 | Wilcoxon against the GTFT value |
| 2 | Less robust than GTFT, own copy | P0 | own-copy payoff, ε = 0.05 | Wilcoxon against the GTFT value |
| 3 | Invaded by GTFT | P0 | GTFT fixation, ε = 0.05 | Wilcoxon against 1/20 |
| 4 | Announcing noise helps, tournament | P3 against P0 | payoff, ε = 0.05 | Mann-Whitney |
| 5 | Announcing noise helps, own copy | P3 against P0 | own-copy payoff, ε = 0.05 | Mann-Whitney |
| 6 | Memorisation | P4 against P0 | distance to TFT | Mann-Whitney |
| 7 | Size | Qwen 14B against Qwen 7B, all conditions | payoff, ε = 0.05 | Mann-Whitney |

Expected directions: 1 and 2 below GTFT, 3 above 1/20, 4 and 5 higher in P3, 6 higher in P4,
7 higher for 14B. Tests are two-sided; Cliff's delta (or the share of strategies above the
reference) is the effect size.

**Secondary tests:** tests 1 to 6 for each model separately, with their own Holm correction.
They describe differences between models and confirm nothing.

**Descriptive only:** validity and correction rates, distinct behaviours, copies of TFT, the
share of P0 strategies that take more than half of a Defector population on each network.

The code of these tests (`confirmatory_tests` in `src/axllm/llm_study.py`) was run once on the
pilot to check that it works; its output on the pilot is not a result.

### After the second sample

500 answers, 378 valid, 374 strategies after four programs that crashed. Primary tests 1 to 3
go in the expected direction and survive correction; tests 4 to 7 show nothing. Full table in
`results/SUMMARY.md`.

Added after reading these results, and reported as not planned:

- the share of strategies that do at least as well as GTFT at the three levels together, and the
  rank correlations between levels (`compare_levels`);
- the first three tests with each distinct P0 behaviour counted once. Tests 1 and 2 hold, test 3
  weakens (p = 0.006).

No test was dropped. DeepSeek-Coder-V2 has no valid program in the disguised game, so its
memorisation test does not exist.

### Other changes after review

- E4 went from 30 to 100 repetitions. The conclusions did not change. The network part of the
  generated-strategy study keeps 30, the value in the configuration when the plan was fixed.
- The check among reciprocal strategies (`scripts/check_reciprocators.py`) also uses 100.

## Third analysis plan (fixed before the new answers)

Written on 19 December 2026, after the results of the second sample. The commit that adds this
section comes before the first new answer. Its purpose is to repair two weaknesses of the second
sample. The results of the second plan stay as they are.

**What was wrong with the checks.** Reading the 128 rejected programs showed that some faults were
ours, not the models':

- the prompt calls the two histories "lists", but axelrod's class lacks `count`, `index` and
  addition. Programs that used them crashed. The class now has these reading methods;
- `random.Random()`, without a seed, was refused because the engine must control the seed. It now
  returns the controlled generator, which has the same distribution. A generator with a seed of
  its own is still refused.

With these two corrections, 41 of the 128 rejected programs are accepted, 15 of them from
DeepSeek-Coder-V2 in the disguised game. No code was edited. The original verdict is kept in
`meta.json` beside the new one, and no score of these programs was computed before this plan.

**New answers.** Each model is asked again, with the same prompts and the corrected checks, until
each group holds enough usable programs, or until sample 149:

- P0: 30 usable strategies per model among samples 20 and above, all new;
- P1 to P4: 20 usable strategies per model, earlier ones included, pilot excluded.

Two more per group are requested in case some crash during the study. The first ones in order of
index are used. A group that reaches the cap is analysed as it is and its size reported.

**Primary tests.** The seven questions of the second plan, at 5% noise, Holm correction over seven.

1. to 3. Replication on the new P0 strategies only, each distinct behaviour counted once:
   tournament and own copy against GTFT, fixation of a GTFT mutant against 1/20 (Wilcoxon).
4. to 7. P3 against P0 (tournament, own copy), P4 against P0 (distance to TFT), Qwen 14B against
   7B (tournament), on the equal groups. The effect is the mean over models of Cliff's delta, with
   labels permuted inside each model (inside each condition for size), 20,000 permutations. Each
   model then has the same weight, whatever its rate of valid programs. These four tests reuse
   strategies already analysed and are not independent of the second plan.

**Secondary.** Tests 1 to 3 per model, with their own correction, and on all new P0 strategies,
repeated behaviours included.

**What this cannot repair.** Equal groups remove differences in weight, not selection: a model is
still judged on the programs that run. The rate of usable programs is reported beside the results.

The result of test 3 is reported whatever it is. No further sample will be drawn for it.

**Outcome** (added on 20 December 2026, after the analysis). Every group was filled before the cap.
Tests 1 to 3 are reproduced, test 3 with a small effect. Tests 4 to 6 show nothing. Test 7 (size)
is positive. The checks in `axllm.balanced.unplanned` were written after reading these results.

## Analyses added after a review (20 December 2026)

None of these was planned. They are in `axllm.balanced` and marked as later checks in the article.

- `by_model`: the test on the mutant without each model in turn, and an interval obtained by
  resampling models. Six clusters are few, so the interval is probably too narrow.
- `repeated_behaviours`: size of the groups of programs with the same moves. A behaviour is defined
  without noise, so a group can contain programs that differ once there is noise.
- `proximity`: nearest reference by moves. It contradicts an earlier sentence of the article, which
  said that the programs resemble TFT more than GTFT. That is true of payoffs, not of moves.
- "Evolutionary robustness" was replaced by "resistance to a generous mutant" for the generated
  strategies, since one mutant, one population size and one noise level were tested.

## Follow-up checks after a third review (written before they were run)

Exploratory: the results of the three samples are known. Whatever these checks give is reported.

- `probes`: each program plays 84 new matches against the fourteen references, 28 without noise and
  56 at 5%. Reported: how often two programs of the same behaviour differ in a new match, the
  number of behaviours when the new matches are used too, and the tests on new P0 programs with
  this stricter grouping.
- `long`: the network conditions of E4 (mean payoffs) and the invasions of Defector by the P0
  programs of the second sample, for 5000 generations instead of 500. Reported: shares at 500, 2500
  and 5000 generations, and the share of runs that have settled.

**Outcome.** Two programs of one behaviour differ in 0.02% of new matches without noise and 22% with
noise, nearly all in four groups. Behaviours go from 105 to 114 and the pooled result stays (median
0.060, p = 0.002). On networks, the shares of mixed populations at 500 generations were partly
transient; invasions of Defector by generated programs were final.

Also written after the results were known: `model_level` (interval of each model), `yields`
(programs that run, out of the first 100 answers), `fixation_scale` and `single_strategies`. The
article now interprets the models one by one first. The plan had made the pooled tests primary; the
article says so, and the change is ours.

The first run of `probes` stopped on a program that crashes; crashes are now counted. All of them
were already excluded from the third sample.

## Positioning

- The literature search was redone on 19 December 2026 with a written protocol
  (`article/literature_search.md`).
- Noise was already tested for strategies written as code, at 10% only: Willis et al. (AAMAS 2025)
  and two extensions by Zúñiga Bolívar (arXiv 2605.29874 and 2608.10262).
- The open-source game (Q4) was studied by Sistla and Kleiman-Weiner (NeurIPS 2025). The engine is
  provided without any claim of novelty.
- Language models were placed on networks by several groups, always playing move by move.
- That several levels of judgement can disagree is not new either (Knight et al. 2018).

## Limits

**Data**
- The samples come from six small quantised models, not chosen at random. They say nothing about
  larger ones.
- Twenty strategies per model and condition (ten in the pilot) only reveal large effects. No
  equivalence test was planned, so "no detectable effect" does not mean "no effect".
- Pooled tests treat strategies from one model as independent. Many behave alike.
- Programs that do not run are missing from the comparisons. In the second sample Gemma 2 keeps 95
  of 100, Mistral 41 (49 with the corrected checks). Equal groups give each model the same weight
  but do not remove this selection.
- The 155 Mistral programs still rejected after the third sample were listed by cause to look for
  another fault of the checks: 86 crash, 22 have invalid syntax (18 of them because the raw answer
  itself has no indentation inside functions), and 47 fail for other reasons, mostly a rule of
  the prompt. None was found to be our fault.
- The result on the GTFT mutant is an average over models. Only Qwen 14B shows it on its own.
- The size effect rests on one pair of models and partly on strategies already analysed.
- GTFT's own payoffs, the reference of tests 1 and 2, are estimates treated as exact.
- The reference set is a choice, and ranks depend strongly on it.

**Models**
- Results depend on the prompt. The disguised game also changes the programming interface, which
  may explain part of a difference with P0.
- Sample 0 of P0 and P4 may repeat trial answers read before the plan was fixed (same seeds).
- Model versions change. Raw answers and dates are kept.
- Generation cannot always be replayed exactly, depending on the provider. The analysis of the
  stored answers can.
- Memorisation: the disguised game keeps the structure of the dilemma. If it changes nothing,
  one cannot conclude that the model reasons.
- Claude wrote the evaluation code. If a Claude model is evaluated, this must be stated.

**Simulations**
- Without mutation, an extinct strategy does not return.
- With β = 0.1, many populations are still changing after 500 generations.
- On networks, payoffs are means: variation from one match to the next is lost.
- With T = 5, R = 3 and P = 1, (T + P) / 2 = R. WSLS against Defector is therefore an exact
  tie, and some outcomes without noise depend on the tie-breaking rule.
- Imitation of the best neighbour between Cooperator and Defector has the same weakness.

**Code**
- The filter is not a security boundary. Once validated, a strategy runs in the process of the
  experiments.
- The 5 ms per move threshold depends on the machine.
- "Provocable" and "forgiving" have no clear meaning for a stochastic strategy. WSLS is
  classified as not forgiving because it exploits Cooperator.
- In the random-end variant, each match counts equally, whatever its length.
