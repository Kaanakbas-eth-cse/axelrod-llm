# Résultats

Fichier produit par `python -m axllm figures`. Ne pas modifier à la main. Les intervalles sont des intervalles bootstrap à 95 %, sauf mention contraire.

## Stratégies générées

**Aucune stratégie n'a encore été générée par un LLM.** Le jalon J6 attend l'accord de l'auteur sur les modèles et le budget. Tous les résultats ci-dessous portent sur les stratégies classiques de référence ; ils ne disent rien des LLM.

## Contrôles

Source : `results/controls/20261216-181611`

Nowak et May, part finale de coopérateurs selon b : 1,3 : 0,854 ; 1,55 : 0,804 ; 1,75 : 0,756 ; 1,85 : 0,315 ; 1,95 : 0,315 ; 2,1 : 0,036. Valeur attendue entre 1,8 et 2 : 0,318.

Mutant neutre : fixation 0,0508, attendu 0,05 (p = 0,58).

Defector dans Cooperator : 0,438 simulé, 0,442 exact.

| Graphe | Envahisseurs | exact | axllm | p_ours | axelrod | Exécutions | p_axelrod |
|---|---|---|---|---|---|---|---|
| complete | 2 | 0,376 | 0,378 | 0,199 | 0,368 | 5000 | 0,215 |
| cycle | 4 | 0,913 | 0,913 | 0,584 | 0,916 | 5000 | 0,451 |
| small_world_0.1 | 4 | 0,866 | 0,866 | 0,406 | 0,876 | 5000 | 0,034 |

## E1 : tournoi sans bruit

Source : `results/e1/20261216-173740`

| Rang | Stratégie | Gain [IC 95 %] | Coopération | Victoires | Rang, fin aléatoire |
|---|---|---|---|---|---|
| 1 | Gradual | 2,702 [2,696 ; 2,709] | 0,748 | 0,146 | 1 |
| 2 | ZDGTFT2 | 2,623 [2,598 ; 2,643] | 0,843 | 0,000 | 3 |
| 3 | TitForTat | 2,596 [2,593 ; 2,599] | 0,755 | 0,000 | 2 |
| 4 | GTFT | 2,584 [2,553 ; 2,611] | 0,871 | 0,000 | 4 |
| 5 | WinStayLoseShift | 2,477 [2,471 ; 2,482] | 0,756 | 0,025 | 5 |
| 6 | Grudger | 2,434 [2,429 ; 2,440] | 0,576 | 0,221 | 6 |
| 7 | TitFor2Tats | 2,396 [2,392 ; 2,402] | 0,779 | 0,000 | 7 |
| 8 | Cooperator | 2,311 [2,304 ; 2,318] | 1,000 | 0,000 | 8 |
| 9 | Prober | 2,280 [2,261 ; 2,298] | 0,420 | 0,239 | 9 |
| 10 | Alternator | 2,248 [2,242 ; 2,255] | 0,500 | 0,461 | 11 |
| 11 | SuspiciousTitForTat | 2,239 [2,236 ; 2,242] | 0,556 | 0,461 | 10 |
| 12 | Random | 2,082 [2,053 ; 2,110] | 0,500 | 0,459 | 12 |
| 13 | Defector | 1,905 [1,899 ; 1,912] | 0,000 | 0,857 | 13 |
| 14 | ZDExtort2 | 1,776 [1,767 ; 1,785] | 0,222 | 0,738 | 14 |

Corrélation de Spearman entre les deux classements : 0,991.

Comportement mesuré :

| Stratégie | Plus proche | Distance | Distance à TFT | Gentille | Rancunière | Indulgente | Envieuse |
|---|---|---|---|---|---|---|---|
| TitForTat | SuspiciousTitForTat | 0,076 | 0,000 | oui | oui | oui | 0,000 |
| GTFT | ZDGTFT2 | 0,067 | 0,282 | oui | oui | oui | 0,000 |
| WinStayLoseShift | Grudger | 0,353 | 0,354 | oui | oui | non | 0,071 |
| TitFor2Tats | TitForTat | 0,181 | 0,181 | oui | non | oui | 0,000 |
| Grudger | Gradual | 0,066 | 0,295 | oui | oui | non | 0,214 |
| Cooperator | TitFor2Tats | 0,232 | 0,414 | oui | non | oui | 0,000 |
| Defector | Grudger | 0,291 | 0,586 | non | non | non | 0,857 |
| Random | Defector | 0,493 | 0,515 | non | oui | oui | 0,357 |
| Alternator | WinStayLoseShift | 0,430 | 0,551 | non | oui | oui | 0,500 |
| SuspiciousTitForTat | TitForTat | 0,076 | 0,076 | non | oui | oui | 0,429 |
| Prober | TitForTat | 0,223 | 0,223 | non | oui | non | 0,286 |
| Gradual | Grudger | 0,066 | 0,286 | oui | oui | oui | 0,214 |
| ZDExtort2 | Defector | 0,349 | 0,444 | non | oui | oui | 0,714 |
| ZDGTFT2 | GTFT | 0,067 | 0,248 | oui | oui | oui | 0,000 |

## E2 : effet du bruit

Source : `results/e2/20261216-173742`

Rang selon le bruit, et pente du gain en fonction de ε :

| Stratégie | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 | Pente [IC 95 %] |
|---|---|---|---|---|---|---|
| Gradual | 1 | 1 | 2 | 8 | 5 | -4,62 [-4,85 ; -4,38] |
| ZDGTFT2 | 2 | 2 | 1 | 2 | 6 | -3,78 [-4,09 ; -3,48] |
| TitForTat | 3 | 4 | 4 | 4 | 2 | -2,88 [-3,07 ; -2,68] |
| GTFT | 4 | 3 | 3 | 3 | 10 | -3,63 [-3,96 ; -3,32] |
| WinStayLoseShift | 5 | 5 | 7 | 6 | 9 | -2,62 [-2,85 ; -2,39] |
| Grudger | 6 | 12 | 11 | 11 | 4 | -0,97 [-1,28 ; -0,69] |
| TitFor2Tats | 7 | 6 | 8 | 7 | 12 | -2,16 [-2,39 ; -1,93] |
| Cooperator | 8 | 10 | 12 | 14 | 14 | -2,87 [-3,19 ; -2,52] |
| Prober | 9 | 9 | 9 | 10 | 8 | -0,56 [-0,92 ; -0,20] |
| Alternator | 10 | 7 | 5 | 1 | 1 | -0,07 [-0,23 ; 0,10] |
| SuspiciousTitForTat | 11 | 8 | 6 | 5 | 3 | -0,53 [-0,69 ; -0,37] |
| Random | 12 | 11 | 10 | 9 | 11 | 0,47 [0,24 ; 0,71] |
| Defector | 13 | 13 | 13 | 12 | 7 | 2,65 [2,53 ; 2,75] |
| ZDExtort2 | 14 | 14 | 14 | 13 | 13 | 2,87 [2,57 ; 3,14] |

Gain contre sa propre copie :

| Stratégie | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 |
|---|---|---|---|---|---|
| Alternator | 2,000 | 2,227 | 2,231 | 2,235 | 2,250 |
| Cooperator | 3,000 | 2,989 | 2,983 | 2,945 | 2,893 |
| Defector | 1,000 | 1,026 | 1,054 | 1,136 | 1,283 |
| GTFT | 3,000 | 2,964 | 2,946 | 2,859 | 2,755 |
| Gradual | 3,000 | 2,289 | 2,155 | 1,598 | 1,607 |
| Grudger | 3,000 | 1,486 | 1,254 | 1,222 | 1,356 |
| Prober | 1,020 | 1,051 | 1,074 | 1,184 | 1,348 |
| Random | 2,244 | 2,272 | 2,252 | 2,265 | 2,248 |
| SuspiciousTitForTat | 1,000 | 2,009 | 2,000 | 2,250 | 2,267 |
| TitFor2Tats | 3,000 | 2,990 | 2,975 | 2,947 | 2,882 |
| TitForTat | 3,000 | 2,389 | 2,343 | 2,264 | 2,305 |
| WinStayLoseShift | 3,000 | 2,952 | 2,895 | 2,762 | 2,582 |
| ZDExtort2 | 1,085 | 1,203 | 1,353 | 1,591 | 1,857 |
| ZDGTFT2 | 3,000 | 2,931 | 2,896 | 2,778 | 2,618 |

Part des compositions d'adversaires tirées au hasard où la stratégie bat TFT :

| Stratégie | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 |
|---|---|---|---|---|---|
| Alternator | 0,075 | 0,351 | 0,431 | 0,626 | 0,716 |
| Cooperator | 0,085 | 0,156 | 0,069 | 0,081 | 0,012 |
| Defector | 0,022 | 0,069 | 0,096 | 0,210 | 0,405 |
| GTFT | 0,310 | 0,821 | 0,696 | 0,514 | 0,089 |
| Gradual | 1,000 | 0,963 | 0,845 | 0,255 | 0,372 |
| Grudger | 0,180 | 0,085 | 0,126 | 0,207 | 0,418 |
| Prober | 0,094 | 0,180 | 0,198 | 0,212 | 0,325 |
| Random | 0,013 | 0,073 | 0,091 | 0,176 | 0,151 |
| SuspiciousTitForTat | 0,000 | 0,000 | 0,073 | 0,183 | 0,248 |
| TitFor2Tats | 0,044 | 0,332 | 0,291 | 0,324 | 0,145 |
| TitForTat | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| WinStayLoseShift | 0,059 | 0,426 | 0,277 | 0,322 | 0,213 |
| ZDExtort2 | 0,000 | 0,001 | 0,002 | 0,014 | 0,051 |
| ZDGTFT2 | 0,520 | 0,945 | 0,938 | 0,747 | 0,154 |

Part des compositions où elle est première :

| Stratégie | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 |
|---|---|---|---|---|---|
| Alternator | 0,017 | 0,063 | 0,123 | 0,371 | 0,491 |
| Cooperator | 0,009 | 0,003 | 0,004 | 0,008 | 0,000 |
| Defector | 0,003 | 0,006 | 0,008 | 0,092 | 0,129 |
| GTFT | 0,000 | 0,164 | 0,032 | 0,061 | 0,000 |
| Gradual | 0,843 | 0,594 | 0,282 | 0,072 | 0,022 |
| Grudger | 0,014 | 0,000 | 0,006 | 0,006 | 0,159 |
| Prober | 0,041 | 0,057 | 0,076 | 0,038 | 0,031 |
| Random | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| SuspiciousTitForTat | 0,000 | 0,000 | 0,000 | 0,001 | 0,008 |
| TitFor2Tats | 0,000 | 0,035 | 0,061 | 0,115 | 0,054 |
| TitForTat | 0,000 | 0,004 | 0,006 | 0,073 | 0,103 |
| WinStayLoseShift | 0,000 | 0,003 | 0,005 | 0,017 | 0,001 |
| ZDExtort2 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| ZDGTFT2 | 0,073 | 0,070 | 0,396 | 0,145 | 0,002 |

## E3 : processus de Moran

Source : `results/e3/20261216-173746`

910 couples mutant-résident. Écart absolu moyen à la formule calculée sur les gains moyens : 0,0060 (maximum 0,053).

Nombre de mutants favorisés (fixation supérieure à 1/N, p < 0,05 après Holm) contre chaque résident :

| Résident | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 |
|---|---|---|---|---|---|
| Alternator | 7 | 6 | 4 | 4 | 4 |
| Cooperator | 4 | 6 | 7 | 7 | 8 |
| Defector | 4 | 5 | 4 | 3 | 0 |
| GTFT | 0 | 0 | 0 | 0 | 1 |
| Gradual | 0 | 6 | 6 | 6 | 3 |
| Grudger | 0 | 3 | 3 | 3 | 1 |
| Prober | 10 | 11 | 12 | 12 | 12 |
| Random | 5 | 4 | 4 | 3 | 3 |
| SuspiciousTitForTat | 11 | 9 | 5 | 5 | 5 |
| TitFor2Tats | 2 | 3 | 2 | 3 | 3 |
| TitForTat | 0 | 4 | 5 | 4 | 4 |
| WinStayLoseShift | 1 | 2 | 2 | 2 | 3 |
| ZDExtort2 | 10 | 11 | 10 | 7 | 1 |
| ZDGTFT2 | 0 | 0 | 0 | 0 | 0 |

Fixation d'un mutant dans une population de Defector (valeur neutre 0,05) :

| Mutant | ε = 0,00 | ε = 0,01 | ε = 0,02 | ε = 0,05 | ε = 0,10 |
|---|---|---|---|---|---|
| Alternator | 0,000 | 0,000 | 0,000 | 0,000 | 0,001 |
| Cooperator | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| GTFT | 0,016 | 0,006 | 0,008 | 0,012 | 0,007 |
| Gradual | 0,152 | 0,095 | 0,099 | 0,055 | 0,040 |
| Grudger | 0,187 | 0,111 | 0,064 | 0,077 | 0,058 |
| Prober | 0,051 | 0,034 | 0,027 | 0,018 | 0,009 |
| Random | 0,000 | 0,000 | 0,000 | 0,001 | 0,001 |
| SuspiciousTitForTat | 0,052 | 0,138 | 0,130 | 0,115 | 0,067 |
| TitFor2Tats | 0,169 | 0,161 | 0,146 | 0,112 | 0,062 |
| TitForTat | 0,165 | 0,167 | 0,138 | 0,120 | 0,065 |
| WinStayLoseShift | 0,000 | 0,000 | 0,003 | 0,000 | 0,002 |
| ZDExtort2 | 0,043 | 0,049 | 0,057 | 0,054 | 0,030 |
| ZDGTFT2 | 0,058 | 0,054 | 0,049 | 0,034 | 0,023 |

## E4 : réseaux

Source : `results/e4/20261216-173819`

Coopération finale dans les populations mixtes, selon ε :

| Graphe | Gain | Règle | ε = 0,00 | ε = 0,01 | ε = 0,05 |
|---|---|---|---|---|---|
| Graphe complet | moyen | Fermi, β = 0,1 | 1,000 | 0,767 | 0,520 |
| Graphe complet | moyen | Fermi, β = 1 | 1,000 | 0,852 | 0,841 |
| Graphe complet | moyen | Fermi, β = 10 | 1,000 | 0,733 | 0,880 |
| Graphe complet | moyen | Imitation | 1,000 | 0,971 | 0,049 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,997 | 0,749 | 0,523 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 1,000 | 0,738 | 0,698 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 1,000 | 0,278 | 0,339 |
| Tore, 8 voisins | moyen | Imitation | 1,000 | 0,941 | 0,849 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,933 | 0,686 | 0,612 |
| Sans échelle | moyen | Fermi, β = 1 | 1,000 | 0,921 | 0,660 |
| Sans échelle | moyen | Fermi, β = 10 | 1,000 | 0,349 | 0,121 |
| Sans échelle | moyen | Imitation | 1,000 | 0,887 | 0,795 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,990 | 0,834 | 0,727 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,959 | 0,831 | 0,670 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,992 | 0,844 | 0,674 |
| Sans échelle | cumulé | Imitation | 0,967 | 0,732 | 0,614 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,907 | 0,585 | 0,441 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 1,000 | 0,887 | 0,768 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 1,000 | 0,701 | 0,318 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,998 | 0,925 | 0,826 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,989 | 0,731 | 0,522 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 1,000 | 0,689 | 0,480 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 1,000 | 0,307 | 0,180 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,998 | 0,895 | 0,760 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 1,000 | 0,728 | 0,526 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 1,000 | 0,802 | 0,622 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 1,000 | 0,553 | 0,687 |
| Tore, 4 voisins | moyen | Imitation | 1,000 | 0,887 | 0,755 |

Part finale des envahisseurs partis de 25 nœuds sur 900, résidents Defector :

| Graphe | Gain | Règle | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Graphe complet | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,000 | 0,233 | 0,200 | 0,000 |
| Graphe complet | moyen | Fermi, β = 0,1 | 0,010 | 0,000 | 0,000 | 0,120 | 0,267 | 0,000 |
| Graphe complet | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,000 | 0,065 | 0,079 | 0,000 |
| Graphe complet | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,000 | 0,767 | 0,567 | 0,000 |
| Graphe complet | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,000 | 0,333 | 0,633 | 0,000 |
| Graphe complet | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,000 | 0,333 | 0,167 | 0,000 |
| Graphe complet | moyen | Fermi, β = 10 | 0,000 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Graphe complet | moyen | Fermi, β = 10 | 0,010 | 0,000 | 0,000 | 0,600 | 0,933 | 0,000 |
| Graphe complet | moyen | Fermi, β = 10 | 0,050 | 0,000 | 0,000 | 0,967 | 0,000 | 0,000 |
| Graphe complet | moyen | Imitation | 0,000 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Graphe complet | moyen | Imitation | 0,010 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Graphe complet | moyen | Imitation | 0,050 | 0,000 | 0,000 | 1,000 | 0,000 | 0,000 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,081 | 0,900 | 0,867 | 0,003 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,010 | 0,000 | 0,024 | 0,137 | 0,692 | 0,001 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,014 | 0,033 | 0,402 | 0,001 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,733 | 1,000 | 1,000 | 0,000 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,733 | 1,000 | 1,000 | 0,000 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,232 | 0,613 | 1,000 | 0,000 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,000 | 0,000 | 1,000 | 1,000 | 1,000 | 0,385 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,010 | 0,000 | 1,000 | 1,000 | 1,000 | 0,053 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,050 | 0,000 | 1,000 | 1,000 | 1,000 | 0,000 |
| Tore, 8 voisins | moyen | Imitation | 0,000 | 0,028 | 1,000 | 1,000 | 1,000 | 0,945 |
| Tore, 8 voisins | moyen | Imitation | 0,010 | 0,028 | 1,000 | 1,000 | 1,000 | 0,934 |
| Tore, 8 voisins | moyen | Imitation | 0,050 | 0,028 | 0,934 | 1,000 | 1,000 | 0,934 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,367 | 1,000 | 0,867 | 0,000 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,010 | 0,000 | 0,235 | 0,629 | 0,867 | 0,000 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,155 | 0,230 | 0,800 | 0,007 |
| Sans échelle | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,467 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,333 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,000 | 0,933 | 1,000 | 0,000 |
| Sans échelle | moyen | Fermi, β = 10 | 0,000 | 0,000 | 0,033 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Fermi, β = 10 | 0,010 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Fermi, β = 10 | 0,050 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Imitation | 0,000 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Imitation | 0,010 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Sans échelle | moyen | Imitation | 0,050 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,000 | 0,497 | 1,000 | 1,000 | 1,000 | 1,000 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,010 | 0,441 | 1,000 | 1,000 | 1,000 | 1,000 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,050 | 0,598 | 1,000 | 1,000 | 1,000 | 1,000 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,000 | 0,733 | 0,999 | 1,000 | 1,000 | 0,998 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,010 | 0,748 | 0,999 | 1,000 | 1,000 | 0,995 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,050 | 0,818 | 0,997 | 0,993 | 1,000 | 0,995 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,000 | 0,673 | 0,999 | 1,000 | 1,000 | 0,994 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,010 | 0,738 | 0,998 | 0,990 | 1,000 | 0,994 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,050 | 0,802 | 0,996 | 0,957 | 0,998 | 0,990 |
| Sans échelle | cumulé | Imitation | 0,000 | 0,481 | 0,992 | 1,000 | 1,000 | 0,973 |
| Sans échelle | cumulé | Imitation | 0,010 | 0,599 | 0,991 | 0,991 | 1,000 | 0,972 |
| Sans échelle | cumulé | Imitation | 0,050 | 0,751 | 0,987 | 0,970 | 0,998 | 0,963 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,041 | 0,247 | 0,211 | 0,008 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,010 | 0,001 | 0,028 | 0,062 | 0,155 | 0,015 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,022 | 0,027 | 0,066 | 0,011 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,571 | 1,000 | 1,000 | 0,000 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,376 | 0,718 | 0,999 | 0,000 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,128 | 0,104 | 0,978 | 0,000 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,000 | 0,000 | 1,000 | 1,000 | 1,000 | 0,002 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,010 | 0,000 | 0,996 | 1,000 | 1,000 | 0,000 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,050 | 0,000 | 0,936 | 0,991 | 1,000 | 0,000 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,000 | 0,008 | 1,000 | 1,000 | 1,000 | 0,345 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,010 | 0,026 | 1,000 | 1,000 | 1,000 | 0,344 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,050 | 0,026 | 0,999 | 1,000 | 1,000 | 0,200 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,093 | 0,908 | 0,879 | 0,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,010 | 0,000 | 0,034 | 0,061 | 0,793 | 0,001 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,012 | 0,013 | 0,453 | 0,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,967 | 1,000 | 1,000 | 0,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,932 | 0,967 | 1,000 | 0,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,292 | 0,627 | 1,000 | 0,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,000 | 0,000 | 1,000 | 1,000 | 1,000 | 0,003 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,010 | 0,000 | 1,000 | 1,000 | 1,000 | 0,001 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,050 | 0,000 | 1,000 | 1,000 | 1,000 | 0,000 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,000 | 0,010 | 1,000 | 1,000 | 1,000 | 0,118 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,010 | 0,026 | 1,000 | 1,000 | 1,000 | 0,112 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,050 | 0,026 | 0,948 | 1,000 | 1,000 | 0,065 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,000 | 0,000 | 0,059 | 0,743 | 0,947 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,010 | 0,000 | 0,057 | 0,209 | 0,620 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,050 | 0,000 | 0,021 | 0,038 | 0,353 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,000 | 0,000 | 0,967 | 1,000 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,010 | 0,000 | 0,900 | 1,000 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,050 | 0,000 | 0,288 | 0,552 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,000 | 0,000 | 1,000 | 1,000 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,010 | 0,000 | 1,000 | 1,000 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,050 | 0,000 | 1,000 | 1,000 | 1,000 | 0,000 |
| Tore, 4 voisins | moyen | Imitation | 0,000 | 0,000 | 1,000 | 1,000 | 1,000 | 0,594 |
| Tore, 4 voisins | moyen | Imitation | 0,010 | 0,046 | 1,000 | 1,000 | 1,000 | 0,594 |
| Tore, 4 voisins | moyen | Imitation | 0,050 | 0,046 | 0,999 | 1,000 | 1,000 | 0,594 |

Part finale de Defector parti de 25 nœuds, selon le résident :

| Graphe | Gain | Règle | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Graphe complet | moyen | Fermi, β = 0,1 | 0,000 | 0,933 | 0,000 | 0,000 | 0,000 | 0,117 |
| Graphe complet | moyen | Fermi, β = 0,1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,118 |
| Graphe complet | moyen | Fermi, β = 0,1 | 0,050 | 0,967 | 0,000 | 0,000 | 0,000 | 0,453 |
| Graphe complet | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,567 |
| Graphe complet | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,767 |
| Graphe complet | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 0,967 |
| Graphe complet | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,967 |
| Graphe complet | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Graphe complet | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Graphe complet | moyen | Imitation | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Graphe complet | moyen | Imitation | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Graphe complet | moyen | Imitation | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,178 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,010 | 1,000 | 0,001 | 0,002 | 0,000 | 0,174 |
| Tore, 8 voisins | moyen | Fermi, β = 0,1 | 0,050 | 0,967 | 0,009 | 0,008 | 0,000 | 0,254 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,933 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,900 |
| Tore, 8 voisins | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,535 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,830 |
| Tore, 8 voisins | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 8 voisins | moyen | Imitation | 0,000 | 0,996 | 0,000 | 0,000 | 0,000 | 0,002 |
| Tore, 8 voisins | moyen | Imitation | 0,010 | 0,278 | 0,000 | 0,000 | 0,000 | 0,001 |
| Tore, 8 voisins | moyen | Imitation | 0,050 | 0,278 | 0,000 | 0,000 | 0,000 | 0,010 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,000 | 1,000 | 0,001 | 0,000 | 0,000 | 0,691 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,010 | 1,000 | 0,002 | 0,000 | 0,000 | 0,550 |
| Sans échelle | moyen | Fermi, β = 0,1 | 0,050 | 1,000 | 0,068 | 0,128 | 0,000 | 0,729 |
| Sans échelle | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Sans échelle | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Sans échelle | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Sans échelle | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,996 |
| Sans échelle | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,998 |
| Sans échelle | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Sans échelle | moyen | Imitation | 0,000 | 0,997 | 0,000 | 0,000 | 0,000 | 0,007 |
| Sans échelle | moyen | Imitation | 0,010 | 0,985 | 0,000 | 0,000 | 0,000 | 0,225 |
| Sans échelle | moyen | Imitation | 0,050 | 0,985 | 0,000 | 0,000 | 0,000 | 0,421 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,000 | 0,996 | 0,299 | 0,000 | 0,000 | 0,754 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,010 | 1,000 | 0,292 | 0,633 | 0,000 | 0,846 |
| Sans échelle | cumulé | Fermi, β = 0,1 | 0,050 | 1,000 | 0,555 | 0,967 | 0,109 | 0,848 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,000 | 1,000 | 0,514 | 0,000 | 0,000 | 0,943 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,010 | 1,000 | 0,600 | 0,918 | 0,119 | 0,912 |
| Sans échelle | cumulé | Fermi, β = 1 | 0,050 | 1,000 | 0,799 | 0,987 | 0,527 | 0,994 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,000 | 1,000 | 0,488 | 0,000 | 0,002 | 0,912 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,010 | 1,000 | 0,586 | 0,865 | 0,112 | 0,959 |
| Sans échelle | cumulé | Fermi, β = 10 | 0,050 | 1,000 | 0,837 | 0,936 | 0,626 | 0,990 |
| Sans échelle | cumulé | Imitation | 0,000 | 0,994 | 0,852 | 0,405 | 0,405 | 0,941 |
| Sans échelle | cumulé | Imitation | 0,010 | 0,994 | 0,901 | 0,911 | 0,684 | 0,952 |
| Sans échelle | cumulé | Imitation | 0,050 | 0,994 | 0,931 | 0,946 | 0,840 | 0,962 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,000 | 0,498 | 0,017 | 0,000 | 0,000 | 0,043 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,010 | 0,465 | 0,016 | 0,016 | 0,004 | 0,042 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 0,1 | 0,050 | 0,365 | 0,016 | 0,022 | 0,008 | 0,096 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,452 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,567 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,002 | 0,004 | 0,000 | 0,768 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,213 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,284 |
| Petit monde, p = 0,01 | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 0,655 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,000 | 0,634 | 0,000 | 0,000 | 0,000 | 0,004 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,010 | 0,033 | 0,000 | 0,000 | 0,000 | 0,005 |
| Petit monde, p = 0,01 | moyen | Imitation | 0,050 | 0,033 | 0,001 | 0,000 | 0,000 | 0,005 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,000 | 1,000 | 0,005 | 0,000 | 0,000 | 0,155 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,010 | 1,000 | 0,006 | 0,001 | 0,000 | 0,171 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 0,1 | 0,050 | 0,966 | 0,006 | 0,006 | 0,001 | 0,240 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,842 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 0,932 |
| Petit monde, p = 0,1 | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,000 | 0,937 | 0,000 | 0,000 | 0,000 | 0,011 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,010 | 0,280 | 0,000 | 0,000 | 0,000 | 0,011 |
| Petit monde, p = 0,1 | moyen | Imitation | 0,050 | 0,283 | 0,000 | 0,000 | 0,000 | 0,015 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,000 | 1,000 | 0,002 | 0,000 | 0,000 | 0,135 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,010 | 1,000 | 0,003 | 0,002 | 0,000 | 0,131 |
| Tore, 4 voisins | moyen | Fermi, β = 0,1 | 0,050 | 1,000 | 0,023 | 0,009 | 0,000 | 0,181 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Fermi, β = 1 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,010 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Fermi, β = 10 | 0,050 | 1,000 | 0,000 | 0,000 | 0,000 | 1,000 |
| Tore, 4 voisins | moyen | Imitation | 0,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,002 |
| Tore, 4 voisins | moyen | Imitation | 0,010 | 0,023 | 0,000 | 0,000 | 0,000 | 0,006 |
| Tore, 4 voisins | moyen | Imitation | 0,050 | 0,023 | 0,001 | 0,000 | 0,000 | 0,006 |
