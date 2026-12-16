# Journal des étapes

Ce document retrace le travail dans l'ordre où il a été fait, erreurs comprises. Le code a
été écrit par Claude (Anthropic) à partir du cahier des charges de l'auteur.

## 16 décembre 2026

### 1. Lecture et vérification des sources

Les articles cités par le cahier des charges ont été relus à la source (arXiv). Trois
corrections au positionnement de départ :

- Willis et al. (2501.16173) testent déjà le bruit, mais à un seul niveau (10 %), dans des
  populations de 12 agents. L'apport possible est donc la *grille* de niveaux, pas le bruit.
- Le jeu à code ouvert (Q4) a été étudié par Sistla et Kleiman-Weiner (2512.00371). Il ne
  peut plus être présenté comme une nouveauté.
- Han et al. (2411.10294) placent des LLM sur des réseaux, mais ils jouent coup par coup.
  Aucun travail trouvé ne combine stratégies écrites sous forme de code et réseaux. La
  recherche a été rapide et ne vaut pas une revue systématique.

### 2. J0 : squelette

Python 3.11.9, axelrod 4.14.0, versions épinglées. Deux comportements de la bibliothèque ont
orienté la conception :

- son cache de matchs compare les joueurs par nom et attributs : deux stratégies générées
  portant le même nom de classe pourraient partager leurs résultats. Chaque stratégie reçoit
  un nom unique et le cache partagé n'est pas utilisé ;
- elle communique aux joueurs la durée du match et le niveau de bruit. Le prompt dit que la
  durée est inconnue, donc ces deux valeurs sont masquées.

### 3. J1 et J2 : génération, filtrage, validation

Pipeline complet avec six réponses écrites à la main, dont deux défectueuses, toutes deux
rejetées pour le bon motif.

Problème rencontré : l'import d'axelrod prend une trentaine de secondes, car la bibliothèque
analyse le source de ses 240 stratégies. La première version lançait un processus par
candidat et comptait ce temps dans le délai de 60 s, d'où un faux « timeout » dans les
tests (1 échec sur 65, suite en 11 minutes). Un processus persistant règle les deux points :
le chronomètre part quand il est prêt. Suite de tests : 66 réussites en 75 s.
