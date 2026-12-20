# Work log

This document follows the work in the order it was done, mistakes included. The code was
written by Claude (Anthropic) from the author's specification.

## 16 December 2026

### 1. Reading and checking the sources

The papers cited in the specification were read at the source (arXiv). Three corrections to
the initial positioning:

- Willis et al. (2501.16173) already test noise, but at a single level (10%), in populations
  of 12 agents. The possible contribution is the *grid* of levels, not noise itself.
- The open-source game (Q4) was studied by Sistla and Kleiman-Weiner (2512.00371). It can no
  longer be presented as new.
- Han et al. (2411.10294) place LLMs on networks, but they play move by move. No work found
  combines strategies written as code with networks. The search was quick and is no substitute
  for a systematic review.

### 2. J0: skeleton

Python 3.11.9, axelrod 4.14.0, pinned versions. Two behaviours of the library shaped the
design:

- its match cache compares players by name and attributes, so two generated strategies with the
  same class name could share results. Each strategy gets a unique name and the shared cache is
  not used;
- it tells players the length of the match and the noise level. The prompt says the length is
  unknown, so both values are hidden.

### 3. J1 and J2: generation, filtering, validation

Full pipeline with six hand-written answers, two of them defective, both rejected for the
right reason.

Problem met: importing axelrod takes about thirty seconds, because the library analyses the
source of its 240 strategies. The first version started one process per candidate and counted
this time in the 60 s limit, hence a false "timeout" in the tests (1 failure out of 65, suite in
11 minutes). A persistent process solves both points: the clock starts when it is ready. Test
suite: 66 passed in 75 s.

### 4. J3: tournaments with and without noise

Without noise, Gradual is first and TFT third. With noise, the planned criterion (GTFT and WSLS
ahead of TFT) is only partly met: GTFT falls behind TFT again at 10%, and WSLS never moves
ahead.

Three checks before concluding: the payoff of each strategy against its own copy, 20,000 random
weightings of the opponents, and evolutionary duels. All three show that the ranking depends on
the composition of the tournament, while the advantage of GTFT over TFT is clear when the
population evolves. No parameter was changed to recover the expected order. This disagreement
became the main result of the article.

### 5. J4: Moran process

910 combinations of mutant, resident and noise, 1,000 repetitions each. Two controls: a neutral
mutant reaches fixation in 5.1% of cases (5% expected, p = 0.58), and simulations differ on
average by 0.006 from the exact formula.

### 6. J5: networks

Control on the spatial game of Nowak and May: 0.315 cooperators for b = 1.85, against 0.318 in
theory.

Comparison with axelrod's Moran process. One library run took 60 to 130 s; with match scores
supplied in advance, it takes 0.12. Over 1,000 runs, the small-world graph gave 0.890 for the
library against 0.866 for our code (p = 0.023). Repeated with 5,000 new seeds: 0.871, p = 0.25.
I concluded too quickly that it was chance; the rest is in section 9.

The behaviour of WSLS looked suspicious, because Defector often invades it. A hand calculation
explains it: Defector earns (5 + 1) / 2 = 3 per round against WSLS, as much as two WSLS
together.

### 7. J7 and J8: analysis, figures, open-source game

The end-to-end test, with simulated strategies, revealed an error: the figure of the grids
assumed that the six basic strategies were always present. Fixed. The tests of the open-source
engine first failed twice, because of the test program itself.

Three steps seemed stuck for many minutes. The Windows event log shows that the computer was
asleep; the code was not at fault.

### 8. Full run from a clean commit

Everything was run again from commit `89d096d`. The files of experiments E1 to E4 are identical
to those of the first run, line by line.

Writing the article meant checking each claim against the tables. Several sentences were too
general, for example "WSLS never invades Defector under the Fermi rule", when one case reaches
38%. They were corrected.

### 9. Back to the comparison with axelrod

The control extended to 5,000 runs gave 0.876, still off (p = 0.024). Chance was no longer a
sufficient explanation. Two leads were followed:

1. A difference in the rules. The library lets an individual replace itself, which matters when
   degrees vary. Our code already does this: lead discarded.
2. The exact calculation. With 20 nodes, the chain has 2^20 states and the system can be solved.
   Result: 0.8662. Our simulator gives 0.8655 ± 0.0008, so it is correct.

It remained to see whether the library deviated from this value. Test fixed in advance: 40,000
seeds never used before. Result: 0.8676, p = 0.41. The two codes agree. Seeds 0 to 999 give a
high value, and the 5,000-run control contained them: it was not an independent repetition. The
exact calculation is now part of the controls; the script and its output are in `scripts/` and
`results/checks/`.

### 10. State after the baseline

94 tests passed. The controls were run again with the exact calculation; the numbers of E1 to E4
did not change. The article, tables and figures are produced from the result files.

### 11. Everything in English, and no paid model

At the author's request, the article, log, notes, figures, tables and prompts are now in
English. The prompts were originally in French, as in the specification; no strategy had been
generated, so no result is affected. Only text changed, not the experiments.

The author also ruled out paid APIs. Strategies will come from open models running locally.

### 12. Two local models

Ollama was installed, then Qwen2.5-Coder 7B (`dae161e27b0e`) and Llama 3.1 8B
(`46e0c10c039e`). The first download of Ollama spent a night suspended because the computer was
asleep, and the resumed file had the wrong checksum. It was discarded and downloaded again.

Four trial answers, one per model in P0 and P4, were read to check the pipeline. They showed
that many strategies would be random, which inflates their distance to Tit for Tat. The analysis
plan was then committed (`79785f7`) before the sample was read. The generated strategies got
their own experiment, so that the baseline does not depend on them.

A mistake followed: the code formatter rewrote two of the generated strategies. They were
restored from the raw answers. The folder is now excluded from formatting, and a test compares
every stored program with its checksum.

Generation took 2 h 44, about an hour of it with the computer asleep: 100 answers, 93 valid, 141
calls. The five rejections of Qwen in the disguised game were read one by one. Four of the
programs kept creating an unseeded generator up to the last attempt and the fifth ended without
code; the rule was not relaxed.

### 13. Study of the generated strategies

The first run stopped: a validated program divides by zero in some matches. No score had been
computed. Such programs are now left out and reported; an error in a reference strategy still
stops the run. The second run took 12 minutes.

The first planned test gives the opposite of the hypothesis: the generated strategies lose less
to noise than GTFT. Before writing that they are robust, the levels were checked. They are lower
than GTFT's, and the slope mostly reflects the payoff without noise. The measure was badly
chosen. The test stays in the article, with this explanation.

The code of the median strategies was also read. Qwen's is Tit for Tat by name. Llama's contains
an index error that makes it open with a defection.

### 14. Review, and a second plan

A review of the article raised four points: the part on language models was too thin for what it
claimed, the two network results seemed to contradict each other, repetitions were few, and the
guarantees of the code checks were unclear. It also asked for a better measure of robustness and
for the three levels of evaluation to be named.

The networks came first. Running each pair of reciprocal strategies as an invasion showed a
cycle: GTFT beats Grudger, WSLS beats GTFT, Grudger beats WSLS. It explains both results.

For the measure, the slope was replaced by levels at 5% noise. The second plan was committed
(`981ca92`) before any new answer existed, and the first sample became a pilot. At the author's
request, four open models were added: Qwen2.5-Coder 14B (`9ec8897f747e`), Mistral 7B
(`6577803aa9a0`), Gemma 2 9B (`ff02c3702f32`) and DeepSeek-Coder-V2 16B (`63fb193b3a9b`). The
author then asked for twenty strategies per condition instead of ten. The plan was revised
(`5089354`) while the first new answers were being generated, before any was analysed.

### 15. Second sample

Generation took about ten hours on the laptop: 483 answers in the final run, 361 valid. Mistral
fails more often than it succeeds. DeepSeek creates an unseeded generator in all twenty programs
of the disguised game, even after two corrections. The rule was not relaxed.

E4 was run again with 100 repetitions (six minutes). Every sentence of the article about networks
was compared with the new tables. One was too broad: Cooperator stays under 5% only when payoffs
are averaged.

The study of all the strategies took 52 minutes. The pilot tests came out identical to the first
run. In the second sample, P0 strategies are below GTFT at the three levels; announcing the
noise, disguising the game and the size of the model show nothing. The pilot's hint of
memorisation did not come back.

Two analyses were added afterwards and are marked as such in the article. The first counts each
distinct behaviour once, because many programs are the same strategy; the result on the GTFT
mutant weakens. The second asks whether the three levels agree. They mostly do without noise,
hardly at 5%, and no program matches GTFT at all three.

### 16. Corrected checks, equal groups, literature

Three weaknesses were left: very unequal rates of valid programs, a result on the GTFT mutant
that weakened when each behaviour was counted once, and a quick literature search.

The 128 rejected programs were read. Two causes were faults of the checks: the history class
lacks three methods of a list, and a generator without a seed was refused. Once corrected, 41
programs are accepted, 15 of them from DeepSeek in the disguised game. A third plan was committed
before any new answer (`9976583`).

The literature search was done again with fixed queries on OpenAlex and arXiv (387 records). One
sentence of the introduction was wrong about the effect of noise in an earlier study and was
corrected. The protocol and its gaps are in `article/literature_search.md`.

Generation took about ten hours: 509 answers, 390 usable. It stopped once, when Windows Update
restarted the computer at night. The answers already written were intact, one empty folder was
removed and the command resumed. Every group was filled; Mistral needed 186 answers.

The analysis took 11 minutes. The result on the mutant is reproduced on new answers (corrected
p = 0.003), with a small effect that only one model shows on its own. The size test, which showed
nothing in the second sample, is now positive. As this was unexpected, three checks were added:
it survives counting each behaviour once, it does not extend to the payoff against a copy, and
the larger model resists the mutant less well. They are marked as unplanned in the article.

### 17. Second review

A second review asked for a narrower definition of robustness, results by model beside the pooled
ones, a shorter abstract, more on repeated programs, and a discussion of generalisation.

Checking its remark on Tit for Tat showed that the article claimed too much: payoffs are close to
those of TFT, but by moves it is the nearest reference for only 89 programs of 599. The conclusion
was corrected. Reading programs counted as one behaviour showed another limit: four of those that
play like Cooperator in fact repeat their own last move, which only shows when errors occur.

The title now says "resistance to invasion". Every reference was compared again with Crossref or
arXiv, and the introduction separates models that play from models that write strategies.

### 18. Third review

A third review found the conclusion on the mutant too strong for a difference of one percentage
point, and asked for results by model first, a clearer status for "distinct behaviours", the rate of
usable programs as a result, and a separation of transient and lasting results on networks.

Two checks were run. With 84 new matches per program, groups defined without noise hold without
noise and partly break with it: 114 behaviours instead of 105. With 5000 generations instead of 500,
about a third of the mixed populations turned out not to have settled before. The direction of the
results is the same, but the article no longer presents those shares as final.

The article was reorganised: what a model manages to write, then each model on its own with
intervals, then the pooled tests as a complement. The pooled tests were the planned ones, and the
text says so.
