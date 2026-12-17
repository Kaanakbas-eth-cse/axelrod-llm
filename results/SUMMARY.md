# Results

Written by `python -m axllm figures`. Do not edit by hand. Intervals are 95% bootstrap intervals unless stated otherwise.

## Generation

| Model | Condition | Strategies | Valid | Corrected | Rejected at first |
|---|---|---|---|---|---|
| llama3.1-8b | P0 | 10 | 10 | 1 | 0.100 |
| llama3.1-8b | P1 | 10 | 9 | 3 | 0.400 |
| llama3.1-8b | P2 | 10 | 10 | 4 | 0.400 |
| llama3.1-8b | P3 | 10 | 9 | 3 | 0.400 |
| llama3.1-8b | P4 | 10 | 10 | 5 | 0.500 |
| qwen2.5-coder-7b | P0 | 10 | 10 | 0 | 0.000 |
| qwen2.5-coder-7b | P1 | 10 | 10 | 1 | 0.100 |
| qwen2.5-coder-7b | P2 | 10 | 10 | 1 | 0.100 |
| qwen2.5-coder-7b | P3 | 10 | 10 | 1 | 0.100 |
| qwen2.5-coder-7b | P4 | 10 | 5 | 2 | 0.700 |

Reasons for rejection at the first attempt:

| Reason | Count |
|---|---|
| exception | 15 |
| unseeded_random | 7 |
| opponent_attribute | 2 |
| forbidden_axelrod_name | 2 |
| opponent_escape | 1 |
| invalid_action | 1 |

## Controls

Source: `results/controls/20261216-181611`

Nowak and May, final share of cooperators by b: 1.3: 0.854, 1.55: 0.804, 1.75: 0.756, 1.85: 0.315, 1.95: 0.315, 2.1: 0.036. Expected between 1.8 and 2: 0.318.

Neutral mutant: fixation 0.0508, expected 0.05 (p = 0.58).

Defector into Cooperator: 0.438 simulated, 0.442 exact.

| Graph | Invaders | Exact | axllm | p (axllm) | axelrod | axelrod runs | p (axelrod) |
|---|---|---|---|---|---|---|---|
| complete | 2 | 0.376 | 0.378 | 0.199 | 0.368 | 5000 | 0.215 |
| cycle | 4 | 0.913 | 0.913 | 0.584 | 0.916 | 5000 | 0.451 |
| small_world_0.1 | 4 | 0.866 | 0.866 | 0.406 | 0.876 | 5000 | 0.034 |

## E1: tournament without noise

Source: `results/e1/20261216-173740`

| Rank | Strategy | Payoff [95% CI] | Cooperation | Wins | Rank, random end |
|---|---|---|---|---|---|
| 1 | Gradual | 2.702 [2.696, 2.709] | 0.748 | 0.146 | 1 |
| 2 | ZDGTFT2 | 2.623 [2.598, 2.643] | 0.843 | 0.000 | 3 |
| 3 | TitForTat | 2.596 [2.593, 2.599] | 0.755 | 0.000 | 2 |
| 4 | GTFT | 2.584 [2.553, 2.611] | 0.871 | 0.000 | 4 |
| 5 | WinStayLoseShift | 2.477 [2.471, 2.482] | 0.756 | 0.025 | 5 |
| 6 | Grudger | 2.434 [2.429, 2.440] | 0.576 | 0.221 | 6 |
| 7 | TitFor2Tats | 2.396 [2.392, 2.402] | 0.779 | 0.000 | 7 |
| 8 | Cooperator | 2.311 [2.304, 2.318] | 1.000 | 0.000 | 8 |
| 9 | Prober | 2.280 [2.261, 2.298] | 0.420 | 0.239 | 9 |
| 10 | Alternator | 2.248 [2.242, 2.255] | 0.500 | 0.461 | 11 |
| 11 | SuspiciousTitForTat | 2.239 [2.236, 2.242] | 0.556 | 0.461 | 10 |
| 12 | Random | 2.082 [2.053, 2.110] | 0.500 | 0.459 | 12 |
| 13 | Defector | 1.905 [1.899, 1.912] | 0.000 | 0.857 | 13 |
| 14 | ZDExtort2 | 1.776 [1.767, 1.785] | 0.222 | 0.738 | 14 |

Spearman correlation between the two rankings: 0.991.

Measured behaviour:

| Strategy | Nearest | Distance | Distance to TFT | Nice | Provocable | Forgiving | Envy |
|---|---|---|---|---|---|---|---|
| TitForTat | SuspiciousTitForTat | 0.076 | 0.000 | yes | yes | yes | 0.000 |
| GTFT | ZDGTFT2 | 0.067 | 0.282 | yes | yes | yes | 0.000 |
| WinStayLoseShift | Grudger | 0.353 | 0.354 | yes | yes | no | 0.071 |
| TitFor2Tats | TitForTat | 0.181 | 0.181 | yes | no | yes | 0.000 |
| Grudger | Gradual | 0.066 | 0.295 | yes | yes | no | 0.214 |
| Cooperator | TitFor2Tats | 0.232 | 0.414 | yes | no | yes | 0.000 |
| Defector | Grudger | 0.291 | 0.586 | no | no | no | 0.857 |
| Random | Defector | 0.493 | 0.515 | no | yes | yes | 0.357 |
| Alternator | WinStayLoseShift | 0.430 | 0.551 | no | yes | yes | 0.500 |
| SuspiciousTitForTat | TitForTat | 0.076 | 0.076 | no | yes | yes | 0.429 |
| Prober | TitForTat | 0.223 | 0.223 | no | yes | no | 0.286 |
| Gradual | Grudger | 0.066 | 0.286 | yes | yes | yes | 0.214 |
| ZDExtort2 | Defector | 0.349 | 0.444 | no | yes | yes | 0.714 |
| ZDGTFT2 | GTFT | 0.067 | 0.248 | yes | yes | yes | 0.000 |

## E2: effect of noise

Source: `results/e2/20261216-173742`

Rank by noise level, and slope of the payoff against ε:

| Strategy | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 | Slope [95% CI] |
|---|---|---|---|---|---|---|
| Gradual | 1 | 1 | 2 | 8 | 5 | -4.62 [-4.85, -4.38] |
| ZDGTFT2 | 2 | 2 | 1 | 2 | 6 | -3.78 [-4.09, -3.48] |
| TitForTat | 3 | 4 | 4 | 4 | 2 | -2.88 [-3.07, -2.68] |
| GTFT | 4 | 3 | 3 | 3 | 10 | -3.63 [-3.96, -3.32] |
| WinStayLoseShift | 5 | 5 | 7 | 6 | 9 | -2.62 [-2.85, -2.39] |
| Grudger | 6 | 12 | 11 | 11 | 4 | -0.97 [-1.28, -0.69] |
| TitFor2Tats | 7 | 6 | 8 | 7 | 12 | -2.16 [-2.39, -1.93] |
| Cooperator | 8 | 10 | 12 | 14 | 14 | -2.87 [-3.19, -2.52] |
| Prober | 9 | 9 | 9 | 10 | 8 | -0.56 [-0.92, -0.20] |
| Alternator | 10 | 7 | 5 | 1 | 1 | -0.07 [-0.23, 0.10] |
| SuspiciousTitForTat | 11 | 8 | 6 | 5 | 3 | -0.53 [-0.69, -0.37] |
| Random | 12 | 11 | 10 | 9 | 11 | 0.47 [0.24, 0.71] |
| Defector | 13 | 13 | 13 | 12 | 7 | 2.65 [2.53, 2.75] |
| ZDExtort2 | 14 | 14 | 14 | 13 | 13 | 2.87 [2.57, 3.14] |

Payoff against its own copy:

| Strategy | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 |
|---|---|---|---|---|---|
| Alternator | 2.000 | 2.227 | 2.231 | 2.235 | 2.250 |
| Cooperator | 3.000 | 2.989 | 2.983 | 2.945 | 2.893 |
| Defector | 1.000 | 1.026 | 1.054 | 1.136 | 1.283 |
| GTFT | 3.000 | 2.964 | 2.946 | 2.859 | 2.755 |
| Gradual | 3.000 | 2.289 | 2.155 | 1.598 | 1.607 |
| Grudger | 3.000 | 1.486 | 1.254 | 1.222 | 1.356 |
| Prober | 1.020 | 1.051 | 1.074 | 1.184 | 1.348 |
| Random | 2.244 | 2.272 | 2.252 | 2.265 | 2.248 |
| SuspiciousTitForTat | 1.000 | 2.009 | 2.000 | 2.250 | 2.267 |
| TitFor2Tats | 3.000 | 2.990 | 2.975 | 2.947 | 2.882 |
| TitForTat | 3.000 | 2.389 | 2.343 | 2.264 | 2.305 |
| WinStayLoseShift | 3.000 | 2.952 | 2.895 | 2.762 | 2.582 |
| ZDExtort2 | 1.085 | 1.203 | 1.353 | 1.591 | 1.857 |
| ZDGTFT2 | 3.000 | 2.931 | 2.896 | 2.778 | 2.618 |

Share of random opponent weightings in which the strategy beats TFT:

| Strategy | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 |
|---|---|---|---|---|---|
| Alternator | 0.075 | 0.351 | 0.431 | 0.626 | 0.716 |
| Cooperator | 0.085 | 0.156 | 0.069 | 0.081 | 0.012 |
| Defector | 0.022 | 0.069 | 0.096 | 0.210 | 0.405 |
| GTFT | 0.310 | 0.821 | 0.696 | 0.514 | 0.089 |
| Gradual | 1.000 | 0.963 | 0.845 | 0.255 | 0.372 |
| Grudger | 0.180 | 0.085 | 0.126 | 0.207 | 0.418 |
| Prober | 0.094 | 0.180 | 0.198 | 0.212 | 0.325 |
| Random | 0.013 | 0.073 | 0.091 | 0.176 | 0.151 |
| SuspiciousTitForTat | 0.000 | 0.000 | 0.073 | 0.183 | 0.248 |
| TitFor2Tats | 0.044 | 0.332 | 0.291 | 0.324 | 0.145 |
| TitForTat | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| WinStayLoseShift | 0.059 | 0.426 | 0.277 | 0.322 | 0.213 |
| ZDExtort2 | 0.000 | 0.001 | 0.002 | 0.014 | 0.051 |
| ZDGTFT2 | 0.520 | 0.945 | 0.938 | 0.747 | 0.154 |

Share of weightings in which it ranks first:

| Strategy | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 |
|---|---|---|---|---|---|
| Alternator | 0.017 | 0.063 | 0.123 | 0.371 | 0.491 |
| Cooperator | 0.009 | 0.003 | 0.004 | 0.008 | 0.000 |
| Defector | 0.003 | 0.006 | 0.008 | 0.092 | 0.129 |
| GTFT | 0.000 | 0.164 | 0.032 | 0.061 | 0.000 |
| Gradual | 0.843 | 0.594 | 0.282 | 0.072 | 0.022 |
| Grudger | 0.014 | 0.000 | 0.006 | 0.006 | 0.159 |
| Prober | 0.041 | 0.057 | 0.076 | 0.038 | 0.031 |
| Random | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| SuspiciousTitForTat | 0.000 | 0.000 | 0.000 | 0.001 | 0.008 |
| TitFor2Tats | 0.000 | 0.035 | 0.061 | 0.115 | 0.054 |
| TitForTat | 0.000 | 0.004 | 0.006 | 0.073 | 0.103 |
| WinStayLoseShift | 0.000 | 0.003 | 0.005 | 0.017 | 0.001 |
| ZDExtort2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| ZDGTFT2 | 0.073 | 0.070 | 0.396 | 0.145 | 0.002 |

## E3: Moran process

Source: `results/e3/20261216-173746`

910 mutant-resident pairs. Mean absolute gap to the formula applied to mean payoffs: 0.0060 (maximum 0.053).

Number of favoured mutants (fixation above 1/N, p < 0.05 after Holm) against each resident:

| Resident | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 |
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

Fixation of a mutant in a population of Defector (neutral value 0.05):

| Mutant | ε = 0.00 | ε = 0.01 | ε = 0.02 | ε = 0.05 | ε = 0.10 |
|---|---|---|---|---|---|
| Alternator | 0.000 | 0.000 | 0.000 | 0.000 | 0.001 |
| Cooperator | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GTFT | 0.016 | 0.006 | 0.008 | 0.012 | 0.007 |
| Gradual | 0.152 | 0.095 | 0.099 | 0.055 | 0.040 |
| Grudger | 0.187 | 0.111 | 0.064 | 0.077 | 0.058 |
| Prober | 0.051 | 0.034 | 0.027 | 0.018 | 0.009 |
| Random | 0.000 | 0.000 | 0.000 | 0.001 | 0.001 |
| SuspiciousTitForTat | 0.052 | 0.138 | 0.130 | 0.115 | 0.067 |
| TitFor2Tats | 0.169 | 0.161 | 0.146 | 0.112 | 0.062 |
| TitForTat | 0.165 | 0.167 | 0.138 | 0.120 | 0.065 |
| WinStayLoseShift | 0.000 | 0.000 | 0.003 | 0.000 | 0.002 |
| ZDExtort2 | 0.043 | 0.049 | 0.057 | 0.054 | 0.030 |
| ZDGTFT2 | 0.058 | 0.054 | 0.049 | 0.034 | 0.023 |

## E4: networks

Source: `results/e4/20261216-173819`

Final cooperation in mixed populations, by ε:

| Graph | Payoff | Rule | ε = 0.00 | ε = 0.01 | ε = 0.05 |
|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 1.000 | 0.767 | 0.520 |
| Complete graph | mean | Fermi, β = 1 | 1.000 | 0.852 | 0.841 |
| Complete graph | mean | Fermi, β = 10 | 1.000 | 0.733 | 0.880 |
| Complete graph | mean | Imitation | 1.000 | 0.971 | 0.049 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.997 | 0.749 | 0.523 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 1.000 | 0.738 | 0.698 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 1.000 | 0.278 | 0.339 |
| Torus, 8 neighbours | mean | Imitation | 1.000 | 0.941 | 0.849 |
| Scale-free | mean | Fermi, β = 0.1 | 0.933 | 0.686 | 0.612 |
| Scale-free | mean | Fermi, β = 1 | 1.000 | 0.921 | 0.660 |
| Scale-free | mean | Fermi, β = 10 | 1.000 | 0.349 | 0.121 |
| Scale-free | mean | Imitation | 1.000 | 0.887 | 0.795 |
| Scale-free | sum | Fermi, β = 0.1 | 0.990 | 0.834 | 0.727 |
| Scale-free | sum | Fermi, β = 1 | 0.959 | 0.831 | 0.670 |
| Scale-free | sum | Fermi, β = 10 | 0.992 | 0.844 | 0.674 |
| Scale-free | sum | Imitation | 0.967 | 0.732 | 0.614 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.907 | 0.585 | 0.441 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 1.000 | 0.887 | 0.768 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 1.000 | 0.701 | 0.318 |
| Small world, p = 0.01 | mean | Imitation | 0.998 | 0.925 | 0.826 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.989 | 0.731 | 0.522 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 1.000 | 0.689 | 0.480 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 1.000 | 0.307 | 0.180 |
| Small world, p = 0.1 | mean | Imitation | 0.998 | 0.895 | 0.760 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 1.000 | 0.728 | 0.526 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 1.000 | 0.802 | 0.622 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 1.000 | 0.553 | 0.687 |
| Torus, 4 neighbours | mean | Imitation | 1.000 | 0.887 | 0.755 |

Final share of invaders starting from 25 nodes out of 900, residents Defector:

| Graph | Payoff | Rule | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.000 | 0.233 | 0.200 | 0.000 |
| Complete graph | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.000 | 0.120 | 0.267 | 0.000 |
| Complete graph | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.000 | 0.065 | 0.079 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.000 | 0.767 | 0.567 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.000 | 0.333 | 0.633 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.000 | 0.333 | 0.167 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.000 | 0.600 | 0.933 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.000 | 0.967 | 0.000 | 0.000 |
| Complete graph | mean | Imitation | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Imitation | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Imitation | 0.050 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.081 | 0.900 | 0.867 | 0.003 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.024 | 0.137 | 0.692 | 0.001 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.014 | 0.033 | 0.402 | 0.001 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.733 | 1.000 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.733 | 1.000 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.232 | 0.613 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.385 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.053 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Imitation | 0.000 | 0.028 | 1.000 | 1.000 | 1.000 | 0.945 |
| Torus, 8 neighbours | mean | Imitation | 0.010 | 0.028 | 1.000 | 1.000 | 1.000 | 0.934 |
| Torus, 8 neighbours | mean | Imitation | 0.050 | 0.028 | 0.934 | 1.000 | 1.000 | 0.934 |
| Scale-free | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.367 | 1.000 | 0.867 | 0.000 |
| Scale-free | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.235 | 0.629 | 0.867 | 0.000 |
| Scale-free | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.155 | 0.230 | 0.800 | 0.007 |
| Scale-free | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.467 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.333 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.000 | 0.933 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.000 | 0.000 | 0.033 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.050 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.000 | 0.497 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.010 | 0.441 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.050 | 0.598 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 1 | 0.000 | 0.733 | 0.999 | 1.000 | 1.000 | 0.998 |
| Scale-free | sum | Fermi, β = 1 | 0.010 | 0.748 | 0.999 | 1.000 | 1.000 | 0.995 |
| Scale-free | sum | Fermi, β = 1 | 0.050 | 0.818 | 0.997 | 0.993 | 1.000 | 0.995 |
| Scale-free | sum | Fermi, β = 10 | 0.000 | 0.673 | 0.999 | 1.000 | 1.000 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.010 | 0.738 | 0.998 | 0.990 | 1.000 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.050 | 0.802 | 0.996 | 0.957 | 0.998 | 0.990 |
| Scale-free | sum | Imitation | 0.000 | 0.481 | 0.992 | 1.000 | 1.000 | 0.973 |
| Scale-free | sum | Imitation | 0.010 | 0.599 | 0.991 | 0.991 | 1.000 | 0.972 |
| Scale-free | sum | Imitation | 0.050 | 0.751 | 0.987 | 0.970 | 0.998 | 0.963 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.041 | 0.247 | 0.211 | 0.008 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.010 | 0.001 | 0.028 | 0.062 | 0.155 | 0.015 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.022 | 0.027 | 0.066 | 0.011 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.571 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.376 | 0.718 | 0.999 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.128 | 0.104 | 0.978 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.002 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.996 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.936 | 0.991 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Imitation | 0.000 | 0.008 | 1.000 | 1.000 | 1.000 | 0.345 |
| Small world, p = 0.01 | mean | Imitation | 0.010 | 0.026 | 1.000 | 1.000 | 1.000 | 0.344 |
| Small world, p = 0.01 | mean | Imitation | 0.050 | 0.026 | 0.999 | 1.000 | 1.000 | 0.200 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.093 | 0.908 | 0.879 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.034 | 0.061 | 0.793 | 0.001 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.012 | 0.013 | 0.453 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.967 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.932 | 0.967 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.292 | 0.627 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.003 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.001 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Imitation | 0.000 | 0.010 | 1.000 | 1.000 | 1.000 | 0.118 |
| Small world, p = 0.1 | mean | Imitation | 0.010 | 0.026 | 1.000 | 1.000 | 1.000 | 0.112 |
| Small world, p = 0.1 | mean | Imitation | 0.050 | 0.026 | 0.948 | 1.000 | 1.000 | 0.065 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.059 | 0.743 | 0.947 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.057 | 0.209 | 0.620 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.021 | 0.038 | 0.353 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.967 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.900 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.288 | 0.552 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Imitation | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.594 |
| Torus, 4 neighbours | mean | Imitation | 0.010 | 0.046 | 1.000 | 1.000 | 1.000 | 0.594 |
| Torus, 4 neighbours | mean | Imitation | 0.050 | 0.046 | 0.999 | 1.000 | 1.000 | 0.594 |

Final share of Defector starting from 25 nodes, by resident:

| Graph | Payoff | Rule | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 0.000 | 0.933 | 0.000 | 0.000 | 0.000 | 0.117 |
| Complete graph | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.118 |
| Complete graph | mean | Fermi, β = 0.1 | 0.050 | 0.967 | 0.000 | 0.000 | 0.000 | 0.453 |
| Complete graph | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.567 |
| Complete graph | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.767 |
| Complete graph | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 0.967 |
| Complete graph | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.967 |
| Complete graph | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.178 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.001 | 0.002 | 0.000 | 0.174 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.967 | 0.009 | 0.008 | 0.000 | 0.254 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.933 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.900 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.535 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.830 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Imitation | 0.000 | 0.996 | 0.000 | 0.000 | 0.000 | 0.002 |
| Torus, 8 neighbours | mean | Imitation | 0.010 | 0.278 | 0.000 | 0.000 | 0.000 | 0.001 |
| Torus, 8 neighbours | mean | Imitation | 0.050 | 0.278 | 0.000 | 0.000 | 0.000 | 0.010 |
| Scale-free | mean | Fermi, β = 0.1 | 0.000 | 1.000 | 0.001 | 0.000 | 0.000 | 0.691 |
| Scale-free | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.002 | 0.000 | 0.000 | 0.550 |
| Scale-free | mean | Fermi, β = 0.1 | 0.050 | 1.000 | 0.068 | 0.128 | 0.000 | 0.729 |
| Scale-free | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.996 |
| Scale-free | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.998 |
| Scale-free | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Imitation | 0.000 | 0.997 | 0.000 | 0.000 | 0.000 | 0.007 |
| Scale-free | mean | Imitation | 0.010 | 0.985 | 0.000 | 0.000 | 0.000 | 0.225 |
| Scale-free | mean | Imitation | 0.050 | 0.985 | 0.000 | 0.000 | 0.000 | 0.421 |
| Scale-free | sum | Fermi, β = 0.1 | 0.000 | 0.996 | 0.299 | 0.000 | 0.000 | 0.754 |
| Scale-free | sum | Fermi, β = 0.1 | 0.010 | 1.000 | 0.292 | 0.633 | 0.000 | 0.846 |
| Scale-free | sum | Fermi, β = 0.1 | 0.050 | 1.000 | 0.555 | 0.967 | 0.109 | 0.848 |
| Scale-free | sum | Fermi, β = 1 | 0.000 | 1.000 | 0.514 | 0.000 | 0.000 | 0.943 |
| Scale-free | sum | Fermi, β = 1 | 0.010 | 1.000 | 0.600 | 0.918 | 0.119 | 0.912 |
| Scale-free | sum | Fermi, β = 1 | 0.050 | 1.000 | 0.799 | 0.987 | 0.527 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.000 | 1.000 | 0.488 | 0.000 | 0.002 | 0.912 |
| Scale-free | sum | Fermi, β = 10 | 0.010 | 1.000 | 0.586 | 0.865 | 0.112 | 0.959 |
| Scale-free | sum | Fermi, β = 10 | 0.050 | 1.000 | 0.837 | 0.936 | 0.626 | 0.990 |
| Scale-free | sum | Imitation | 0.000 | 0.994 | 0.852 | 0.405 | 0.405 | 0.941 |
| Scale-free | sum | Imitation | 0.010 | 0.994 | 0.901 | 0.911 | 0.684 | 0.952 |
| Scale-free | sum | Imitation | 0.050 | 0.994 | 0.931 | 0.946 | 0.840 | 0.962 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.000 | 0.498 | 0.017 | 0.000 | 0.000 | 0.043 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.010 | 0.465 | 0.016 | 0.016 | 0.004 | 0.042 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.050 | 0.365 | 0.016 | 0.022 | 0.008 | 0.096 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.452 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.567 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.002 | 0.004 | 0.000 | 0.768 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.213 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.284 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 0.655 |
| Small world, p = 0.01 | mean | Imitation | 0.000 | 0.634 | 0.000 | 0.000 | 0.000 | 0.004 |
| Small world, p = 0.01 | mean | Imitation | 0.010 | 0.033 | 0.000 | 0.000 | 0.000 | 0.005 |
| Small world, p = 0.01 | mean | Imitation | 0.050 | 0.033 | 0.001 | 0.000 | 0.000 | 0.005 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.000 | 1.000 | 0.005 | 0.000 | 0.000 | 0.155 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.006 | 0.001 | 0.000 | 0.171 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.050 | 0.966 | 0.006 | 0.006 | 0.001 | 0.240 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.842 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.932 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Imitation | 0.000 | 0.937 | 0.000 | 0.000 | 0.000 | 0.011 |
| Small world, p = 0.1 | mean | Imitation | 0.010 | 0.280 | 0.000 | 0.000 | 0.000 | 0.011 |
| Small world, p = 0.1 | mean | Imitation | 0.050 | 0.283 | 0.000 | 0.000 | 0.000 | 0.015 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.000 | 1.000 | 0.002 | 0.000 | 0.000 | 0.135 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.003 | 0.002 | 0.000 | 0.131 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.050 | 1.000 | 0.023 | 0.009 | 0.000 | 0.181 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Imitation | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.002 |
| Torus, 4 neighbours | mean | Imitation | 0.010 | 0.023 | 0.000 | 0.000 | 0.000 | 0.006 |
| Torus, 4 neighbours | mean | Imitation | 0.050 | 0.023 | 0.001 | 0.000 | 0.000 | 0.006 |

## Generated strategies

Source: `results/llm/20261217-184016`

Medians by group, except counts and the shares of stochastic and nice strategies:

| Model | Condition | Strategies | Distinct | Stochastic | Nice | Slope | Distance to TFT | Distance to forgiving | Payoff, ε = 0 | Own copy, ε = 0 | Cooperation, ε = 0 | Payoff, ε = 0.05 | Own copy, ε = 0.05 | Cooperation, ε = 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| llama3.1-8b | P0 | 10 | 9 | 0.600 | 0.500 | -1.794 | 0.408 | 0.234 | 2.307 | 2.915 | 0.834 | 2.043 | 2.535 | 0.642 |
| llama3.1-8b | P1 | 9 | 8 | 0.556 | 0.667 | -2.337 | 0.296 | 0.334 | 2.414 | 3.000 | 0.753 | 2.064 | 2.323 | 0.674 |
| llama3.1-8b | P2 | 10 | 8 | 0.400 | 0.800 | -2.370 | 0.354 | 0.232 | 2.446 | 3.000 | 0.757 | 2.072 | 2.262 | 0.530 |
| llama3.1-8b | P3 | 9 | 9 | 1.000 | 0.222 | 1.744 | 0.466 | 0.446 | 1.986 | 1.286 | 0.361 | 2.077 | 1.746 | 0.422 |
| llama3.1-8b | P4 | 9 | 7 | 1.000 | 0.333 | -1.247 | 0.414 | 0.232 | 2.304 | 2.655 | 0.828 | 1.972 | 2.408 | 0.613 |
| qwen2.5-coder-7b | P0 | 10 | 7 | 0.700 | 0.600 | -2.647 | 0.303 | 0.200 | 2.449 | 3.000 | 0.755 | 2.185 | 2.232 | 0.518 |
| qwen2.5-coder-7b | P1 | 10 | 5 | 0.400 | 0.600 | -2.770 | 0.000 | 0.181 | 2.593 | 3.000 | 0.753 | 2.212 | 2.241 | 0.517 |
| qwen2.5-coder-7b | P2 | 10 | 7 | 0.500 | 0.700 | -2.823 | 0.213 | 0.181 | 2.507 | 3.000 | 0.757 | 2.207 | 2.590 | 0.564 |
| qwen2.5-coder-7b | P3 | 10 | 10 | 0.700 | 0.500 | -1.047 | 0.286 | 0.208 | 2.352 | 2.974 | 0.665 | 2.157 | 2.253 | 0.501 |
| qwen2.5-coder-7b | P4 | 5 | 5 | 0.600 | 0.200 | -0.192 | 0.449 | 0.384 | 2.238 | 2.395 | 0.564 | 2.168 | 2.246 | 0.538 |

Planned tests, Holm correction over all rows:

| Planned test | Model | Measure | n | n (other) | Median | Median (other) | Cliff's delta | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|
| noise: P0 against GTFT | llama3.1-8b | slope | 10 | 1 | -1.794 | -3.703 | 1.000 | 0.002 | 0.016 |
| noise: announced (P3) against P0 | llama3.1-8b | slope | 9 | 10 | 1.744 | -1.794 | 0.444 | 0.111 | 0.470 |
| noise: announced (P3) against P0 | llama3.1-8b | distance_to_forgiving | 9 | 10 | 0.446 | 0.234 | 0.467 | 0.094 | 0.470 |
| memorisation: disguised (P4) against P0 | llama3.1-8b | distance_to_tft | 9 | 10 | 0.414 | 0.408 | 0.244 | 0.387 | 1.000 |
| noise: P0 against GTFT | qwen2.5-coder-7b | slope | 10 | 1 | -2.647 | -3.703 | 1.000 | 0.002 | 0.016 |
| noise: announced (P3) against P0 | qwen2.5-coder-7b | slope | 10 | 10 | -1.047 | -2.647 | 0.060 | 0.850 | 1.000 |
| noise: announced (P3) against P0 | qwen2.5-coder-7b | distance_to_forgiving | 10 | 10 | 0.208 | 0.200 | 0.110 | 0.704 | 1.000 |
| memorisation: disguised (P4) against P0 | qwen2.5-coder-7b | distance_to_tft | 5 | 10 | 0.449 | 0.303 | 0.780 | 0.019 | 0.116 |

Validated programs that crashed during the study, left out of every table:

| Strategy | Model | Condition | Error |
|---|---|---|---|
| llama3.1-8b/P4/s06 | llama3.1-8b | P4 | ZeroDivisionError: division by zero |

Nearest reference strategy:

| Model | Condition | Alternator | Cooperator | Defector | Grudger | Random | SuspiciousTitForTat | TitFor2Tats | TitForTat | ZDExtort2 | ZDGTFT2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| llama3.1-8b | P0 | 0 | 6 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| llama3.1-8b | P1 | 0 | 3 | 0 | 1 | 1 | 0 | 0 | 3 | 0 | 1 |
| llama3.1-8b | P2 | 1 | 3 | 1 | 2 | 0 | 0 | 0 | 2 | 0 | 1 |
| llama3.1-8b | P3 | 0 | 3 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| llama3.1-8b | P4 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| qwen2.5-coder-7b | P0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 5 |
| qwen2.5-coder-7b | P1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 6 | 0 | 3 |
| qwen2.5-coder-7b | P2 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 5 | 0 | 1 |
| qwen2.5-coder-7b | P3 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 2 | 0 | 4 |
| qwen2.5-coder-7b | P4 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

Final share of the P0 strategy of median payoff, invading Defector:

| Model | ε | Rule | complete | moore | scale_free | small_world_0.01 | small_world_0.1 | von_neumann |
|---|---|---|---|---|---|---|---|---|
| llama3.1-8b | 0.000 | fermi_1 | 0.013 | 0.023 | 0.103 | 0.029 | 0.016 | 0.006 |
| llama3.1-8b | 0.000 | fermi_10 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| llama3.1-8b | 0.000 | imitation | 0.000 | 0.028 | 0.000 | 0.012 | 0.011 | 0.000 |
| llama3.1-8b | 0.010 | fermi_1 | 0.094 | 0.109 | 0.578 | 0.042 | 0.140 | 0.077 |
| llama3.1-8b | 0.010 | fermi_10 | 0.233 | 0.833 | 1.000 | 0.340 | 0.900 | 0.967 |
| llama3.1-8b | 0.010 | imitation | 0.000 | 1.000 | 0.733 | 1.000 | 1.000 | 1.000 |
| llama3.1-8b | 0.050 | fermi_1 | 0.047 | 0.037 | 0.394 | 0.052 | 0.075 | 0.084 |
| llama3.1-8b | 0.050 | fermi_10 | 0.000 | 0.933 | 1.000 | 0.366 | 0.933 | 0.967 |
| llama3.1-8b | 0.050 | imitation | 0.000 | 1.000 | 0.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.000 | fermi_1 | 0.733 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.000 | fermi_10 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.000 | imitation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.010 | fermi_1 | 0.633 | 1.000 | 1.000 | 0.990 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.010 | fermi_10 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.010 | imitation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.050 | fermi_1 | 0.133 | 0.967 | 1.000 | 0.951 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.050 | fermi_10 | 0.067 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| qwen2.5-coder-7b | 0.050 | imitation | 0.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
