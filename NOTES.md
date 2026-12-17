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

## Positioning

- Noise was already tested by Willis et al. (arXiv 2501.16173), at 10% only.
- The open-source game (Q4) was studied by Sistla and Kleiman-Weiner (arXiv 2512.00371). The
  engine is provided without any claim of novelty.
- Han et al. (arXiv 2411.10294) placed LLMs on networks, playing move by move.
- The literature search was quick. It must be redone before any submission.

## Limits

**Data**
- The sample comes from two small quantised models. It says nothing about larger ones.
- Ten strategies per model and condition only reveal large effects.
- Strategies rejected by the checks are missing from the comparisons. Qwen in the disguised game
  keeps five out of ten, so that group is selected.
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
