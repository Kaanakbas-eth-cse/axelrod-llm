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

### 4. J3 : tournois avec et sans bruit

Sans bruit, Gradual est premier et TFT troisième. Avec du bruit, le critère prévu (GTFT et
WSLS devant TFT) n'est rempli qu'en partie : GTFT repasse derrière TFT à 10 %, WSLS ne passe
jamais devant.

Avant de conclure, trois vérifications : le gain de chaque stratégie contre sa propre copie,
20 000 pondérations aléatoires des adversaires, et les duels évolutifs. Les trois montrent
que le classement dépend de la composition du tournoi, alors que l'avantage de GTFT sur TFT
est net quand la population évolue. Aucun paramètre n'a été modifié pour retrouver l'ordre
attendu. Ce désaccord est devenu le résultat principal de l'article.

### 5. J4 : processus de Moran

910 combinaisons de mutant, de résident et de bruit, 1 000 répétitions chacune. Deux
contrôles : un mutant neutre se fixe dans 5,1 % des cas (5 % attendus, p = 0,58), et les
simulations s'écartent en moyenne de 0,006 de la formule exacte.

### 6. J5 : réseaux

Contrôle sur le jeu spatial de Nowak et May : 0,315 de coopérateurs pour b = 1,85, contre
0,318 en théorie.

Comparaison avec le processus de Moran d'axelrod. Une simulation de la bibliothèque prenait
de 60 à 130 s ; avec des scores de matchs fournis d'avance, elle en prend 0,12. Sur 1 000
simulations, le graphe petit monde donnait 0,890 pour la bibliothèque contre 0,866 pour
notre code (p = 0,023). Refait sur 5 000 nouvelles graines : 0,871, p = 0,25. J'en ai conclu
trop vite au hasard ; la suite est en section 9.

Le comportement de WSLS paraissait suspect, car Defector l'envahit souvent. Le calcul à la
main l'explique : Defector gagne (5 + 1) / 2 = 3 par tour contre WSLS, autant que deux WSLS
entre eux.

### 7. J7 et J8 : analyse, figures, jeu à code ouvert

Le test de bout en bout, avec des stratégies simulées, a révélé une erreur : la figure des
grilles supposait que les six stratégies de base étaient toujours présentes. Corrigé. Les
tests du moteur à code ouvert ont d'abord échoué deux fois, à cause du programme de test
lui-même.

Trois étapes ont semblé bloquées pendant de longues minutes. Le journal de Windows montre
que l'ordinateur était en veille ; le code n'était pas en cause.

### 8. Exécution complète depuis un commit propre

Tout a été relancé depuis le commit `89d096d`. Les fichiers des expériences E1 à E4 sont
identiques à ceux de la première exécution, ligne à ligne.

La rédaction de l'article a obligé à relire chaque affirmation face aux tableaux. Plusieurs
phrases étaient trop générales, par exemple « WSLS n'envahit jamais Defector avec la règle de
Fermi », alors qu'un cas atteint 38 %. Elles ont été corrigées.

### 9. Retour sur la comparaison avec axelrod

Le contrôle porté à 5 000 simulations a donné 0,876, encore écarté (p = 0,024). L'explication
par le hasard ne suffisait plus. Deux pistes ont été suivies :

1. Une différence de règle. La bibliothèque autorise un individu à se remplacer lui-même, ce
   qui compte quand les degrés varient. Notre code le fait déjà : piste écartée.
2. Le calcul exact. Avec 20 nœuds, la chaîne a 2^20 états et le système se résout. Résultat :
   0,8662. Notre simulateur donne 0,8655 ± 0,0008, il est donc correct.

Restait à savoir si la bibliothèque s'écartait de cette valeur. Test fixé d'avance : 40 000
graines jamais utilisées. Résultat : 0,8676, p = 0,41. Les deux codes sont d'accord. Les
graines 0 à 999 donnent une valeur haute, et le contrôle à 5 000 les contenait : ce n'était
pas une répétition indépendante. Le calcul exact fait maintenant partie des contrôles ; le
script et sa sortie sont dans `scripts/` et `results/checks/`.

### 10. État final de cette étape

94 tests réussis. Les contrôles ont été relancés avec le calcul exact ; les chiffres de E1 à
E4 n'ont pas changé. L'article, les tableaux et les figures sont produits à partir des
fichiers de résultats.

Reste J6, la génération des stratégies par de vrais modèles. Elle attend le choix des
modèles et l'accord de l'auteur sur le coût.
