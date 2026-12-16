# Notes : écarts et limites

## Écarts au cahier des charges

| Prévu | Fait | Raison |
|---|---|---|
| Température identique pour tous les modèles | Température facultative, modèle par modèle | Les modèles Claude récents refusent ce paramètre. Les modèles ne seront donc pas tous échantillonnés de la même façon. |
| Rejouer les matchs à chaque étape de Moran | Tirage parmi 50 matchs enregistrés par paire | Même loi à l'échantillonnage près, coût très inférieur ; 1 000 répétitions au lieu des 500 demandées. |
| Comparer aux graphes de la bibliothèque | Comparaison limitée à des stratégies déterministes sans bruit | Une simulation de la bibliothèque prend environ une minute ; on lui fournit les scores des matchs. La sélection et le remplacement restent les siens. |
| Dynamique vectorisée | Boucles compilées avec numba | Plus lisible, et un seul code pour tous les graphes. |
| Gains sommés ou moyennés | Moyenne partout, somme en plus sur le réseau sans échelle | Les degrés diffèrent peu ailleurs. |
| GTFT et WSLS dépassent TFT sous bruit (critère de J3) | Critère rempli en partie | Voir ci-dessous. |

### Critère de J3

Dans le tournoi, GTFT dépasse TFT à 1, 2 et 5 % de bruit, mais pas à 10 %. WSLS ne le
dépasse jamais. L'effet attendu existe bien : il apparaît face à une copie de soi-même et
dans les duels évolutifs. Le tournoi mesure autre chose, à savoir le rendement face à
quatorze adversaires dont plusieurs exploitent la clémence. Les paramètres n'ont pas été
ajustés pour obtenir l'ordre attendu ; l'écart est devenu un résultat de l'article.

## Positionnement

- Le bruit a déjà été testé par Willis et al. (arXiv 2501.16173), à 10 % seulement.
- Le jeu à code ouvert (Q4) a été étudié par Sistla et Kleiman-Weiner (arXiv 2512.00371).
  Le moteur est fourni, sans prétention de nouveauté.
- Des LLM ont été placés sur des réseaux par Han et al. (arXiv 2411.10294), coup par coup.
- La recherche bibliographique a été rapide. Elle est à refaire avant toute soumission.

## Limites

**Données**
- Aucune stratégie de LLM n'a encore été générée.
- Dix stratégies par modèle et par condition ne révéleront que des effets marqués.
- L'ensemble de référence est un choix, et les rangs en dépendent fortement.

**Modèles**
- Les résultats dépendront du prompt, écrit en français.
- Les versions de modèles changent. Les réponses brutes et la date sont conservées.
- L'API d'Anthropic n'a pas de graine : la génération ne peut pas être rejouée à
  l'identique, seule l'analyse des réponses enregistrées peut l'être.
- Mémorisation : le jeu déguisé garde la structure du dilemme. S'il ne change rien, on ne
  peut pas conclure que le modèle raisonne.
- Claude a écrit le code d'évaluation et peut figurer parmi les modèles évalués.

**Simulations**
- Sans mutation, une stratégie éteinte ne revient pas.
- Avec β = 0,1, beaucoup de populations évoluent encore après 500 générations.
- Sur réseau, les gains sont des moyennes : l'aléa d'un match à l'autre est perdu.
- Avec T = 5, R = 3 et P = 1, (T + P) / 2 = R. WSLS contre Defector se joue donc à égalité
  exacte, et certaines issues sans bruit dépendent de la règle de départage.
- L'imitation du meilleur voisin entre Cooperator et Defector présente le même défaut.

**Code**
- Le filtrage n'est pas une barrière de sécurité. Une fois validée, une stratégie s'exécute
  dans le processus des expériences.
- Le seuil de 5 ms par coup dépend de la machine.
- Les propriétés « provocable » et « clément » n'ont pas de sens net pour une stratégie
  stochastique. WSLS est classé non clément parce qu'il exploite Cooperator.
- Dans la variante à fin aléatoire, chaque match compte autant, quelle que soit sa durée.
