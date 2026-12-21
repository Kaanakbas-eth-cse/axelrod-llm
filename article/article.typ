// Compile from the repository root:  python article/build.py
// Every result quoted in the text is read from numbers.json.
#let n = json("numbers.json")
#let num(x, d: 2) = {
  let parts = str(calc.round(float(x), digits: d)).split(".")
  let dec = if parts.len() > 1 { parts.at(1) } else { "" }
  while dec.len() < d { dec += "0" }
  if d == 0 { parts.at(0) } else { parts.at(0) + "." + dec }
}
#let pct(x) = [#num(100 * x, d: 0)%]
#let nth(x) = {
  let i = int(x)
  let last = calc.rem(i, 10)
  let teen = calc.rem(calc.quo(i, 10), 10) == 1
  str(i) + if teen { "th" } else if last == 1 { "st" } else if last == 2 { "nd" } else if last == 3 { "rd" } else { "th" }
}
#let e2(table, eps, name, d: 2) = num(n.e2.at(table).at(eps).at(name), d: d)
#let rank(eps, name) = nth(n.e2.rank.at(eps).at(name))
#let fix(m, r, eps) = num(n.e3.fixation.at(m + ">" + r + "/" + eps), d: 3)
#let inv(key) = pct(n.e4.invasion.at(key).share)
#let coop(key) = num(n.e4.mix.at(key).cooperation)
#let llm = n.llm
#let group(m, c) = llm.groups.at(m + "/" + c)
#let test(m, h, measure) = llm.tests.filter(t => t.model == m and t.hypothesis.contains(h) and t.measure == measure).first()
#let qwen = "qwen2.5-coder-7b"
#let llama = "llama3.1-8b"
#let med(key) = pct(llm.median_invasion.at(key))
#let new = llm.main
#let primary(h, measure) = new.confirmatory.filter(t => t.rank == "primary" and t.hypothesis.contains(h) and t.measure == measure).first()
#let per_model(h, measure) = new.confirmatory.filter(t => t.rank == "secondary" and t.hypothesis.contains(h) and t.measure == measure)
#let at5 = new.compare_levels.at("0.05")
#let pval(x) = if x < 0.001 [$p < 0.001$] else [$p = #num(x, d: 3)$]
#let held(graph) = {
  // share of all P0 strategies, models weighted by their number of strategies
  let sizes = new.models.map(m => new.groups.at(m + "/P0").strategies)
  let parts = new.models.zip(sizes).map(((m, k)) => k * new.p0_majority.at(m + "/0.05/" + graph + "/fermi_10"))
  parts.sum() / sizes.sum()
}
#let peak(name) = n.e4.peak.at("0.01/moore/fermi_1/" + name)

#set document(title: "Tournament rank and resistance to invasion in a noisy prisoner's dilemma")
#set page(paper: "a4", margin: (x: 2.4cm, y: 2.4cm), numbering: "1")
#set text(lang: "en", region: "gb", font: "New Computer Modern", size: 10.5pt)
#set par(justify: true, leading: 0.62em, first-line-indent: 1.2em)
#set heading(numbering: "1.1")
#show heading: set block(above: 1.3em, below: 0.7em)
#show heading.where(level: 1): set text(size: 12.5pt)
#show heading.where(level: 2): set text(size: 11pt)
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(first-line-indent: 0pt)
#show figure.where(kind: table): set figure.caption(position: top)
#set figure(placement: auto)
#set table(stroke: none, inset: (x: 6pt, y: 3.5pt))

#align(center)[
  #text(size: 16pt, weight: "bold")[Tournament rank and resistance to invasion \ in a noisy prisoner's dilemma]
  #v(0.2em)
  #text(size: 11.5pt)[Baseline results, and an exploratory study \ of strategies written by six small language models]
  #v(0.5em)
  Kaan Akbas \
  #text(size: 9.5pt)[Student in Computational Science and Engineering, ETH Zürich] \
  #text(size: 9.5pt)[20 December 2026 · personal experiment, not peer reviewed]
]

#v(0.6em)
#block(inset: (x: 1.2cm))[
  #set text(size: 9.5pt)
  #set par(first-line-indent: 0pt)
  *Abstract.* A strategy that ranks well in a tournament does not always last once a population evolves. We study this gap in the iterated prisoner's dilemma with execution errors, first for fourteen classical strategies, then for programs written by six small open language models. With 10% errors, Tit for Tat ranks #rank("0.1", "TitForTat") in our tournament and its generous variant #rank("0.1", "GTFT"), yet selection favours the generous variant when the two compete. On networks, clusters protect reciprocal strategies from defectors, but not from one another. The programs written by language models are judged at 5% noise by their payoff in the tournament, their payoff against a copy, and their resistance to one generous mutant. The models differ first in whether they can write a program that runs: from #calc.min(..n.balanced.yields.values().map(v => v.usable)) to #calc.max(..n.balanced.yields.values().map(v => v.usable)) of 100 answers. Taken one by one, all six write programs that earn less than generous Tit for Tat against a copy, and five of six in the tournament. Only one is clearly more exposed than a neutral population to the generous mutant. Pooled, the mutant takes over with a median probability of #num(n.balanced.tests.at(2).median_first, d: 3) instead of 0.050, a difference of one percentage point that is reproduced on new answers but remains small. Many programs turn out to be the same strategy, and noise separates some that look identical without it. These results concern six small models, one mutant, one population size and one noise level.
]

= Introduction

In Axelrod's tournaments @axelrod1980, programs met in pairs to play the iterated prisoner's dilemma, and Tit for Tat won. Language models now take part in such games, in two ways that should not be confused.

In the first, the model is the player. It reads the history and chooses each move, against fixed or random opponents, people or other models @akata2025 @fontana2025 @payne2025. Its strategy can only be inferred from its choices @pal2026. In the second, the model is the author. It writes a complete strategy in advance, which then plays without it. The strategy can be read, run again and tested in situations the model never saw. Few studies do this. Willis et al. @willis2025 ask two models for strategies that are aggressive, cooperative or neutral, first in words, then converted to code, and let them evolve in populations of twelve agents. Zúñiga Bolívar applies the same protocol to four more recent models @bolivar2026, then to four Chinese ones with a single converter @bolivar2026labs. In all three studies, noise generally makes aggressive outcomes more frequent. Sistla and Kleiman-Weiner @sistla2025 have models write programs that read the opponent's code, which is another game. This paper belongs to the second group: here the models write the code directly, and each program is judged on its own.

Three questions remain open for strategies written in advance. The first is the effect of the amount of noise. The three studies of noise test a single level, 10%, yet a strategy may cope well with 1% errors and collapse at 5%. The second is the structure of interactions. Since Nowak and May @nowak1992spatial, it has been known that cooperation can survive in clusters on a grid, and the evolution of reciprocal strategies in structured populations is well studied @vanveelen2012 @szolnoki2009 @sun2026. Language models have been placed on networks too @han2025 @sampani2026 @arruda2026, but there they play move by move. The third is what happens to programs that do not run. The three studies repair or replace them until the groups are full, and do not say how many were lost. We found no study that places strategies written as code by language models on networks, or that varies the noise level for them. The search behind this statement covered two databases with fixed queries; its protocol, its results and its limits are in the repository (`article/literature_search.md`).

Throughout, a strategy is judged at three levels, which need not agree: its payoff in a tournament against a fixed set of opponents; its payoff against copies of itself, which is what it earns once it has spread; and its success as a mutant, or against mutants, when the population evolves. The first level is the usual one. The other two say more about whether it lasts, in a sense made precise in @robustness. That they can differ is known: in a study of 164 strategies, training for payoff produced good invaders but weak resisters @knight2018.

This paper describes the protocol and validates it on known strategies. This step is more than a formality. It sets the values against which the models' strategies are compared, and it shows that a common choice, judging a strategy by its rank in a tournament, gives a misleading answer under noise. The protocol is then put to use on strategies written by six small open models that run on a laptop. This second part is exploratory in scope. Its tests were fixed in advance, but the models are few and small, and the aim is to learn what the protocol reveals, not to settle how language models play.

= Methods

== Game and strategies

The payoffs are $R = 3$, $S = 0$, $T = 5$ and $P = 1$. A match lasts 200 rounds. Noise flips each action with probability $epsilon in {0, 0.01, 0.02, 0.05, 0.10}$, and both players see the action actually played. Matches are played by the Axelrod-Python library, version 4.14 @knight2016. It normally tells players the length of the match and the noise level; we hide both.

The reference set has fourteen strategies: Tit for Tat (TFT); its generous version GTFT, which here forgives one defection in three; Win-Stay-Lose-Shift (WSLS); Tit for Two Tats (TF2T); Grudger; Cooperator; Defector; Random; Alternator; Suspicious Tit for Tat (STFT); Prober; Gradual; and two zero-determinant strategies @press2012 @stewart2013, one extortionate (ZD-Extort2), the other generous (ZD-GTFT2).

== What is measured, and what is not <robustness>

Evolutionary robustness can mean many things: resistance to any rare mutant, to several at once, at any population size, with or without structure. We measure less than that. For the generated strategies, the third level is the probability that a single GTFT mutant takes over a well-mixed population of 20 that plays the strategy, at 5% noise, compared with $1 slash 20$, the value for a neutral mutant. We call this _resistance to a generous mutant_.

#let sc = n.balanced.scale
The scale needs a comment. At $1 slash 20$, the mutant does no better than chance: in a hundred such populations, it would end up alone in five. At 0.06, it would do so in six. In a Moran process with constant fitness, this corresponds to an advantage of #num(100 * sc.advantage, d: 0)% over the residents; the value for TFT, #fix("GTFT", "TitForTat", "0.05"), corresponds to about 9%. So 0.06 describes a slight disadvantage of the residents, not a collapse: in 94 cases of a hundred, a single mutant still disappears. Small advantages count when mutants appear again and again, which we do not simulate. Each probability is estimated from 1,000 runs, with a standard error of about #num(sc.standard_error, d: 3). A gap of 0.01 is therefore hard to see for one strategy and becomes visible only over many.

GTFT was chosen because it is what noise should favour: it forgives errors, and displaces TFT in the baseline (@divergence). A strategy that yields to it has a known weakness, namely that it pays for errors a more lenient rule would absorb. The converse does not hold. A strategy that resists GTFT may still yield to a defector, to another reciprocal strategy or to a mutant outside our set, and Defector itself resists GTFT well. The test says nothing about larger populations, other noise levels or sequences of mutants. Invasions of Defector on networks (@second) are a separate test, on the side of attack rather than defence. For the fourteen classical strategies, all pairs are tested as mutant and resident, which is broader but still limited to this set.

== Strategies written by language models <protocol>

Each model receives a description of the game and a programming contract, in English. Five conditions differ only by one sentence or by how the game is presented: neutral (P0), maximise the score (P1), value cooperation (P2), noise announced at 5% (P3), and a disguised game (P4), where the actions are called share and keep, the payoffs are doubled and nothing names the dilemma. P4 helps to separate reasoning from recitation.

Six open models are used, in the default quantised versions distributed by Ollama and at temperature 1: Qwen2.5-Coder 7B and 14B, Llama 3.1 8B, Mistral 7B, Gemma 2 9B and DeepSeek-Coder-V2 16B. Each writes twenty strategies per condition, 600 answers in all; a third plan later added #n.balanced.totals.new_answers more (@third-plan). The first ten per condition from Qwen2.5-Coder 7B and Llama 3.1 8B form a pilot, analysed on its own. A rejected answer is returned to the model with the reason, at most twice.

The code received is treated as untrusted, in two stages. The first is a static analysis of the syntax tree. Only `axelrod`, `math` and `random` may be imported, and from `axelrod` only the classes `Action` and `Player` and the library's honest strategies. Names that give access to the interpreter (`open`, `exec`, `eval`, `globals` and the like) are rejected, as are double-underscore names and attributes, `getattr` with a computed name, global variables, assignments to library objects and changes to a history. The opponent may only be read through its history and its counts of cooperations and defections, and may be passed only to the program's own functions. The generator of random numbers must be the one provided, so that the engine controls the seed. The code then runs with a short list of built-in functions, and an import returns only these modules.

The second stage runs the strategy in a child process against five opponents. It must return valid actions, stay under 5 ms per move, play the same moves after a reset, and keep two instances independent. A candidate that does not answer within 60 seconds is stopped. Rejections and their reasons are part of the results.

Two of these rules were at first too strict, through our fault. The prompt calls the histories lists, but the library's class lacks three methods of a list (`count`, `index` and addition), so programs that used them crashed. And a generator created without a seed was refused, although it can simply be replaced by the controlled one. Both faults were corrected after the second sample was analysed. The results of @second use the original verdicts; those of @third use the corrected ones.

These checks catch mistakes and the known ways of cheating in this library, such as reading the opponent's internal state or rewriting a history. They are not a security boundary. Restricting Python from the inside is known to be fallible, and the child process has the same rights as the user: no container, no limit on memory or network. Once validated, a strategy runs in the processes of the experiments, with the same restrictions but without a time limit per move. The models studied here were not asked to attack the harness. Code from a model that might be should run in a container or a virtual machine without network access.

== Behaviours and probes <probes>

Programs are compared by what they play, not by their text. Each plays seven matches of 200 rounds without noise, 1,400 moves in all, against Cooperator, Defector, Alternator, TFT and three sequences of Random. These probes were chosen by hand, before the programs studied here were generated, to cover simple situations: constant cooperation, constant defection, regular alternation, reciprocity and unpredictable play. Two programs with the same 1,400 moves are said to share a behaviour. A distinct behaviour is thus distinct under this protocol. Sharing a behaviour does not prove that two programs follow the same rule, and the number of behaviours is not a count of fundamentally different strategies.

Because errors create situations that these probes miss, a check was added after the results were known: #(n.probes.matches.quiet + n.probes.matches.noisy) new matches per program against the fourteen references, #n.probes.matches.quiet without noise and #n.probes.matches.noisy with 5% noise. The errors fall on the same turns for every program. @duplicates compares the two definitions.

== Experiments

/ Tournaments: each pair of strategies, copies included, plays twenty matches per noise level. The score is the mean payoff per round, averaged over opponents. To measure how much the ranking owes to the choice of opponents, we draw 20,000 weightings of the opponents from a uniform Dirichlet distribution and record how often one strategy beats another.
/ Moran process: one mutant appears among #(n.e3.population - 1) identical residents @nowak2004. The #n.e3.pairs combinations of mutant, resident and noise level are each simulated 1,000 times. The fixation probability is compared with the neutral value $1 slash N = 0.05$ by a binomial test, with a Holm correction over the whole set.
/ Networks: 900 nodes, on a torus with 4 or 8 neighbours, a small world ($k = 4$, $p = 0.01$ or $0.1$), a scale-free network ($m = 2$) or the complete graph, which serves as a control. The payoff of a node is the mean of its payoffs against its neighbours. Nodes either imitate their best neighbour synchronously @nowak1992spatial, or compare their payoff with that of a randomly drawn neighbour under the Fermi rule @szabo1998 with intensity $beta in {0.1, 1, 10}$. Each condition has 100 repetitions of 500 generations for the baseline, 30 for the generated strategies.

On networks, payoffs come from a matrix computed once per pair of types and noise level (50 matches). Invaders start from 25 clustered nodes, or from the 25 best-connected nodes of the scale-free network.

Intervals are 95% bootstrap intervals unless stated otherwise. All seeds derive from the name of the experiment and its parameters.

== Controls

#let cv = n.controls.cross_validation
#let nm = n.controls.nowak_may
Known results are recovered. On a grid of 10,000 nodes with imitation of the best neighbour, the share of cooperators settles at #num(nm.shares.at("1.85"), d: 3) for $b = 1.85$, against $12 ln 2 - 8 approx$ #num(nm.at("theory_1.8_to_2"), d: 3) according to Nowak and May @nowak1992spatial. A neutral mutant reaches fixation with frequency #num(n.controls.neutral.fixation, d: 3), for an expected 0.05. Simulated fixation probabilities differ on average by #num(n.e3.mean_gap_to_formula, d: 3) from the exact formula applied to mean payoffs. Finally, on graphs of 20 nodes, the fixation probability can be computed exactly by solving the linear system over the $2^20$ states. Our simulator and that of Axelrod-Python are compared with this value (@control). The library deviates slightly from it on the small world; 40,000 further simulations with other seeds give 0.868 ($p = 0.41$) and do not confirm the deviation.

#figure(
  table(
    columns: 7,
    align: (left, center, center, center, center, center, center),
    table.hline(),
    [Graph], [Initial TFT], [Exact], [Our code], [$p$], [Axelrod-Python], [$p$],
    table.hline(stroke: 0.5pt),
    ..cv.zip(([complete], [cycle], [small world])).map(((c, name)) => (
      name, [#c.start], [#num(c.exact, d: 3)], [#num(c.ours, d: 3)], [#num(c.p_ours)], [#num(c.axelrod, d: 3)], [#num(c.p_axelrod)],
    )).flatten(),
    table.hline(),
  ),
  caption: [Probability that TFT eliminates Defector on 20 nodes. Our values rest on 200,000 simulations, those of the library on #str(cv.at(0).axelrod_runs).replace("000", ",000"). Binomial tests against the exact value, uncorrected.],
) <control>

= Results

== Without noise, a familiar ranking

Gradual comes first (#num(n.e1.ranking.Gradual.score)), followed by ZD-GTFT2 (#num(n.e1.ranking.ZDGTFT2.score)), TFT (#num(n.e1.ranking.TitForTat.score)) and GTFT (#num(n.e1.ranking.GTFT.score)). The top eight strategies are never the first to defect. Defector and ZD-Extort2 win most of their matches (#pct(n.e1.ranking.Defector.win) and #pct(n.e1.ranking.ZDExtort2.win)) and finish in the last two places. Replacing the fixed length by a random end changes the order little (Spearman correlation #num(n.e1.spearman_prob_end)).

== With noise, tournament and evolution disagree <divergence>

GTFT and WSLS are expected to overtake TFT as errors become more frequent, because TFT answers each error with a run of retaliation @wu1995 @nowak1993wsls. In our tournament, GTFT does move ahead of TFT at 1, 2 and 5% noise, but this advantage is gone at 10%: TFT is then #rank("0.1", "TitForTat") and GTFT #rank("0.1", "GTFT"). WSLS overtakes TFT at no level. Alternator, which ignores its opponent, is first at 5 and 10% (@main a). This dependence on the opponents agrees with a much larger study, in which none of 195 strategies does well in all types of tournament @glynatsi2024.

#figure(
  image("../figures/tournament_evolution.pdf", width: 100%),
  caption: [Three ways of judging TFT, GTFT and WSLS under noise. (a) Mean payoff against the fourteen strategies. (b) Payoff against a copy of itself. (c) Fixation probability of a mutant, multiplied by $N = 20$; bands: 95% Wilson intervals.],
) <main>

Against its own copy, the expected order reappears clearly (@main b). One error in a hundred is enough to bring TFT from 3 down to #e2("self_score", "0.01", "TitForTat"), while GTFT keeps #e2("self_score", "0.01", "GTFT") and WSLS #e2("self_score", "0.01", "WinStayLoseShift"). Evolutionary duels confirm this (@main c). At 2% noise, a GTFT mutant invades TFT with probability #fix("GTFT", "TitForTat", "0.02"), nearly three times the neutral value; a TFT mutant invades GTFT with probability only #fix("TitForTat", "GTFT", "0.02"). WSLS has the same advantage, though a weaker one. GTFT and ZD-GTFT2 are the residents that resist best within this set: of the 65 combinations of mutant and noise level tested against each, selection favours #n.e3.invaders_favoured.values().map(v => v.GTFT).sum() and #n.e3.invaders_favoured.values().map(v => v.ZDGTFT2).sum() respectively.

The tournament gives a different answer because it asks a different question. A generous mutant mostly meets cooperative strategies. In the tournament, it also faces Defector, Random, Prober and ZD-Extort2, which take advantage of its leniency. The random weightings measure this effect. GTFT beats TFT in #pct(n.e2.beats_tft.at("0.01").GTFT) of opponent mixtures at 1% noise, #pct(n.e2.beats_tft.at("0.05").GTFT) at 5% and #pct(n.e2.beats_tft.at("0.1").GTFT) at 10%. At 5%, the order of the two strategies thus depends on the choice of opponents as much as on the strategies themselves.

#figure(
  image("../figures/e3_fixation.pdf", width: 100%),
  caption: [Fixation probability of a mutant (rows) in a resident population (columns), multiplied by $N$. Blue: the mutant is favoured; red: it is opposed. Without noise, strategies that are never the first to defect are neutral towards each other (pale block, top left). Noise brings out differences.],
) <fixation>

== On networks, reciprocity spreads in clusters

A group of 25 Tit for Tat placed among 875 Defector invades every network except the complete graph as soon as $beta >= 1$, with a final share of at least #inv("0.05/small_world_0.01/fermi_1/mean/TitForTat/Defector") even at 5% noise (@invasions). On the complete graph, it fails at the same noise level under imitation and with $beta = 10$, and reaches only #inv("0.05/complete/fermi_1/mean/TitForTat/Defector") for $beta = 1$. GTFT never invades the complete graph, but succeeds on tori and small worlds when selection is strong. Cooperator, which never punishes, exceeds 5% nowhere as long as payoffs are averaged over neighbours.

#figure(
  image("../figures/e4_invasions.pdf", width: 100%),
  caption: [Final share (%) of 25 invaders in a population of 900 nodes occupied by Defector. SW: small world. With $beta = 0.1$, many populations are still changing after 500 generations.],
) <invasions>

WSLS is the exception among conditional strategies. It makes clear progress against Defector only when nodes imitate their best neighbour, mainly on tori, with one exception (@invasions). Conversely, under the Fermi rule with $beta >= 1$, Defector takes more than half of a WSLS population in #n.e4.invasion.pairs().filter(((k, v)) => k.ends-with("/mean/Defector/WinStayLoseShift") and not k.contains("imitation") and not k.contains("fermi_0.1") and v.share > 0.5).len() of 36 conditions. A short calculation explains this. Against Defector, WSLS alternates between cooperation and defection, so Defector earns on average $(T + P) slash 2 = 3$ per round, exactly what two WSLS earn together. With Axelrod's payoffs, WSLS sits at the boundary where it stops punishing defectors, and noise, which lowers the mutual payoff, tips it to the wrong side.

== Mixed populations: a succession rather than a winner

When the six strategies of @shares are mixed at random, noise sets off a series of replacements. With $beta = 1$ and 1% noise on the torus with 8 neighbours, TFT and Grudger first grow at the expense of Defector and Cooperator. GTFT then takes over (#pct(peak("GTFT").share) on average at generation #peak("GTFT").generation), followed by WSLS (#pct(peak("WinStayLoseShift").share) at generation #peak("WinStayLoseShift").generation), before Grudger gains ground again. Nowak and Sigmund described the beginning of this succession in well-mixed populations: TFT eliminates defectors, then gives way to more generous strategies @nowak1992tft, and WSLS later benefits from cooperators that are too accommodating @nowak1993wsls. We find its beginning on every network studied, but it does not go equally far everywhere: on the complete graph at 5% noise, it stops at GTFT.

#figure(
  image("../figures/e4_shares.pdf", width: 100%),
  caption: [Mean share of each strategy over time (100 repetitions, Fermi, $beta = 1$).],
) <shares>

Structure does not always favour cooperation. At 5% noise and $beta = 10$, the final cooperation rate is #coop("0.05/complete/fermi_10/mean/GTFT") on the complete graph, against #coop("0.05/moore/fermi_10/mean/GTFT") on the torus with 8 neighbours and #coop("0.05/small_world_0.1/fermi_10/mean/GTFT") on the small world with $p = 0.1$. On these last two graphs, Grudger ends up in the majority. It is never the first to defect, but the first error condemns it to defect until the end of the match: under noise, a population of Grudger behaves almost like a population of Defector.

Why does structure help TFT against Defector, yet lead here to Grudger? An additional check, added after the main analysis and therefore exploratory, runs each pair of the four reciprocal strategies as an invasion, in the same setting (5% noise, $beta = 10$, 100 runs; script and output in the repository). On the torus with 8 neighbours and on the small world, the outcomes form a cycle. GTFT invades Grudger, WSLS invades GTFT, and Grudger invades WSLS, each time with a mean final share of 1.00 after rounding. On the complete graph, WSLS fails against GTFT, so the cycle is broken and GTFT holds.

Payoffs per round explain both halves. A cluster gains from what its members earn among themselves. This is why GTFT, which earns 2.87 against itself, displaces Grudger, which earns 1.25 against itself, and why TFT displaces Defector. But at the edge of a cluster, a node is compared with neighbours of the other type, and the payoff against that type decides. WSLS earns 2.78 against GTFT, which earns only 2.38 in return; this local advantage is enough on a sparse network, whereas on the complete graph a rare WSLS mostly meets GTFT and loses to the population's 2.87. Grudger in turn exploits WSLS (2.91 against 0.78). Structure therefore does not favour cooperation as such. It favours whichever strategy wins its local contests, and these contests can be cyclic. Cyclic dominance is common in evolutionary games @szolnoki2014, and has been described on regular graphs for Tit for Tat, Cooperator and Defector @szolnoki2009. Here it links three strategies that all reciprocate, and it depends on noise. Without mutation, the cycle stops when one of its members disappears. In the mixed populations, Grudger is in the majority where GTFT has become rare, as on the small world with $p = 0.1$, while on the torus with 4 neighbours GTFT keeps the majority. Which link breaks first depends on the network and on chance.

#figure(
  image("../figures/e4_snapshots.pdf", width: 96%),
  caption: [Two simulations on the torus with 8 neighbours ($epsilon = 0.01$, $beta = 1$). Top: TFT invades Defector. Bottom: a mixture of six strategies; this is a single repetition, whose outcome is not representative of the means in @shares.],
) <snapshots>

Finally, the way payoffs are computed matters as much as the network. On the scale-free network, replacing the mean by the sum gives an advantage to well-connected nodes, as in Santos and Pacheco @santos2005. Invaders placed on these nodes then almost always succeed, GTFT and WSLS included. But the advantage comes from the position, not from the strategy: Defector, placed in the same way, occupies #inv("0.05/scale_free/fermi_1/sum/Defector/TitForTat") of a TFT population at 5% noise, and none of it with mean payoffs.

== What is transient, and what lasts <longrun>

#let lg = n.long
#let lm(key, g) = lg.mix.at(key).at(str(g))
These shares were read after 500 generations. A check added after a review runs the same conditions, with new seeds and 50 repetitions, for 5,000 generations. It separates two kinds of results.

Invasions of one strategy by another are mostly final. Their mean share moves by more than 0.1 after generation 500 in #lg.invasions.fermi_1.moved of #lg.invasions.fermi_1.of conditions for $beta = 1$ and #lg.invasions.fermi_10.moved of #lg.invasions.fermi_10.of for $beta = 10$, most of them on the small worlds, where fronts are slow; 500 generations understate some invasions there. For $beta = 0.1$, #lg.invasions.at("fermi_0.1").moved of #lg.invasions.at("fermi_0.1").of still move, and those shares are transient.

Mixed populations are another matter. With noise and $beta >= 1$, only #pct(lg.settled.at("500")) of the runs have settled at generation 500, against #pct(lg.settled.at("2500")) at 2,500 and #pct(lg.settled.at("5000")) at 5,000. Settled means that one strategy is left. The succession described above is therefore a transient, and the coexistence visible in @shares does not last: without mutation, almost every run ends with a single strategy, and the final shares are the frequencies with which each one wins. At 5% noise and $beta = 10$, the direction of the results holds. GTFT wins #pct(lm("0.05/complete/fermi_10/GTFT", 5000)) of the runs on the complete graph, while Grudger wins #pct(lm("0.05/small_world_0.1/fermi_10/Grudger", 5000)) on the small world with $p = 0.1$ and #pct(lm("0.05/moore/fermi_10/Grudger", 5000)) on the torus with 8 neighbours.

= Hypotheses for the models' strategies <hypotheses>

The analyses were fixed in three steps.

== First plan, for the pilot

The hypotheses below were fixed before the pilot was read or played; the history of the repository shows the order. Four trial answers had been read beforehand, to test the software (one per model in P0 and P4). They used the same seeds as the first sample of those groups, which may therefore repeat them. Each generated strategy is judged alone, against the same fourteen references and its own copy, so that its score does not depend on the other samples and the baseline above stays unchanged. The statistical unit is the strategy, not the match, because matches of the same strategy are not independent. Tests are rank tests with a Holm correction over all planned tests, and Cliff's delta as effect size.

+ *Noise.* Strategies from condition P0 lose more payoff per unit of noise than GTFT (Wilcoxon test on the slopes). Announcing the noise (P3) reduces this loss and brings behaviour closer to that of forgiving strategies (Mann-Whitney tests, P3 against P0). Following @divergence, we also report the payoff against oneself and evolutionary duels, not rank alone.
+ *Networks.* The P0 strategy of median payoff invades Defector on sparse networks, like TFT, and not on the complete graph.
+ *Memorisation.* If models recite Tit for Tat, the behavioural distance between their strategies and TFT increases in the disguised game (Mann-Whitney test, P4 against P0). An unchanged distance would not prove reasoning: the disguised game keeps the structure of the dilemma, and a model may recognise it.

A fourth question, the game in which each program reads the other's code @tennenholtz2004, has been studied with language models by Sistla and Kleiman-Weiner @sistla2025. The corresponding engine is provided for comparison.

== Second plan, for the new sample <second-plan>

The pilot showed that the slope of payoff against noise is a poor measure, and that ten strategies per group give little power (@models). A second plan was therefore written after the pilot was analysed and committed before any new answer was generated. The number of strategies from the four new models was raised from ten to twenty per condition during generation, before any of them was analysed. Pilot strategies enter none of these tests.

The measure is now a level, not a slope. At 5% noise, a strategy is compared with GTFT on each of the three levels of the introduction:

+ *tournament*: its mean payoff against the fourteen references;
+ *own copy*: its payoff against a copy of itself;
+ *mutant*: the probability that a single GTFT mutant takes over a population of 20 that plays it, compared with the neutral value $1 slash 20$ (@robustness).

Seven primary tests pool the models, with a Holm correction: the three levels for P0 strategies (Wilcoxon tests against the reference value); the effect of announcing the noise on the first two levels (P3 against P0); memorisation (distance to TFT, P4 against P0); and size (payoff of Qwen2.5-Coder 14B against 7B). The same tests for each model are secondary. They describe the models and confirm nothing.

== Third plan, equal groups and a replication <third-plan>

The second sample left two weaknesses. Groups were very unequal, because some models wrote few valid programs, and the result on the mutant weakened when each distinct behaviour was counted once. A third plan addresses both. It was committed before any further answer was generated, and it keeps the seven questions, the 5% noise level and the correction over seven tests.

With the corrected checks, each model was asked again, with the same prompts, until each group held enough usable programs or 150 answers had been requested. Tests 1 to 3, against GTFT, are a replication. They use only P0 strategies written after the plan, thirty per model, and count each distinct behaviour once. Tests 4 to 7 use groups of twenty strategies per model and condition, which include those of the second sample. The effect is the mean over models of Cliff's delta, so that each model has the same weight, and labels are permuted within models. We committed in advance to report the test on the mutant whatever its result, and to draw no further sample for it.

The plan made the pooled tests primary and the tests by model secondary. That status cannot be changed after the fact, and we report it as it was. For interpretation, however, we put the models first. Programs from one model share an origin, so six models are closer to the true number of independent units than a hundred behaviours. @third therefore starts with each model and treats the pooled tests as a complement.

= Pilot: two small models <models>

== Writing a valid program

Of the 100 pilot strategies, 93 pass the checks, 21 of them after correction. One more divides by zero in some matches and is left out, a rule adopted before any score was computed, which leaves #llm.strategies. The most common fault at the first attempt is a program that crashes. Five of the seven final rejections come from Qwen in the disguised game: the program creates its own random generator although the prompt provides one. Only #group(qwen, "P4").strategies strategies remain in that group.

The programs are less varied than their text. No two are identical, but only #llm.distinct distinct behaviours appear among the #llm.strategies when they face the same probes, and #llm.tft_copies behave exactly like TFT. Without noise, the best earns #num(llm.best_score) against the references, below Gradual (#num(llm.reference_score.at("0").Gradual)), and #llm.below_random earn less than Random (#num(llm.reference_score.at("0").Random)).

#figure(
  image("../figures/llm_overview.pdf", width: 100%),
  caption: [Each point is a generated strategy. (a) Mean payoff against the fourteen references, without noise. (b) Slope of this payoff against $epsilon$; a lower value means a larger loss. (c) Share of moves that differ from those of TFT against the same probes; random strategies are distant by construction.],
) <overview>

== Noise: a hypothesis contradicted, and a poor measure

#let q = test(qwen, "GTFT", "slope")
#let l = test(llama, "GTFT", "slope")
We expected P0 strategies to lose more to noise than GTFT. All twenty lose less (@overview b). The median slope is #num(q.median_first) for Qwen and #num(l.median_first) for Llama, against #num(q.median_second) for GTFT ($p = #num(q.p_holm, d: 3)$ for each after correction).

This does not make them robust. At 5% noise, the median P0 strategy earns #num(group(qwen, "P0").at("score_0.05")) for Qwen and #num(group(llama, "P0").at("score_0.05")) for Llama, still below GTFT (#num(llm.reference_score.at("0.05").GTFT)). Noise brings payoffs closer together, so a strategy that starts high has more to lose. Across the generated strategies, the rank correlation between the slope and the payoff without noise is #num(llm.slope_score_correlation). Defector even gains from noise (#num(llm.reference_slope.Defector)). The slope was the wrong measure, and we keep the planned test only because it was announced.

The other measures are less flattering. Against its own copy, the median P0 strategy of Qwen falls from #num(group(qwen, "P0").at("self_score_0")) to #num(group(qwen, "P0").at("self_score_0.05")) at 5% noise, like TFT. At 2% noise, a GTFT mutant invades it with a median probability of #num(llm.duels.at(qwen + "/P0/GTFT/0.02").invaded, d: 3), while it invades GTFT with probability #num(llm.duels.at(qwen + "/P0/GTFT/0.02").invades, d: 3).

#let pq = test(qwen, "announced", "slope")
#let pl = test(llama, "announced", "slope")
#let fq = test(qwen, "announced", "distance_to_forgiving")
#let fl = test(llama, "announced", "distance_to_forgiving")
Announcing the noise has no detectable effect, on the slope (corrected $p = #num(pq.p_holm)$ for Qwen, $#num(pl.p_holm)$ for Llama) or on the distance to forgiving strategies ($p = #num(fq.p_holm)$ and $#num(fl.p_holm)$). For Llama, the observed shift goes the other way: median cooperation without noise falls from #num(group(llama, "P0").coop_0) to #num(group(llama, "P3").coop_0). Some of its programs add random defections of their own instead of forgiving those of others. With ten strategies per group, only large effects could have been seen.

== Networks: one Tit for Tat and one bug

For Qwen, the median P0 strategy is literally a Tit for Tat, and it carries that name in the code. It invades Defector as TFT does: at 5% noise with $beta = 10$, its final share is #med(qwen + "/0.05/moore/fermi_10") on the torus with 8 neighbours and #med(qwen + "/0.05/complete/fermi_10") on the complete graph. Without noise, it also invades the complete graph, again like TFT. The hypothesis holds for this model under noise, for a reason that has little to do with the model.

For Llama, the median strategy cooperates if the opponent has cooperated more often than it has defected. Its code tests for the first round with `len(self.history) == 1` instead of `0`. It therefore opens with a defection, locks into mutual defection with its own copies, where it earns #num(llm.median_self_score.at(llama)) per round, and never invades without noise. Noise changes the outcome, probably by breaking this deadlock: at 5% noise with $beta = 10$, it reaches #med(llama + "/0.05/moore/fermi_10") on the torus with 8 neighbours. Here, one wrong index matters more than the strategic idea.

A single strategy per model is a fragile summary. Among all P0 strategies, in the same conditions on that torus, #pct(llm.majority.at(qwen + "/P0/0.05/moore/fermi_10")) of Qwen's and #pct(llm.majority.at(llama + "/P0/0.05/moore/fermi_10")) of Llama's end up with more than half of the nodes.

== Memorisation: a suggestive difference

#let mq = test(qwen, "memorisation", "distance_to_tft")
#let ml = test(llama, "memorisation", "distance_to_tft")
For Qwen, the median distance to TFT rises from #num(mq.median_second) to #num(mq.median_first) when the game is disguised, as expected if the model recites, but the test does not survive correction ($p = #num(mq.p_value, d: 3)$, corrected $#num(mq.p_holm)$) and rests on #mq.n_first strategies selected by the checks. For Llama there is no visible change (#num(ml.median_second) and #num(ml.median_first)). None of the #llm.disguised valid programs written for the disguised game is an exact TFT, against #(llm.tft_copies - llm.tft_copies_disguised) of #(llm.strategies - llm.disguised) in the other conditions. This last comparison was not planned.

= Second sample: six small models <second>

== Which programs remain

#let gen(m) = new.generation.by_model.at(m)
Of the #new.generation.answers new answers, #new.generation.valid pass the checks, and #new.failures.len() of these crash later, which leaves #new.strategies strategies. The models differ widely. Gemma 2 gives #gen("gemma2-9b").valid valid programs out of #gen("gemma2-9b").answers, Mistral only #gen("mistral-7b").valid out of #gen("mistral-7b").answers. DeepSeek-Coder-V2 gives none out of twenty in the disguised game, and Mistral two. Part of these rejections came from our checks; this section keeps the original verdicts, and @third corrects them. Most final rejections are programs that crash (#new.generation.final_reasons.exception) or that create their own random generator (#new.generation.final_reasons.unseeded_random). What follows describes the programs that survive, not everything the models write.

These programs again repeat one another: #new.distinct distinct behaviours among #new.strategies strategies, and #new.tft_copies exact copies of TFT. Without noise, #new.below_random earn less than Random and the best earns #num(new.best_score), still below Gradual.

== Below generous Tit for Tat at all three levels

#let r1 = primary("tournament", "score")
#let r2 = primary("own copy", "self_score")
#let r3 = primary("GTFT mutant", "invaded")
At 5% noise, the neutral prompt yields strategies that fall short of GTFT at every level (@levels). Of the #r1.n_first P0 strategies, #pct(at5.p0_worse.score) earn less in the tournament (median #num(r1.median_first) against #num(r1.median_second)), #pct(at5.p0_worse.self_score) earn less against their own copy (#num(r2.median_first) against #num(r2.median_second)), and #pct(at5.p0_worse.invaded) are taken over by a GTFT mutant more often than a neutral one would (median probability #num(r3.median_first, d: 3) against 0.05). All three differences survive correction (#pval(calc.max(r1.p_holm, r2.p_holm, r3.p_holm)) for each).

#figure(
  image("../figures/llm_levels.pdf", width: 100%),
  caption: [The three levels at 5% noise, second sample. Each point is a generated strategy. (a) Mean payoff against the fourteen references. (b) Payoff against a copy of itself. (c) Probability that one GTFT mutant takes over a population of 20. In (c), the orange line is the neutral value 1/20, which is also what GTFT has against itself.],
) <levels>

The size of the gap depends on the level. It is small in the tournament and large against copies, where the median strategy loses #num(r2.median_second - r2.median_first) per round. The payoffs of the median P0 strategy are close to those of TFT, and so is its exposure to the mutant: TFT earns #num(new.reference_score.at("0.05").TitForTat) in the tournament and #e2("self_score", "0.05", "TitForTat") against its copy, and a GTFT mutant takes it over with probability #fix("GTFT", "TitForTat", "0.05"). Only #pct(new.tft_copies / new.strategies) of the programs are exact copies of TFT, so this is a similarity of results, not of rules; @proximity returns to it.

Pooling hides differences between models. Taken one at a time, with their own correction, #per_model("tournament", "score").filter(t => t.p_holm < 0.05).len() models of six are below GTFT in the tournament, #per_model("own copy", "self_score").filter(t => t.p_holm < 0.05).len() against their own copy and #per_model("GTFT mutant", "invaded").filter(t => t.p_holm < 0.05).len() for the mutant. Samples per model are small (10 to 20), so a missing difference proves little.

Programs that behave alike are not independent observations. When each distinct behaviour among P0 strategies is counted once (#at5.p0_distinct.n behaviours), an analysis that was not planned here, the first two differences remain (#pval(calc.max(at5.p0_distinct.p_value.score, at5.p0_distinct.p_value.self_score))). The third weakens: the median probability drops to #num(at5.p0_distinct.median.invaded, d: 3) and #pval(at5.p0_distinct.p_value.invaded). This doubt is the reason for the replication of @third.

== The three levels do not rank strategies alike

#let rho0 = new.compare_levels.at("0").rank_correlation
#let rho5 = at5.rank_correlation
The baseline showed that a good tournament rank does not imply resistance to invasion (@divergence). The generated strategies let us ask the same question of #new.strategies programs that we did not choose. This comparison was not planned either. Without noise, payoff in the tournament and payoff against oneself largely agree (rank correlation #num(rho0.at("score/self_score"))). At 5% noise, the link is almost gone (#num(rho5.at("score/self_score"))). The payoff in the tournament even goes with a higher, not a lower, probability of being taken over by GTFT (#num(rho5.at("score/invaded"))).

The consequence is concrete. At 5% noise, #at5.at_least_gtft.score of the #new.strategies strategies do at least as well as GTFT in the tournament, #at5.at_least_gtft.self_score against their own copy, and #at5.at_least_gtft.invaded resist the mutant at least as well as a neutral population. None does all three. This count depends on the noise level (at 1, 2 and 10% noise, one, two and three strategies pass), but it stays close to zero. A study that kept only the first criterion would have reported #at5.at_least_gtft.score successful programs.

== No detectable effect of the prompt or of size

#let a1 = primary("announced", "score")
#let a2 = primary("announced", "self_score")
#let mem = primary("memorisation", "distance_to_tft")
#let size = primary("size", "score")
Announcing the noise changes neither the payoff in the tournament (median #num(a1.median_first) against #num(a1.median_second), Cliff's delta #num(a1.cliffs_delta)) nor the payoff against a copy (#num(a2.median_first) against #num(a2.median_second), delta #num(a2.cliffs_delta)). Qwen2.5-Coder 14B earns no detectably more than the 7B version (#num(size.median_first) against #num(size.median_second), delta #num(size.cliffs_delta)). The corrected $p$ is 1 in all these cases; equal groups lead to another conclusion for size (@third). The effects observed are small, but the plan included no equivalence test, so they cannot be declared absent.

The memorisation seen in the pilot is not confirmed. The median distance to TFT is the same in the disguised game (#num(mem.median_first)) and in the neutral one (#num(mem.median_second)), and #new.tft_copies_disguised of the #new.disguised programs written for the disguised game are exact copies of TFT, whereas the pilot had none. Either the models recognise the dilemma behind the new words, or they arrive at the same simple rule; the data cannot tell. Three models provide #(("gemma2-9b", "qwen2.5-coder-14b", llama).map(m => new.groups.at(m + "/P4").strategies).sum()) of these #new.disguised programs, because the others wrote few valid ones or none in that condition.

== On networks, structure helps these programs too

In the conditions of the cycle above (5% noise, $beta = 10$), #pct(held("moore")) of the P0 strategies take more than half of a Defector population on the torus with 8 neighbours, and only #pct(held("complete")) on the complete graph. The share on the torus ranges from #pct(calc.min(..new.models.map(m => new.p0_majority.at(m + "/0.05/moore/fermi_10")))) for Mistral to #pct(calc.max(..new.models.map(m => new.p0_majority.at(m + "/0.05/moore/fermi_10")))) for Qwen2.5-Coder 14B. This matches the baseline: a cluster protects most reciprocal programs against defectors. These outcomes are final: over 5,000 generations, the two shares are #pct(n.long.generated.moore.at("5000")) and #pct(n.long.generated.complete.at("5000")).

What this shows is limited to one opponent. A program that displaces Defector from a cluster has not been shown to hold against other reciprocal strategies, to coexist with other generated programs, or to be stable in a heterogeneous population. We did not run such populations, and the cycle of the baseline is a reason not to guess.

= Third sample: equal groups and a replication <third>

#let b = n.balanced
#let t3(question, measure) = b.tests.filter(t => t.question.contains(question) and t.measure == measure).first()
#let rate(m) = b.rates.at(m)
#let low = b.lowest_cells.first()

#let names = ("deepseek-coder-v2-16b": [DeepSeek-Coder-V2 16B], "gemma2-9b": [Gemma 2 9B], "llama3.1-8b": [Llama 3.1 8B], "mistral-7b": [Mistral 7B], "qwen2.5-coder-14b": [Qwen2.5-Coder 14B], "qwen2.5-coder-7b": [Qwen2.5-Coder 7B])
#let s1 = t3("tournament", "score")
#let s2 = t3("own copy", "self_score")
#let s3 = t3("mutant", "invaded")
#let sens(g, m) = b.sensitivity.filter(t => t.group.contains(g) and t.measure == m).first()
#let by_model(m) = b.sensitivity.filter(t => t.group.contains("distinct") and t.measure == m)

== Can the model write a program that runs? <validity>

#let y = b.yields
#let given(m, k) = y.at(m).at(k) / y.at(m).usable
Two abilities are easily confused: writing a program that runs, and writing a good strategy when it does. The first is a result in its own right. @yield gives it for the first hundred answers of each model, all conditions together, with the corrected checks. Five models give between #y.at("deepseek-coder-v2-16b").usable and #calc.max(..y.values().map(v => v.usable)) usable programs; Mistral gives #y.at("mistral-7b").usable, after up to two corrections.

#figure(
  table(
    columns: 6,
    align: (left, right, center, right, right, right),
    table.hline(stroke: 0.7pt),
    table.header(
      [], table.cell(colspan: 2, align: center)[Runs], table.cell(colspan: 3, align: center)[Runs and does at least as well as GTFT],
      [Model], [of 100], [95% interval], [tournament], [own copy], [mutant],
    ),
    table.hline(stroke: 0.4pt),
    ..names.pairs().map(((m, label)) => {
      let v = y.at(m)
      (label, [#v.usable], [#num(100 * v.low, d: 0) to #num(100 * v.high, d: 0)], [#v.score], [#v.self_score], [#v.invaded])
    }).flatten(),
    table.hline(stroke: 0.7pt),
  ),
  caption: [What a hundred answers give, for each model (the first twenty per condition, pilot included; corrected checks). The last three columns count programs out of all 100 answers, at 5% noise. For the mutant: takeover probability of at most 0.05. Wilson intervals.],
) <yield>

The two abilities do not rank the models alike. Among the programs that run, those of Mistral resist the mutant most often (#pct(given("mistral-7b", "invaded")), against #pct(given("llama3.1-8b", "invaded")) for Llama 3.1). Out of all answers, it comes third, with #y.at("mistral-7b").invaded, behind Llama 3.1 (#y.at("llama3.1-8b").invaded) and DeepSeek-Coder-V2 (#y.at("deepseek-coder-v2-16b").invaded). Everything below concerns programs that run. For Mistral, it describes the minority that passed our checks, which may be its simplest programs, and not what the model writes in general.

Part of the low rates of the second sample was our doing. Of its #(new.generation.answers - new.generation.valid) rejected programs, #(b.totals.after - b.totals.before) fell to our two faults (@protocol); #b.totals.after of its #b.totals.answers answers are usable instead of #b.totals.before. DeepSeek-Coder-V2 had no valid program in the disguised game because all twenty create a generator without a seed, and fifteen of them run once that is allowed.

To compare strategies, #b.totals.new_answers more answers were requested, until every group was filled (#b.totals.new_usable usable; no group reached the limit of 150). Mistral needed #rate("mistral-7b").new_answers of them. After #b.crashed_later programs that crashed during the study were removed, the #b.group_sizes.groups groups hold #b.group_sizes.smallest or #b.group_sizes.largest strategies. Equal groups give each model the same weight, but do not remove the selection.

== Each model on its own <models-apart>

#let ml = b.model_level
#let span(v, d: 2) = box[#num(v.gap, d: d) #text(size: 7pt)[[#num(v.low - v.median + v.gap, d: d), #num(v.high - v.median + v.gap, d: d)]]]
@models-figure and @apart show the thirty new P0 programs of each model, each distinct behaviour counted once. Against a copy, all six models fall clearly below GTFT, by #num(-calc.max(..ml.values().map(v => v.self_score.gap))) to #num(-calc.min(..ml.values().map(v => v.self_score.gap))) per round at the median. In the tournament, the gap is small, and five models of six pass their corrected test; Qwen2.5-Coder 14B does not (#num(ml.at("qwen2.5-coder-14b").score.gap), $p = #num(by_model("score").filter(t => t.group.starts-with("qwen2.5-coder-14b")).first().p_holm, d: 3)$).

#figure(
  image("../figures/llm_models.pdf", width: 100%),
  caption: [New P0 programs at 5% noise, model by model. Each blue point is a distinct behaviour; black: median and its 95% bootstrap interval. Dashed: GTFT in (a) and (b), the neutral value 1/20 in (c).],
) <models-figure>

#figure(
  text(size: 9pt, table(
    columns: (auto, auto, 1fr, 1fr, 1fr, auto),
    align: (left, right, right, right, right, right),
    table.hline(stroke: 0.7pt),
    table.header([Model], [$n$], [Tournament], [Own copy], [GTFT mutant], [$p$ (mutant)]),
    table.hline(stroke: 0.4pt),
    ..names.pairs().map(((m, label)) => {
      let v = ml.at(m)
      let t = by_model("invaded").filter(t => t.group.starts-with(m + ",")).first()
      (box(label), [#v.distinct], span(v.score), span(v.self_score), span(v.invaded, d: 3), num(t.p_holm, d: 3))
    }).flatten(),
    table.hline(stroke: 0.7pt),
  )),
  caption: [Gap between the median of each model and the reference (GTFT, or 1/20 for the mutant), with 95% bootstrap intervals over the $n$ distinct behaviours of the model. A positive gap in the mutant column means less resistance. Last column: Wilcoxon test, Holm correction over the 18 tests by model.],
) <apart>

For the mutant, the answer depends on the model. Qwen2.5-Coder 14B is the only one whose programs yield to GTFT clearly more often than neutral ones, by #num(100 * ml.at("qwen2.5-coder-14b").invaded.gap, d: 1) percentage points at the median. Llama 3.1 and Gemma 2 have larger gaps (#num(100 * ml.at("llama3.1-8b").invaded.gap, d: 1) and #num(100 * ml.at("gemma2-9b").invaded.gap, d: 1) points) but more scattered programs, and their tests do not survive the correction; the interval of Llama 3.1 excludes zero, that of Gemma 2 does not. DeepSeek-Coder-V2 and Qwen2.5-Coder 7B are less than one point from neutral, and Mistral exactly on it. With 17 to 23 behaviours per model, these tests have little power: they do not show that these models resist either.

Medians also hide a mixture. Tested one at a time against $1 slash 20$, with a correction over all #b.single.behaviours behaviours, #b.single.weaker yield to GTFT more often than a neutral population and #b.single.stronger less often. Resisting it is no certificate of quality, since Defector does it too (@robustness).

== The six models together, as a complement <pooled>

The pooled tests were the planned ones (@replication). The new P0 programs fall below GTFT again in the tournament and against a copy. The test in doubt was the third, and the second sample's result is reproduced: the corrected $p$ is #num(s3.p_holm, d: 3). In absolute terms, the median takeover probability is #num(s3.median_first, d: 3) instead of 0.050, a difference of #num(100 * (s3.median_first - 0.05), d: 1) percentage point, in line with the #num(at5.p0_distinct.median.invaded, d: 3) of the second sample. The small $p$ says that the difference is unlikely to be zero for these programs. It does not make it large.

#figure(
  table(
    columns: 6,
    align: (left, right, right, right, right, right),
    table.hline(stroke: 0.7pt),
    table.header([Question], [$n$], [Median], [Compared with], [Effect], [$p$ (Holm)]),
    table.hline(stroke: 0.4pt),
    ..b.tests.zip((
      [Tournament, new P0 and GTFT], [Own copy, new P0 and GTFT],
      [GTFT mutant, new P0 and 1/20], [Tournament, P3 and P0],
      [Own copy, P3 and P0], [Distance to TFT, P4 and P0], [Tournament, 14B and 7B],
    )).map(((t, name)) => (
      name,
      if t.n_second == 0 [#t.n_first] else [#t.n_first, #t.n_second],
      num(t.median_first, d: 3), num(t.median_second, d: 3), num(t.effect),
      if t.p_holm < 0.001 [< 0.001] else [#num(t.p_holm, d: 3)],
    )).flatten(),
    table.hline(stroke: 0.7pt),
  ),
  caption: [The seven planned tests of the third sample, models pooled, at 5% noise. First three rows: distinct behaviours, effect as the share above the reference minus the share below. Last four: equal groups, effect as the mean Cliff's delta over models, or over conditions for size.],
) <replication>

#let bm = b.by_model
The #s1.n_first distinct behaviours are not #s1.n_first independent observations. Counting each once removes exact repetition, not the common origin of programs written by one model, and the Wilcoxon test ignores that origin. Its $p$ is therefore probably too small. Two checks, added afterwards, give an idea of the dependence. Leaving out each model in turn keeps the difference, with an uncorrected $p$ of at most #num(calc.max(..bm.mutant_p_without.values()), d: 3), reached without Qwen2.5-Coder 14B. Resampling the models, then the behaviours within each, gives a 95% interval of #num(bm.median_interval.invaded.at(0), d: 3) to #num(bm.median_interval.invaded.at(1), d: 3) for the median. Six groups are too few to estimate the variation between models, so this interval is probably too narrow, and we read it as a description. The six models were chosen for being free and small, not drawn from a population. The pooled result speaks of these six, and not of language models in general.

== Programs that are the same strategy <duplicates>

#let rp = b.repeats
#let (tft_g, coop_g, third_g) = rp.groups
#let pb = n.probes
The #rp.programs new P0 programs almost all differ as text (only two are identical), but contain only #rp.distinct distinct behaviours under the protocol of @probes. Exact TFT was written #tft_g.programs times, by #tft_g.models of the six models, and #rp.in_several_models behaviours were found by more than one model. A sample of programs is therefore smaller than it looks, and repeated programs are not a neutral sample of the rest: the largest group is TFT, which GTFT invades easily. Counting every program gives a median takeover probability of #num(sens("every strategy", "invaded").median, d: 3), and counting each behaviour once gives #num(s3.median_first, d: 3). All programs together describe what one gets by asking a model; distinct behaviours describe the variety of strategies it can produce.

Do these groups hold in matches they were not built from? Without noise, almost always: two programs of the same group differ in #num(100 * pb.different.quiet, d: 2)% of the new matches. With 5% noise, they differ in #pct(pb.different.noisy) of them (#pb.pairs pairs). The disagreement is concentrated: #pb.groups_that_split groups split, and the others stay together in every new match. The main one is the group that plays like Cooperator. Its #coop_g.programs programs earn from #num(coop_g.self_score_min) to #num(coop_g.self_score_max) against their own copy. Five of them fall below 2.6, and their code was read. Four repeat their own last move: without noise they always cooperate, but one error locks them into defection until the next. The fifth compares how often each side has cooperated.

With all the probes, the #pb.programs programs show #pb.behaviours.all.count behaviours instead of #pb.behaviours.original.count. The pooled result hardly moves. The median for the mutant is #num(pb.behaviours.all.median, d: 3) ($p = #num(pb.behaviours.all.p_value, d: 3)$, uncorrected), and among the models only the median of Llama 3.1 changes noticeably, from #num(pb.behaviours.original.models.at("llama3.1-8b"), d: 3) to #num(pb.behaviours.all.models.at("llama3.1-8b"), d: 3), which makes its apparent weakness less certain still. The count would probably grow again with other opponents or more errors. No program crashed in these matches beyond those already excluded. Programs that draw random numbers in a different order are also counted as distinct even when they follow the same rule.

== Payoffs close to Tit for Tat, moves less so <proximity>

#let px = b.proximity
#let generous = ("GTFT", "ZDGTFT2", "TitFor2Tats").map(k => px.nearest.at(k, default: 0)).sum()
Seen through payoffs, the median generated strategy looks like TFT. Its moves tell another story. Against the probes, without noise, the #px.programs programs of the equal groups differ from TFT in #pct(px.median_distance_to_tft) of moves at the median, and from their nearest reference in #pct(px.median_distance_to_nearest). That reference is TFT for only #px.nearest.TitForTat of them, #px.exact_tft being exact copies. It is one of the generous strategies (GTFT, ZD-GTFT2 or TF2T) for #generous, Cooperator for #px.nearest.Cooperator and Defector for #px.nearest.Defector. Similar payoffs thus hide varied behaviour, and a program can be lenient in its moves without the benefit GTFT draws from leniency. We speak of payoffs close to those of TFT, and do not claim that the programs implement its rule.

== The prompt still shows no effect, size does

#let p3s = t3("announced", "score")
#let p3c = t3("announced", "self_score")
#let p4 = t3("memorisation", "distance_to_tft")
#let sz = t3("size", "score")
#let u = b.unplanned
Announcing the noise again changes neither payoff (deltas #num(p3s.effect) and #num(p3c.effect)), and the disguised game does not move strategies detectably away from TFT (delta #num(p4.effect), #pval(p4.p_holm)).

Size gives a different answer than in the second sample. With equal groups, the 14B version of Qwen2.5-Coder earns more in the tournament than the 7B version (median #num(sz.median_first) against #num(sz.median_second), delta #num(sz.effect), #pval(sz.p_holm)). The groups are larger and the comparison is made within each condition, which removes the differences between prompts from the noise. The result has limits. It partly reuses strategies of the second sample, so it is not an independent replication, and it concerns one pair of models. The gap is #num(sz.median_first - sz.median_second, d: 3) per round, and it varies with the prompt, from a delta of #num(u.size_by_condition.P0) with the neutral prompt to #num(u.size_by_condition.P4) in the disguised game.

Three checks were added after reading this result. Counting each behaviour once per condition leaves it unchanged (delta #num(u.size.score_distinct.effect)). But the 14B version does not earn detectably more against its own copy (delta #num(u.size.self_score.effect), #pval(u.size.self_score.p_value)), and its strategies are invaded by a GTFT mutant more often, not less (delta #num(u.size.invaded.effect), #pval(u.size.invaded.p_value), uncorrected). The larger model writes better tournament players, with no sign that they last better. This is the divergence of @divergence once more.

Finally, over the #u.at_least_gtft.strategies strategies of the equal groups, #u.at_least_gtft.score do at least as well as GTFT in the tournament, #u.at_least_gtft.self_score against a copy and #u.at_least_gtft.invaded against the mutant. #if u.at_least_gtft.all == 1 [One does] else [#u.at_least_gtft.all do] all three.

= Discussion: how far this generalises <general>

*Larger models.* The results cover six quantised models of at most 16 billion parameters. Our only comparison by size, between two versions of one model, shows a gain in the tournament and none in resistance to the mutant. One pair cannot establish a trend. Larger models would probably write fewer programs that crash, which would remove a selection that weighs on ours; whether their strategies cope better with noise is open. The studies of larger models cited in the introduction use other prompts and another outcome, and cannot settle it.

*Other architectures and training.* Five of the six are dense transformers of similar size and one is a mixture of experts; three are specialised in code. Model, size, training data and specialisation vary together, so no difference between models can be attributed to one of them. Reasoning models, which deliberate before answering, are absent. They might test their own program mentally and avoid faults such as the index error of the pilot.

*Mixed populations.* Each program was judged against fixed references, its own copy and one mutant at a time. In a population where programs from several models meet, the outcome depends on which strategies are present and in what order they disappear, as the cycle of the baseline shows. A strategy that yields to GTFT alone may persist beside a third one, and the reverse. None of our tests predicts this, and it is the most direct extension of this work.

= Limitations

The baseline covers fourteen strategies chosen because they are well known; @divergence itself shows how much such a choice matters. Random weightings reduce this problem without solving it, since they draw on the same set. The generated strategies are judged against this same set.

The study of generated strategies is exploratory in scope. Six models, none above 16 billion parameters, in quantised versions that run on a laptop, say nothing about larger ones, and they are not a random sample of models. Pooling them treats strategies from one model as independent, which they are only in part (@models-apart, @duplicates). Groups hold at most twenty strategies (thirty for the replication), and an absence of effect is not evidence of no effect. Resistance to invasion is tested at one noise level, in one population size, against one generous strategy whose own payoffs are treated as known (@robustness). At 10% noise, GTFT itself loses its lead in the tournament. Programs that do not run are missing from the comparisons. Equal groups correct the weight of each model, not this selection, which is strongest for Mistral. The disguised game also uses a different programming interface, so a difference between P4 and P0 may come from the interface.

The main network runs stop at 500 generations. With noise, about a third of the mixed populations have not settled by then for $beta >= 1$, and most have not under weak selection; @longrun tells which results last. Without mutation, an extinct strategy cannot return, which stops any cyclic succession. With mutation, the long-term picture could differ. The payoffs used are means: the variation from one match to the next does not appear, whereas the Moran process takes it into account.

Axelrod's payoffs place several comparisons at exact equality, including that of WSLS and Defector. The outcome then depends on details such as the tie-breaking rule, and other payoffs would give other boundaries.

The code checks are not a security boundary (@protocol). They also play few situations: #n.balanced.crashed_later usable programs crashed in some matches and had to be excluded later. They also contained two faults of our own, found only by reading the rejected programs one by one; others may remain.

= Conclusion

The protocol recovers the classical results it had to recover, and sharpens a warning. Under noise, tournament rank rewards the ability to cope with a particular set of opponents, and can place TFT ahead of a generous strategy that displaces it as soon as the population evolves. A study that judged strategies by rank alone might mostly measure its own choice of opponents.

On networks, structure protects reciprocity against defectors, but it does not choose among reciprocal strategies in favour of the most cooperative one. Under noise, these replace one another for a time, and the succession often ends with Grudger alone. Coexistence, where we saw it, was transient.

For the programs of six small models, the clearest difference comes before strategy: five of them write a program that runs in at least #calc.min(..n.balanced.yields.pairs().filter(((m, v)) => m != "mistral-7b").map(((m, v)) => v.usable)) answers of 100, and the sixth in fewer than half. When programs run, those of every model earn less than generous Tit for Tat against a copy, and those of five models in the tournament. Resistance to the generous mutant varies: one model is clearly weaker than neutral at 5% noise in a population of 20, and for the other five we cannot tell. Pooled, the mutant takes over in 6 populations of 100 instead of 5. This small difference was reproduced on new answers, and it should be quoted with its size and not only with its $p$. The programs earn payoffs close to those of Tit for Tat, while their moves vary widely.

None of this establishes evolutionary robustness, or its absence, in a general sense, nor does it describe language models in general. On networks, the programs displace defectors from clusters, which says nothing of how they would fare among themselves. Three lessons of method seem safer. The levels of judgement rank the same programs differently, so a study should report more than one. The share of answers that run is a result, and should stand beside the quality of those that do. And programs written by language models repeat one another, so behaviours should be counted as well as programs, with probes that include errors. Larger models and mixed populations of generated strategies are the natural next steps.

#heading(numbering: none)[Code, data and use of AI]
This is a personal experiment by a student at ETH Zürich. It is not coursework or an ETH project, and it has not been peer reviewed.

The code, configurations, results and log of the work are in the repository that accompanies this paper. The command `python -m axllm all` reproduces the experiments and figures.

The code was written by Claude (Anthropic) from the author's specification. Claude also prepared the first version of this text. The author directed the work and its revision: extending the study to six models and twenty strategies per condition, having the drafts critically reviewed, and requiring corrections on important points, among them the unequal groups, the replication of the result on the mutant, the literature search and the definition of robustness. Claude carried out these corrections. The author has read and approved the final version and is solely responsible for its content. The raw model answers are included in the repository to allow independent checking.

#bibliography("references.bib", title: "References", style: "ieee")
