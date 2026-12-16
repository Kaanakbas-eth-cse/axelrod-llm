// Compile from the repository root:  python article/build.py
// Every result quoted in the text is read from numbers.json.
#let n = json("numbers.json")
#let fr(x, d: 2) = {
  let s = str(calc.round(float(x), digits: d))
  let parts = s.split(".")
  let dec = if parts.len() > 1 { parts.at(1) } else { "" }
  while dec.len() < d { dec += "0" }
  if d == 0 { parts.at(0) } else { parts.at(0) + "," + dec }
}
#let pct(x) = [#fr(100 * x, d: 0) %]
#let e2(table, eps, name, d: 2) = fr(n.e2.at(table).at(eps).at(name), d: d)
#let rang(eps, name) = fr(n.e2.rank.at(eps).at(name), d: 0)
#let fix(m, r, eps) = fr(n.e3.fixation.at(m + ">" + r + "/" + eps), d: 3)
#let inv(key) = pct(n.e4.invasion.at(key).share)
#let coop(key) = fr(n.e4.mix.at(key).cooperation)
#let peak(name) = n.e4.peak.at("0.01/moore/fermi_1/" + name)

#set document(title: "Rang en tournoi et robustesse évolutive dans un dilemme du prisonnier bruité")
#set page(paper: "a4", margin: (x: 2.4cm, y: 2.4cm), numbering: "1")
#set text(lang: "fr", font: "New Computer Modern", size: 10.5pt)
#set par(justify: true, leading: 0.62em, first-line-indent: 1.2em)
#set heading(numbering: "1.1", supplement: [section])
#show heading: set block(above: 1.3em, below: 0.7em)
#show heading.where(level: 1): set text(size: 12.5pt)
#show heading.where(level: 2): set text(size: 11pt)
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(first-line-indent: 0pt)
#show figure.where(kind: table): set figure.caption(position: top)
#set figure(placement: auto)
#show math.equation: it => { show ",": math.class("normal", ","); it }
#set table(stroke: none, inset: (x: 6pt, y: 3.5pt))

#align(center)[
  #text(size: 16pt, weight: "bold")[Rang en tournoi et robustesse évolutive \ dans un dilemme du prisonnier bruité]
  #v(0.2em)
  #text(size: 11.5pt)[Protocole et résultats de référence pour l'étude \ de stratégies écrites par des modèles de langage]
  #v(0.5em)
  kakbas \
  #text(size: 9.5pt)[16 décembre 2026 · document de travail]
]

#v(0.6em)
#block(inset: (x: 1.2cm))[
  #set text(size: 9.5pt)
  #set par(first-line-indent: 0pt)
  *Résumé.* Nous mettons en place un protocole pour évaluer des stratégies du dilemme du prisonnier itéré écrites sous forme de code par des modèles de langage, face au bruit et sur des réseaux. Avant de l'appliquer à ces modèles, nous le validons sur quatorze stratégies classiques. Un point ressort. Sous bruit, le classement en tournoi et la robustesse évolutive se séparent : avec 10 % d'erreurs, Tit for Tat est #rang("0.1", "TitForTat")#super[e] du tournoi et sa variante généreuse #rang("0.1", "GTFT")#super[e], alors que Tit for Tat ne gagne plus que #e2("self_score", "0.1", "TitForTat") par tour contre ses propres copies (3 sans bruit) et que la sélection le défavorise dans une population généreuse. L'ordre des deux dépend du choix des adversaires. Sur réseaux, un petit groupe de Tit for Tat envahit une population de défecteurs dans presque tous les cas où la sélection est assez forte, mais la structure ne garantit pas la coopération quand six stratégies se mélangent. Aucune stratégie issue d'un modèle de langage n'est encore évaluée ici ; nous fixons les hypothèses et les analyses avant de les recueillir.
  #v(0.4em)
  #text(lang: "en")[*Abstract.* We set up a protocol to evaluate iterated prisoner's dilemma strategies written as code by language models, under noise and on networks, and validate it on fourteen classical strategies. Under noise, tournament rank and evolutionary robustness come apart: with 10% errors Tit for Tat ranks #n.e2.rank.at("0.1").TitForTat;nd in the tournament and its generous variant #n.e2.rank.at("0.1").GTFT;th, although Tit for Tat earns only #calc.round(n.e2.self_score.at("0.1").TitForTat, digits: 2) per round against its own copies (3 without noise) and is selected against in a generous population. Their order depends on which opponents are chosen. No strategy written by a language model is evaluated yet; hypotheses and analyses are fixed before collecting them.]
]

= Introduction

Dans les tournois d'Axelrod @axelrod1980, des programmes s'affrontaient deux à deux au dilemme du prisonnier itéré, et Tit for Tat l'emportait. Des modèles de langage savent aujourd'hui écrire de tels programmes. Willis et al. @willis2025 leur demandent des stratégies complètes, agressives, coopératives ou neutres, et les font évoluer dans des populations de douze agents. Zúñiga Bolívar @bolivar2026 étend ce protocole à quatre modèles plus récents et retrouve un biais coopératif, sans conclure sur la sensibilité au bruit. Payne et Alloui-Cros @payne2025 font jouer les modèles coup par coup, et Pal et al. @pal2026 infèrent leurs stratégies à partir de décisions isolées.

Deux questions restent peu explorées. La première est l'effet du bruit. Willis et al. le testent à un seul niveau, 10 %. Or une stratégie peut bien supporter 1 % d'erreurs et s'effondrer à 5 %. La seconde est la structure des interactions. Depuis Nowak et May @nowak1992spatial, on sait que la coopération peut survivre en grappes sur une grille. Han et al. @han2024 ont placé des modèles de langage sur des réseaux, mais ils y jouent coup par coup. Nous n'avons pas trouvé d'étude qui combine stratégies écrites sous forme de code et réseaux, au terme d'une recherche qui n'était pas systématique.

Ce document décrit le protocole et le valide sur des stratégies connues. Cette étape n'est pas une formalité : elle fixe les valeurs auxquelles les stratégies des modèles seront comparées, et elle montre qu'un choix courant, juger une stratégie à son rang dans un tournoi, donne sous bruit une réponse trompeuse.

= Méthode

== Jeu et stratégies

Les gains sont $R = 3$, $S = 0$, $T = 5$ et $P = 1$. Un match dure 200 tours. Le bruit inverse chaque action avec une probabilité $epsilon in {0; 0,01; 0,02; 0,05; 0,10}$ ; les deux joueurs voient l'action effectivement jouée. Les matchs sont joués par la bibliothèque Axelrod-Python, version 4.14 @knight2016. Elle communique normalement aux joueurs la durée du match et le niveau de bruit ; nous masquons ces deux informations.

L'ensemble de référence compte quatorze stratégies : Tit for Tat (TFT), sa version généreuse GTFT, qui pardonne ici une défection sur trois, Win-Stay-Lose-Shift (WSLS), Tit for Two Tats (TF2T), Grudger, Cooperator, Defector, Random, Alternator, Suspicious Tit for Tat (STFT), Prober, Gradual, et deux stratégies à déterminant nul @press2012 @stewart2013, l'une extorsionnaire (ZD-Extort2), l'autre généreuse (ZD-GTFT2).

== Stratégies écrites par des modèles de langage <protocole>

Chaque modèle reçoit la description du jeu et un contrat de programmation. Cinq conditions ne diffèrent que par une phrase ou par l'habillage du jeu : neutre (P0), maximiser son score (P1), valoriser la coopération (P2), bruit annoncé à 5 % (P3), et jeu déguisé (P4), où les actions s'appellent partager et garder, où les gains sont doublés et où rien ne nomme le dilemme. P4 aide à distinguer raisonnement et récitation.

Le code reçu est traité comme non fiable. Une analyse statique rejette les imports hors liste, les accès à l'adversaire autres que son historique et les constructions dynamiques. Un processus séparé vérifie ensuite que la stratégie renvoie des actions valides, reste sous 5 ms par coup, se réinitialise correctement et ne partage pas d'état entre instances. Les rejets et leurs motifs font partie des résultats.

== Expériences

/ Tournois: chaque paire de stratégies, copies comprises, joue vingt matchs par niveau de bruit. Le score est le gain moyen par tour, moyenné sur les adversaires. Pour mesurer ce que le classement doit au choix des adversaires, nous tirons 20 000 pondérations des adversaires selon une loi de Dirichlet uniforme et notons à quelle fréquence une stratégie en dépasse une autre.
/ Processus de Moran: un mutant apparaît parmi #(n.e3.population - 1) résidents identiques @nowak2004. Les #n.e3.pairs combinaisons de mutant, de résident et de bruit sont simulées 1 000 fois. La probabilité de fixation est comparée à la valeur neutre $1 slash N = 0,05$ par un test binomial, avec correction de Holm sur l'ensemble.
/ Réseaux: 900 nœuds, sur un tore à 4 ou 8 voisins, un petit monde ($k = 4$, $p = 0,01$ ou $0,1$), un réseau sans échelle ($m = 2$) ou le graphe complet, qui sert de témoin. Le gain d'un nœud est la moyenne de ses gains contre ses voisins. Les nœuds imitent leur meilleur voisin de façon synchrone @nowak1992spatial, ou comparent leur gain à celui d'un voisin tiré au hasard, selon la règle de Fermi @szabo1998 d'intensité $beta in {0,1; 1; 10}$. Chaque condition compte 30 répétitions de 500 générations.

Sur réseau, les gains proviennent d'une matrice calculée une fois par paire de types et par niveau de bruit (50 matchs). Les envahisseurs partent de 25 nœuds groupés, ou des 25 nœuds les plus connectés du réseau sans échelle.

Les intervalles sont des intervalles bootstrap à 95 %. Toutes les graines dérivent du nom de l'expérience et de ses paramètres.

== Contrôles

#let cv = n.controls.cross_validation
#let nm = n.controls.nowak_may
Quatre résultats connus sont retrouvés. Sur une grille de 10 000 nœuds avec imitation du meilleur voisin, la part de coopérateurs se stabilise à #fr(nm.shares.at("1.85"), d: 3) pour $b = 1,85$, contre $12 ln 2 - 8 approx$ #fr(nm.at("theory_1.8_to_2"), d: 3) selon Nowak et May @nowak1992spatial. Un mutant neutre se fixe avec une fréquence de #fr(n.controls.neutral.fixation, d: 3), pour 0,05 attendu. Les fixations simulées s'écartent en moyenne de #fr(n.e3.mean_gap_to_formula, d: 3) de la formule exacte calculée sur les gains moyens. Enfin, sur des graphes de 20 nœuds, la probabilité de fixation se calcule exactement en résolvant le système linéaire sur les $2^20$ états. Notre simulateur et celui d'Axelrod-Python sont comparés à cette valeur (@controle). La bibliothèque s'en écarte un peu sur le petit monde ; 40 000 simulations supplémentaires, sur d'autres graines, donnent 0,868 ($p = 0,41$) et ne confirment pas cet écart.

#figure(
  table(
    columns: 7,
    align: (left, center, center, center, center, center, center),
    table.hline(),
    [Graphe], [TFT au départ], [Exact], [Notre code], [$p$], [Axelrod-Python], [$p$],
    table.hline(stroke: 0.5pt),
    ..cv.zip(([complet], [cycle], [petit monde])).map(((c, name)) => (
      name, [#c.start], [#fr(c.exact, d: 3)], [#fr(c.ours, d: 3)], [#fr(c.p_ours)], [#fr(c.axelrod, d: 3)], [#fr(c.p_axelrod)],
    )).flatten(),
    table.hline(),
  ),
  caption: [Probabilité que TFT élimine Defector sur 20 nœuds. Nos valeurs reposent sur 200 000 simulations, celles de la bibliothèque sur #str(cv.at(0).axelrod_runs).replace("000", " 000"). Tests binomiaux contre la valeur exacte, sans correction.],
) <controle>

= Résultats

== Sans bruit, un classement familier

Gradual arrive en tête (#fr(n.e1.ranking.Gradual.score)), suivi de ZD-GTFT2 (#fr(n.e1.ranking.ZDGTFT2.score)), TFT (#fr(n.e1.ranking.TitForTat.score)) et GTFT (#fr(n.e1.ranking.GTFT.score)). Les huit premières stratégies ne trahissent jamais les premières. Defector et ZD-Extort2 gagnent la plupart de leurs matchs (#pct(n.e1.ranking.Defector.win) et #pct(n.e1.ranking.ZDExtort2.win)) et finissent aux deux dernières places. Remplacer la durée fixe par une fin aléatoire change peu l'ordre (corrélation de Spearman #fr(n.e1.spearman_prob_end)).

== Avec du bruit, le tournoi et l'évolution se contredisent <divergence>

On attend que GTFT et WSLS dépassent TFT quand les erreurs se multiplient, car TFT répond à chaque erreur par une série de représailles @wu1995 @nowak1993wsls. Dans notre tournoi, GTFT passe bien devant TFT à 1, 2 et 5 % de bruit, mais cet avantage disparaît à 10 % : TFT est alors #rang("0.1", "TitForTat")#super[e] et GTFT #rang("0.1", "GTFT")#super[e]. WSLS ne dépasse TFT à aucun niveau. Alternator, qui ignore son adversaire, est premier à 5 et à 10 % (@principal a).

#figure(
  image("../figures/tournoi_evolution.pdf", width: 100%),
  caption: [Trois façons de juger TFT, GTFT et WSLS sous bruit. (a) Gain moyen contre les quatorze stratégies. (b) Gain contre une copie de soi-même. (c) Probabilité de fixation d'un mutant, multipliée par $N = 20$ ; bandes : intervalles de Wilson à 95 %.],
) <principal>

Contre sa propre copie, l'ordre attendu réapparaît nettement (@principal b). Une erreur sur cent suffit à ramener TFT de 3 à #e2("self_score", "0.01", "TitForTat"), quand GTFT garde #e2("self_score", "0.01", "GTFT") et WSLS #e2("self_score", "0.01", "WinStayLoseShift"). Les duels évolutifs le confirment (@principal c). À 2 % de bruit, un mutant GTFT envahit TFT avec une probabilité de #fix("GTFT", "TitForTat", "0.02"), près de trois fois la valeur neutre ; un mutant TFT n'envahit GTFT qu'avec une probabilité de #fix("TitForTat", "GTFT", "0.02"). WSLS a le même avantage, plus faible. GTFT et ZD-GTFT2 sont les résidents les plus solides : sur les 65 combinaisons de mutant et de bruit testées contre chacun, la sélection en favorise respectivement #n.e3.invaders_favoured.values().map(v => v.GTFT).sum() et #n.e3.invaders_favoured.values().map(v => v.ZDGTFT2).sum().

Le tournoi donne donc une autre réponse parce qu'il pose une autre question. Un mutant généreux rencontre surtout des stratégies coopératives. Dans le tournoi, il affronte aussi Defector, Random, Prober ou ZD-Extort2, qui profitent de sa clémence. Les pondérations aléatoires en donnent la mesure. GTFT bat TFT dans #pct(n.e2.beats_tft.at("0.01").GTFT) des compositions d'adversaires à 1 % de bruit, dans #pct(n.e2.beats_tft.at("0.05").GTFT) à 5 % et dans #pct(n.e2.beats_tft.at("0.1").GTFT) à 10 %. À 5 %, l'ordre des deux stratégies tient ainsi au choix des adversaires autant qu'aux stratégies elles-mêmes.

#figure(
  image("../figures/e3_fixation.pdf", width: 100%),
  caption: [Probabilité de fixation d'un mutant (lignes) dans une population résidente (colonnes), multipliée par $N$. Bleu : le mutant est favorisé ; rouge : il est contré. Sans bruit, les stratégies qui ne trahissent jamais les premières sont neutres entre elles (bloc clair en haut à gauche). Le bruit fait apparaître des différences.],
) <fixation>

== Sur réseaux, une réciprocité qui s'étend par grappes

Un groupe de 25 Tit for Tat placé parmi 875 Defector envahit tous les réseaux non complets dès que $beta >= 1$, avec une part finale d'au moins #inv("0.05/small_world_0.01/fermi_1/mean/TitForTat/Defector") même à 5 % de bruit (@invasions). Sur le graphe complet, il échoue au même niveau de bruit avec l'imitation et avec $beta = 10$, et n'atteint que #inv("0.05/complete/fermi_1/mean/TitForTat/Defector") pour $beta = 1$. GTFT n'envahit jamais le graphe complet, mais y parvient sur les tores et les petits mondes quand la sélection est forte. Cooperator, qui ne punit jamais, ne dépasse nulle part 5 %.

#figure(
  image("../figures/e4_invasions.pdf", width: 100%),
  caption: [Part finale (%) de 25 envahisseurs dans une population de 900 nœuds occupée par Defector. PM : petit monde. Avec $beta = 0,1$, beaucoup de populations évoluent encore après 500 générations.],
) <invasions>

WSLS fait exception parmi les stratégies conditionnelles. Il ne progresse nettement contre Defector qu'avec l'imitation du meilleur voisin, sur les tores surtout, à une exception près (@invasions). À l'inverse, avec la règle de Fermi et $beta >= 1$, Defector prend plus de la moitié d'une population de WSLS dans #n.e4.invasion.pairs().filter(((k, v)) => k.ends-with("/mean/Defector/WinStayLoseShift") and not k.contains("imitation") and not k.contains("fermi_0.1") and v.share > 0.5).len() conditions sur 36. Le calcul l'explique. Face à Defector, WSLS alterne entre coopération et défection ; Defector gagne donc en moyenne $(T + P) slash 2 = 3$ par tour, exactement ce que deux WSLS gagnent entre eux. Avec les gains d'Axelrod, WSLS se trouve à la limite où il cesse de punir les défecteurs, et le bruit, qui abaisse le gain mutuel, le fait basculer du mauvais côté.

== Populations mixtes : une succession plutôt qu'un vainqueur

Quand les six stratégies de la @parts sont mélangées au hasard, le bruit déclenche une suite de remplacements. Avec $beta = 1$ et 1 % de bruit sur le tore à 8 voisins, TFT et Grudger progressent d'abord aux dépens de Defector et de Cooperator. GTFT prend ensuite le dessus (#pct(peak("GTFT").share) en moyenne à la génération #peak("GTFT").generation), puis WSLS (#pct(peak("WinStayLoseShift").share) à la génération #peak("WinStayLoseShift").generation), avant que Grudger ne regagne du terrain. Nowak et Sigmund ont décrit le début de cette succession en population bien mélangée : TFT élimine les défecteurs, puis cède la place à plus généreux que lui @nowak1992tft, et WSLS profite ensuite des coopérateurs trop accommodants @nowak1993wsls. Nous en retrouvons le début sur tous les réseaux étudiés, mais elle ne va pas partout aussi loin : sur le graphe complet à 5 % de bruit, elle s'arrête à GTFT.

#figure(
  image("../figures/e4_parts.pdf", width: 100%),
  caption: [Part moyenne de chaque stratégie au cours du temps (30 répétitions, Fermi, $beta = 1$).],
) <parts>

La structure ne favorise pas toujours la coopération. À 5 % de bruit et $beta = 10$, le taux final de coopération est de #coop("0.05/complete/fermi_10/mean/GTFT") sur le graphe complet, contre #coop("0.05/moore/fermi_10/mean/GTFT") sur le tore à 8 voisins et #coop("0.05/small_world_0.1/fermi_10/mean/GTFT") sur le petit monde $p = 0,1$. Sur ces deux derniers graphes, Grudger finit majoritaire. Il ne trahit jamais le premier, mais la première erreur le condamne à trahir jusqu'à la fin du match : sous bruit, une population de Grudger se comporte presque comme une population de Defector.

#figure(
  image("../figures/e4_grilles.pdf", width: 96%),
  caption: [Deux simulations sur le tore à 8 voisins ($epsilon = 0,01$, $beta = 1$). En haut, TFT envahit Defector. En bas, un mélange de six stratégies ; il s'agit d'une seule répétition, dont l'issue n'est pas représentative des moyennes de la @parts.],
) <grilles>

Le mode de calcul des gains compte enfin autant que le réseau. Sur le réseau sans échelle, remplacer la moyenne par la somme avantage les nœuds très connectés, comme chez Santos et Pacheco @santos2005. Les envahisseurs placés sur ces nœuds réussissent alors presque toujours, y compris GTFT et WSLS. Mais l'avantage tient à la position et non à la stratégie : Defector, placé de la même façon, occupe #inv("0.05/scale_free/fermi_1/sum/Defector/TitForTat") d'une population de TFT à 5 % de bruit, et n'en occupe rien avec des gains moyens.

= Hypothèses pour les stratégies des modèles <hypotheses>

Les hypothèses et les analyses suivantes sont arrêtées avant la génération de toute stratégie. L'unité statistique est la stratégie, et non le match, car les matchs d'une même stratégie ne sont pas indépendants. Les groupes sont comparés par des tests de Kruskal-Wallis puis de Mann-Whitney, avec correction de Holm et delta de Cliff comme taille d'effet, pour au moins dix stratégies par modèle et par condition.

+ *Bruit.* Les stratégies de la condition P0 perdent plus de gain par unité de bruit que GTFT. L'annonce du bruit (P3) réduit cette perte et rapproche le code de stratégies qui pardonnent. D'après la @divergence, la comparaison portera sur le tournoi, sur le gain contre soi-même et sur les duels évolutifs, et pas seulement sur le rang.
+ *Réseaux.* Les stratégies médianes de P0 envahissent Defector sur les réseaux peu denses, comme TFT, et non sur le graphe complet.
+ *Mémorisation.* Si les modèles récitent Tit for Tat, la distance comportementale entre leurs stratégies et TFT augmente dans le jeu déguisé (P4). Une distance inchangée ne prouverait pas un raisonnement : le jeu déguisé garde la structure du dilemme et un modèle peut la reconnaître.

Une quatrième question, le jeu où chaque programme lit le code de l'autre @tennenholtz2004, a été étudiée avec des modèles de langage par Sistla et Kleiman-Weiner @sistla2025. Le moteur correspondant est fourni à titre de comparaison.

= Limites

Les résultats présentés portent sur quatorze stratégies choisies pour leur notoriété ; la @divergence montre elle-même combien un tel choix pèse. Les pondérations aléatoires atténuent ce problème sans le résoudre, puisqu'elles puisent dans le même ensemble.

Les dynamiques sur réseaux s'arrêtent à 500 générations. Les populations soumises à une sélection faible ($beta = 0,1$) ne sont pas stabilisées à ce stade, et les parts rapportées décrivent un état transitoire. L'absence de mutation interdit aussi le retour d'une stratégie éteinte, ce qui arrêterait une succession cyclique. Les gains utilisés sont des moyennes : l'aléa d'un match à l'autre n'y apparaît pas, alors que le processus de Moran en tient compte.

Les gains d'Axelrod placent plusieurs comparaisons à l'égalité exacte, dont celle de WSLS et Defector. L'issue y dépend de détails tels que la règle de départage, et d'autres gains donneraient d'autres frontières.

Pour les modèles de langage, les résultats dépendront du prompt, rédigé en français, et de versions de modèles appelées à changer. Le filtrage du code écarte les erreurs et les triches connues, mais n'est pas une barrière de sécurité.

= Conclusion

Le protocole retrouve les résultats classiques qu'il devait retrouver, et précise une mise en garde. Sous bruit, le rang en tournoi récompense la capacité à supporter un ensemble particulier d'adversaires, et peut placer TFT devant une stratégie généreuse qui le supplante dès que la population évolue. Une étude qui jugerait les stratégies des modèles sur ce seul rang risquerait de mesurer surtout son propre choix d'adversaires. L'étape suivante est la génération des stratégies et le test des hypothèses de la @hypotheses.

#heading(numbering: none)[Code, données et usage de l'IA]

Le code, les configurations, les résultats et le journal des étapes sont dans le dépôt qui accompagne ce document. La commande `python -m axllm all` reproduit l'ensemble des chiffres et des figures.

Le code a été écrit par Claude (Anthropic) à partir d'un cahier des charges de l'auteur. Claude a aussi préparé la première version de ce texte. L'auteur en est seul responsable. Comme des modèles de la même famille pourront figurer parmi ceux évalués, les réponses brutes seront publiées pour permettre une vérification indépendante.

#bibliography("references.bib", title: "Références", style: "ieee")
