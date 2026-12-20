# Results

Written by `python -m axllm figures`. Do not edit by hand. Intervals are 95% bootstrap intervals unless stated otherwise.

## Generation

| Model | Condition | Strategies | Valid | Corrected | Rejected at first |
|---|---|---|---|---|---|
| deepseek-coder-v2-16b | P0 | 20 | 18 | 6 | 0.400 |
| deepseek-coder-v2-16b | P1 | 20 | 17 | 6 | 0.450 |
| deepseek-coder-v2-16b | P2 | 20 | 18 | 4 | 0.300 |
| deepseek-coder-v2-16b | P3 | 20 | 17 | 6 | 0.450 |
| deepseek-coder-v2-16b | P4 | 20 | 0 | 0 | 1.000 |
| gemma2-9b | P0 | 20 | 18 | 4 | 0.300 |
| gemma2-9b | P1 | 20 | 20 | 7 | 0.350 |
| gemma2-9b | P2 | 20 | 20 | 7 | 0.350 |
| gemma2-9b | P3 | 20 | 18 | 6 | 0.400 |
| gemma2-9b | P4 | 20 | 19 | 3 | 0.200 |
| llama3.1-8b | P0 | 20 | 20 | 3 | 0.150 |
| llama3.1-8b | P1 | 20 | 19 | 9 | 0.500 |
| llama3.1-8b | P2 | 20 | 19 | 7 | 0.400 |
| llama3.1-8b | P3 | 20 | 16 | 4 | 0.400 |
| llama3.1-8b | P4 | 20 | 19 | 9 | 0.500 |
| mistral-7b | P0 | 20 | 11 | 6 | 0.750 |
| mistral-7b | P1 | 20 | 9 | 3 | 0.700 |
| mistral-7b | P2 | 20 | 13 | 8 | 0.750 |
| mistral-7b | P3 | 20 | 6 | 4 | 0.900 |
| mistral-7b | P4 | 20 | 2 | 2 | 1.000 |
| qwen2.5-coder-14b | P0 | 20 | 20 | 2 | 0.100 |
| qwen2.5-coder-14b | P1 | 20 | 19 | 5 | 0.300 |
| qwen2.5-coder-14b | P2 | 20 | 13 | 5 | 0.600 |
| qwen2.5-coder-14b | P3 | 20 | 18 | 9 | 0.550 |
| qwen2.5-coder-14b | P4 | 20 | 15 | 2 | 0.350 |
| qwen2.5-coder-7b | P0 | 20 | 20 | 2 | 0.100 |
| qwen2.5-coder-7b | P1 | 20 | 20 | 1 | 0.050 |
| qwen2.5-coder-7b | P2 | 20 | 20 | 3 | 0.150 |
| qwen2.5-coder-7b | P3 | 20 | 19 | 1 | 0.100 |
| qwen2.5-coder-7b | P4 | 20 | 8 | 2 | 0.700 |

Reasons for rejection at the first attempt:

| Reason | Count |
|---|---|
| exception | 118 |
| unseeded_random | 57 |
| forbidden_import | 17 |
| forbidden_axelrod_name | 16 |
| syntax_error | 16 |
| history_mutation | 9 |
| opponent_attribute | 9 |
| opponent_escape | 8 |
| wrong_base_class | 7 |
| invalid_action | 3 |
| no_code_block | 3 |
| dunder | 1 |
| missing_class | 1 |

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

Source: `results/e4/20261219-201541`

Final cooperation in mixed populations, by ε:

| Graph | Payoff | Rule | ε = 0.00 | ε = 0.01 | ε = 0.05 |
|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 0.990 | 0.765 | 0.483 |
| Complete graph | mean | Fermi, β = 1 | 1.000 | 0.839 | 0.828 |
| Complete graph | mean | Fermi, β = 10 | 1.000 | 0.715 | 0.880 |
| Complete graph | mean | Imitation | 1.000 | 0.971 | 0.049 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.991 | 0.753 | 0.535 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 1.000 | 0.754 | 0.630 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 1.000 | 0.286 | 0.292 |
| Torus, 8 neighbours | mean | Imitation | 1.000 | 0.940 | 0.847 |
| Scale-free | mean | Fermi, β = 0.1 | 0.980 | 0.722 | 0.565 |
| Scale-free | mean | Fermi, β = 1 | 1.000 | 0.851 | 0.704 |
| Scale-free | mean | Fermi, β = 10 | 1.000 | 0.345 | 0.173 |
| Scale-free | mean | Imitation | 1.000 | 0.878 | 0.780 |
| Scale-free | sum | Fermi, β = 0.1 | 0.997 | 0.791 | 0.710 |
| Scale-free | sum | Fermi, β = 1 | 0.983 | 0.787 | 0.691 |
| Scale-free | sum | Fermi, β = 10 | 0.978 | 0.795 | 0.684 |
| Scale-free | sum | Imitation | 0.955 | 0.714 | 0.552 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.917 | 0.594 | 0.449 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 1.000 | 0.896 | 0.765 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 1.000 | 0.729 | 0.333 |
| Small world, p = 0.01 | mean | Imitation | 0.998 | 0.926 | 0.822 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.992 | 0.714 | 0.512 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 1.000 | 0.712 | 0.516 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 1.000 | 0.299 | 0.206 |
| Small world, p = 0.1 | mean | Imitation | 0.998 | 0.893 | 0.760 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.995 | 0.708 | 0.504 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 1.000 | 0.792 | 0.570 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 1.000 | 0.570 | 0.622 |
| Torus, 4 neighbours | mean | Imitation | 1.000 | 0.887 | 0.752 |

Final share of invaders starting from 25 nodes out of 900, residents Defector:

| Graph | Payoff | Rule | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.000 | 0.304 | 0.290 | 0.000 |
| Complete graph | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.001 | 0.111 | 0.241 | 0.000 |
| Complete graph | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.000 | 0.048 | 0.079 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.000 | 0.760 | 0.680 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.000 | 0.330 | 0.610 | 0.000 |
| Complete graph | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.000 | 0.272 | 0.180 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.000 | 0.580 | 0.960 | 0.000 |
| Complete graph | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.000 | 0.940 | 0.020 | 0.000 |
| Complete graph | mean | Imitation | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Imitation | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Complete graph | mean | Imitation | 0.050 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.071 | 0.880 | 0.870 | 0.001 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.034 | 0.176 | 0.679 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.021 | 0.062 | 0.499 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.850 | 1.000 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.730 | 0.970 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.247 | 0.655 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.378 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.056 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 8 neighbours | mean | Imitation | 0.000 | 0.028 | 1.000 | 1.000 | 1.000 | 0.945 |
| Torus, 8 neighbours | mean | Imitation | 0.010 | 0.028 | 1.000 | 1.000 | 1.000 | 0.934 |
| Torus, 8 neighbours | mean | Imitation | 0.050 | 0.028 | 0.934 | 1.000 | 1.000 | 0.934 |
| Scale-free | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.372 | 0.980 | 0.960 | 0.001 |
| Scale-free | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.225 | 0.626 | 0.910 | 0.000 |
| Scale-free | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.165 | 0.282 | 0.840 | 0.002 |
| Scale-free | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.560 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.260 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.010 | 0.912 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.000 | 0.000 | 0.010 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.010 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | mean | Imitation | 0.050 | 0.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.000 | 0.488 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.010 | 0.496 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 0.1 | 0.050 | 0.634 | 1.000 | 1.000 | 1.000 | 1.000 |
| Scale-free | sum | Fermi, β = 1 | 0.000 | 0.722 | 0.999 | 1.000 | 1.000 | 0.997 |
| Scale-free | sum | Fermi, β = 1 | 0.010 | 0.756 | 0.999 | 1.000 | 1.000 | 0.996 |
| Scale-free | sum | Fermi, β = 1 | 0.050 | 0.824 | 0.998 | 0.994 | 1.000 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.000 | 0.701 | 0.999 | 1.000 | 1.000 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.010 | 0.750 | 0.998 | 0.990 | 1.000 | 0.994 |
| Scale-free | sum | Fermi, β = 10 | 0.050 | 0.808 | 0.995 | 0.962 | 0.998 | 0.990 |
| Scale-free | sum | Imitation | 0.000 | 0.573 | 0.992 | 1.000 | 1.000 | 0.973 |
| Scale-free | sum | Imitation | 0.010 | 0.634 | 0.990 | 0.991 | 1.000 | 0.972 |
| Scale-free | sum | Imitation | 0.050 | 0.756 | 0.987 | 0.972 | 0.998 | 0.966 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.049 | 0.217 | 0.236 | 0.013 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.037 | 0.054 | 0.140 | 0.018 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.033 | 0.029 | 0.075 | 0.010 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.525 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.358 | 0.676 | 0.998 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.124 | 0.103 | 0.969 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.001 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.010 | 0.000 | 0.994 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.050 | 0.000 | 0.933 | 0.991 | 1.000 | 0.000 |
| Small world, p = 0.01 | mean | Imitation | 0.000 | 0.008 | 1.000 | 1.000 | 1.000 | 0.370 |
| Small world, p = 0.01 | mean | Imitation | 0.010 | 0.027 | 1.000 | 1.000 | 1.000 | 0.370 |
| Small world, p = 0.01 | mean | Imitation | 0.050 | 0.027 | 0.999 | 1.000 | 1.000 | 0.209 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.077 | 0.830 | 0.862 | 0.002 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.041 | 0.150 | 0.688 | 0.001 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.013 | 0.024 | 0.404 | 0.001 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.950 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.927 | 0.990 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.244 | 0.488 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.002 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Small world, p = 0.1 | mean | Imitation | 0.000 | 0.010 | 0.991 | 1.000 | 1.000 | 0.120 |
| Small world, p = 0.1 | mean | Imitation | 0.010 | 0.025 | 0.991 | 1.000 | 1.000 | 0.115 |
| Small world, p = 0.1 | mean | Imitation | 0.050 | 0.025 | 0.958 | 1.000 | 1.000 | 0.067 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.000 | 0.068 | 0.780 | 0.823 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.000 | 0.056 | 0.180 | 0.621 | 0.001 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.000 | 0.024 | 0.027 | 0.415 | 0.001 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.000 | 0.000 | 0.970 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.010 | 0.000 | 0.940 | 0.980 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.050 | 0.000 | 0.342 | 0.521 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.010 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.050 | 0.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| Torus, 4 neighbours | mean | Imitation | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 | 0.594 |
| Torus, 4 neighbours | mean | Imitation | 0.010 | 0.046 | 1.000 | 1.000 | 1.000 | 0.594 |
| Torus, 4 neighbours | mean | Imitation | 0.050 | 0.046 | 0.999 | 1.000 | 1.000 | 0.594 |

Final share of Defector starting from 25 nodes, by resident:

| Graph | Payoff | Rule | ε | Cooperator | GTFT | Grudger | TFT | WSLS |
|---|---|---|---|---|---|---|---|---|
| Complete graph | mean | Fermi, β = 0.1 | 0.000 | 0.970 | 0.000 | 0.000 | 0.000 | 0.166 |
| Complete graph | mean | Fermi, β = 0.1 | 0.010 | 0.990 | 0.000 | 0.000 | 0.000 | 0.130 |
| Complete graph | mean | Fermi, β = 0.1 | 0.050 | 0.990 | 0.000 | 0.000 | 0.000 | 0.328 |
| Complete graph | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.490 |
| Complete graph | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.750 |
| Complete graph | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 0.980 |
| Complete graph | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.990 |
| Complete graph | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Complete graph | mean | Imitation | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.990 | 0.000 | 0.000 | 0.000 | 0.161 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.980 | 0.002 | 0.001 | 0.000 | 0.187 |
| Torus, 8 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.960 | 0.004 | 0.012 | 0.000 | 0.217 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.950 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.950 |
| Torus, 8 neighbours | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.548 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.820 |
| Torus, 8 neighbours | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 8 neighbours | mean | Imitation | 0.000 | 0.996 | 0.000 | 0.000 | 0.000 | 0.002 |
| Torus, 8 neighbours | mean | Imitation | 0.010 | 0.278 | 0.000 | 0.000 | 0.000 | 0.001 |
| Torus, 8 neighbours | mean | Imitation | 0.050 | 0.278 | 0.000 | 0.000 | 0.000 | 0.010 |
| Scale-free | mean | Fermi, β = 0.1 | 0.000 | 1.000 | 0.003 | 0.000 | 0.000 | 0.611 |
| Scale-free | mean | Fermi, β = 0.1 | 0.010 | 1.000 | 0.033 | 0.004 | 0.000 | 0.583 |
| Scale-free | mean | Fermi, β = 0.1 | 0.050 | 1.000 | 0.085 | 0.121 | 0.000 | 0.725 |
| Scale-free | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.997 |
| Scale-free | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.999 |
| Scale-free | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Scale-free | mean | Imitation | 0.000 | 0.996 | 0.000 | 0.000 | 0.000 | 0.007 |
| Scale-free | mean | Imitation | 0.010 | 0.984 | 0.000 | 0.000 | 0.000 | 0.234 |
| Scale-free | mean | Imitation | 0.050 | 0.985 | 0.000 | 0.000 | 0.000 | 0.438 |
| Scale-free | sum | Fermi, β = 0.1 | 0.000 | 0.999 | 0.232 | 0.002 | 0.004 | 0.792 |
| Scale-free | sum | Fermi, β = 0.1 | 0.010 | 1.000 | 0.317 | 0.517 | 0.013 | 0.831 |
| Scale-free | sum | Fermi, β = 0.1 | 0.050 | 1.000 | 0.601 | 0.970 | 0.134 | 0.944 |
| Scale-free | sum | Fermi, β = 1 | 0.000 | 1.000 | 0.501 | 0.007 | 0.009 | 0.940 |
| Scale-free | sum | Fermi, β = 1 | 0.010 | 1.000 | 0.643 | 0.910 | 0.094 | 0.947 |
| Scale-free | sum | Fermi, β = 1 | 0.050 | 1.000 | 0.831 | 0.986 | 0.500 | 0.982 |
| Scale-free | sum | Fermi, β = 10 | 0.000 | 1.000 | 0.504 | 0.008 | 0.009 | 0.894 |
| Scale-free | sum | Fermi, β = 10 | 0.010 | 1.000 | 0.660 | 0.862 | 0.097 | 0.942 |
| Scale-free | sum | Fermi, β = 10 | 0.050 | 1.000 | 0.865 | 0.936 | 0.567 | 0.977 |
| Scale-free | sum | Imitation | 0.000 | 0.993 | 0.853 | 0.414 | 0.414 | 0.941 |
| Scale-free | sum | Imitation | 0.010 | 0.993 | 0.894 | 0.907 | 0.701 | 0.948 |
| Scale-free | sum | Imitation | 0.050 | 0.994 | 0.927 | 0.946 | 0.838 | 0.961 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.000 | 0.446 | 0.021 | 0.001 | 0.000 | 0.050 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.010 | 0.457 | 0.015 | 0.014 | 0.002 | 0.051 |
| Small world, p = 0.01 | mean | Fermi, β = 0.1 | 0.050 | 0.379 | 0.021 | 0.023 | 0.008 | 0.077 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.459 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.537 |
| Small world, p = 0.01 | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.002 | 0.004 | 0.000 | 0.748 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.216 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.254 |
| Small world, p = 0.01 | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 0.651 |
| Small world, p = 0.01 | mean | Imitation | 0.000 | 0.548 | 0.000 | 0.000 | 0.000 | 0.004 |
| Small world, p = 0.01 | mean | Imitation | 0.010 | 0.031 | 0.000 | 0.000 | 0.000 | 0.005 |
| Small world, p = 0.01 | mean | Imitation | 0.050 | 0.031 | 0.001 | 0.000 | 0.000 | 0.005 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.000 | 0.980 | 0.004 | 0.000 | 0.000 | 0.167 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.010 | 0.960 | 0.002 | 0.001 | 0.000 | 0.189 |
| Small world, p = 0.1 | mean | Fermi, β = 0.1 | 0.050 | 0.950 | 0.006 | 0.011 | 0.000 | 0.201 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 0.990 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.858 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.934 |
| Small world, p = 0.1 | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Small world, p = 0.1 | mean | Imitation | 0.000 | 0.937 | 0.000 | 0.000 | 0.000 | 0.012 |
| Small world, p = 0.1 | mean | Imitation | 0.010 | 0.314 | 0.000 | 0.000 | 0.000 | 0.012 |
| Small world, p = 0.1 | mean | Imitation | 0.050 | 0.316 | 0.000 | 0.000 | 0.000 | 0.016 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.000 | 0.990 | 0.001 | 0.000 | 0.000 | 0.160 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.010 | 0.960 | 0.001 | 0.001 | 0.000 | 0.156 |
| Torus, 4 neighbours | mean | Fermi, β = 0.1 | 0.050 | 0.960 | 0.010 | 0.011 | 0.000 | 0.214 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 0.990 |
| Torus, 4 neighbours | mean | Fermi, β = 1 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.010 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Fermi, β = 10 | 0.050 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Torus, 4 neighbours | mean | Imitation | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.002 |
| Torus, 4 neighbours | mean | Imitation | 0.010 | 0.023 | 0.000 | 0.000 | 0.000 | 0.006 |
| Torus, 4 neighbours | mean | Imitation | 0.050 | 0.023 | 0.001 | 0.000 | 0.000 | 0.006 |

## Generated strategies

Source: `results/llm/20261219-202355`

### Pilot (first ten samples of the first two models)

Medians by group, except counts and the shares of stochastic and nice strategies:

| Model | Condition | Strategies | Distinct | Stochastic | Nice | Slope | Distance to TFT | Distance to forgiving | Payoff, ε = 0 | Own copy, ε = 0 | Cooperation, ε = 0 | Payoff, ε = 0.05 | Own copy, ε = 0.05 | Cooperation, ε = 0.05 | gtft_invades_0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| llama3.1-8b | P0 | 10 | 9 | 0.600 | 0.500 | -1.794 | 0.408 | 0.234 | 2.307 | 2.915 | 0.834 | 2.043 | 2.535 | 0.642 | 0.058 |
| llama3.1-8b | P1 | 9 | 8 | 0.556 | 0.667 | -2.337 | 0.296 | 0.334 | 2.414 | 3.000 | 0.753 | 2.064 | 2.323 | 0.674 | 0.075 |
| llama3.1-8b | P2 | 10 | 8 | 0.400 | 0.800 | -2.370 | 0.354 | 0.232 | 2.446 | 3.000 | 0.757 | 2.072 | 2.262 | 0.530 | 0.061 |
| llama3.1-8b | P3 | 9 | 9 | 1.000 | 0.222 | 1.744 | 0.466 | 0.446 | 1.986 | 1.286 | 0.361 | 2.077 | 1.746 | 0.422 | 0.054 |
| llama3.1-8b | P4 | 9 | 7 | 1.000 | 0.333 | -1.247 | 0.414 | 0.232 | 2.304 | 2.655 | 0.828 | 1.972 | 2.408 | 0.613 | 0.051 |
| qwen2.5-coder-7b | P0 | 10 | 7 | 0.700 | 0.600 | -2.647 | 0.303 | 0.200 | 2.449 | 3.000 | 0.755 | 2.185 | 2.232 | 0.518 | 0.114 |
| qwen2.5-coder-7b | P1 | 10 | 5 | 0.400 | 0.600 | -2.770 | 0.000 | 0.181 | 2.593 | 3.000 | 0.753 | 2.212 | 2.241 | 0.517 | 0.105 |
| qwen2.5-coder-7b | P2 | 10 | 7 | 0.500 | 0.700 | -2.823 | 0.213 | 0.181 | 2.507 | 3.000 | 0.757 | 2.207 | 2.590 | 0.564 | 0.065 |
| qwen2.5-coder-7b | P3 | 10 | 10 | 0.700 | 0.500 | -1.047 | 0.286 | 0.208 | 2.352 | 2.974 | 0.665 | 2.157 | 2.253 | 0.501 | 0.099 |
| qwen2.5-coder-7b | P4 | 5 | 5 | 0.600 | 0.200 | -0.192 | 0.449 | 0.384 | 2.238 | 2.395 | 0.564 | 2.168 | 2.246 | 0.538 | 0.050 |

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

### Second sample

Tests fixed in NOTES.md before generation, pilot left out, Holm within each rank:

| rank | Planned test | Model | Measure | n | n (other) | Median | Median (other) | Cliff's delta | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|
| primary | robustness: tournament, P0 against GTFT | all models | score | 87 | 1 | 2.179 | 2.228 | -0.747 | 0.000 | 0.000 |
| primary | robustness: own copy, P0 against GTFT | all models | self_score | 87 | 1 | 2.266 | 2.856 | -0.724 | 0.000 | 0.000 |
| primary | robustness: GTFT mutant, P0 against neutral | all models | invaded | 87 | 1 | 0.099 | 0.050 | 0.483 | 0.000 | 0.000 |
| primary | noise announced: P3 against P0 | all models | score | 72 | 87 | 2.174 | 2.179 | -0.049 | 0.595 | 1.000 |
| primary | noise announced: P3 against P0 | all models | self_score | 72 | 87 | 2.281 | 2.266 | 0.080 | 0.389 | 1.000 |
| primary | memorisation: P4 against P0 | all models | distance_to_tft | 48 | 87 | 0.295 | 0.295 | -0.014 | 0.895 | 1.000 |
| primary | size: 14B against 7B | Qwen2.5-Coder | score | 85 | 42 | 2.208 | 2.197 | 0.111 | 0.309 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | deepseek-coder-v2-16b | score | 18 | 1 | 2.146 | 2.228 | -0.889 | 0.000 | 0.006 |
| secondary | robustness: own copy, P0 against GTFT | deepseek-coder-v2-16b | self_score | 18 | 1 | 2.317 | 2.856 | -0.556 | 0.002 | 0.056 |
| secondary | robustness: GTFT mutant, P0 against neutral | deepseek-coder-v2-16b | invaded | 18 | 1 | 0.076 | 0.050 | 0.444 | 0.024 | 0.497 |
| secondary | noise announced: P3 against P0 | deepseek-coder-v2-16b | score | 14 | 18 | 2.148 | 2.146 | 0.008 | 0.985 | 1.000 |
| secondary | noise announced: P3 against P0 | deepseek-coder-v2-16b | self_score | 14 | 18 | 2.271 | 2.317 | -0.111 | 0.608 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | gemma2-9b | score | 18 | 1 | 2.215 | 2.228 | -0.667 | 0.018 | 0.401 |
| secondary | robustness: own copy, P0 against GTFT | gemma2-9b | self_score | 18 | 1 | 2.266 | 2.856 | -0.889 | 0.000 | 0.001 |
| secondary | robustness: GTFT mutant, P0 against neutral | gemma2-9b | invaded | 18 | 1 | 0.096 | 0.050 | 0.444 | 0.008 | 0.219 |
| secondary | noise announced: P3 against P0 | gemma2-9b | score | 18 | 18 | 2.204 | 2.215 | -0.093 | 0.646 | 1.000 |
| secondary | noise announced: P3 against P0 | gemma2-9b | self_score | 18 | 18 | 2.268 | 2.266 | 0.074 | 0.716 | 1.000 |
| secondary | memorisation: P4 against P0 | gemma2-9b | distance_to_tft | 19 | 18 | 0.296 | 0.222 | 0.012 | 0.963 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | llama3.1-8b | score | 10 | 1 | 2.062 | 2.228 | -1.000 | 0.002 | 0.056 |
| secondary | robustness: own copy, P0 against GTFT | llama3.1-8b | self_score | 10 | 1 | 1.525 | 2.856 | -0.800 | 0.004 | 0.105 |
| secondary | robustness: GTFT mutant, P0 against neutral | llama3.1-8b | invaded | 10 | 1 | 0.079 | 0.050 | 0.200 | 0.193 | 1.000 |
| secondary | noise announced: P3 against P0 | llama3.1-8b | score | 7 | 10 | 2.140 | 2.062 | 0.229 | 0.475 | 1.000 |
| secondary | noise announced: P3 against P0 | llama3.1-8b | self_score | 7 | 10 | 2.402 | 1.525 | 0.571 | 0.055 | 1.000 |
| secondary | memorisation: P4 against P0 | llama3.1-8b | distance_to_tft | 9 | 10 | 0.435 | 0.378 | 0.233 | 0.414 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | mistral-7b | score | 11 | 1 | 2.125 | 2.228 | -1.000 | 0.001 | 0.029 |
| secondary | robustness: own copy, P0 against GTFT | mistral-7b | self_score | 11 | 1 | 2.314 | 2.856 | -0.455 | 0.014 | 0.314 |
| secondary | robustness: GTFT mutant, P0 against neutral | mistral-7b | invaded | 11 | 1 | 0.054 | 0.050 | 0.182 | 0.391 | 1.000 |
| secondary | noise announced: P3 against P0 | mistral-7b | score | 6 | 11 | 2.090 | 2.125 | -0.212 | 0.525 | 1.000 |
| secondary | noise announced: P3 against P0 | mistral-7b | self_score | 6 | 11 | 2.620 | 2.314 | 0.212 | 0.525 | 1.000 |
| secondary | memorisation: P4 against P0 | mistral-7b | distance_to_tft | 2 | 11 | 0.464 | 0.362 | 0.091 | 0.921 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | qwen2.5-coder-14b | score | 20 | 1 | 2.202 | 2.228 | -0.800 | 0.000 | 0.003 |
| secondary | robustness: own copy, P0 against GTFT | qwen2.5-coder-14b | self_score | 20 | 1 | 2.258 | 2.856 | -0.900 | 0.000 | 0.000 |
| secondary | robustness: GTFT mutant, P0 against neutral | qwen2.5-coder-14b | invaded | 20 | 1 | 0.124 | 0.050 | 0.800 | 0.000 | 0.001 |
| secondary | noise announced: P3 against P0 | qwen2.5-coder-14b | score | 18 | 20 | 2.190 | 2.202 | -0.161 | 0.405 | 1.000 |
| secondary | noise announced: P3 against P0 | qwen2.5-coder-14b | self_score | 18 | 20 | 2.290 | 2.258 | 0.239 | 0.214 | 1.000 |
| secondary | memorisation: P4 against P0 | qwen2.5-coder-14b | distance_to_tft | 15 | 20 | 0.208 | 0.255 | -0.187 | 0.349 | 1.000 |
| secondary | robustness: tournament, P0 against GTFT | qwen2.5-coder-7b | score | 10 | 1 | 2.224 | 2.228 | 0.000 | 0.432 | 1.000 |
| secondary | robustness: own copy, P0 against GTFT | qwen2.5-coder-7b | self_score | 10 | 1 | 2.314 | 2.856 | -0.600 | 0.010 | 0.244 |
| secondary | robustness: GTFT mutant, P0 against neutral | qwen2.5-coder-7b | invaded | 10 | 1 | 0.107 | 0.050 | 0.600 | 0.010 | 0.244 |
| secondary | noise announced: P3 against P0 | qwen2.5-coder-7b | score | 9 | 10 | 2.176 | 2.224 | -0.467 | 0.094 | 1.000 |
| secondary | noise announced: P3 against P0 | qwen2.5-coder-7b | self_score | 9 | 10 | 2.215 | 2.314 | -0.422 | 0.131 | 1.000 |
| secondary | memorisation: P4 against P0 | qwen2.5-coder-7b | distance_to_tft | 3 | 10 | 0.244 | 0.243 | 0.200 | 0.668 | 1.000 |

How many strategies do at least as well as GTFT, and whether the three levels rank them alike (Spearman). Not planned:

| ε | Strategies | Tournament | Own copy | GTFT mutant | All three | ρ tournament, own copy | ρ tournament, taken over | ρ own copy, taken over |
|---|---|---|---|---|---|---|---|---|
| 0 | 374 | 120 | 211 | 172 | 64 | 0.827 | -0.071 | -0.248 |
| 0.01 | 374 | 8 | 51 | 120 | 1 | 0.478 | 0.259 | -0.280 |
| 0.02 | 374 | 19 | 48 | 114 | 2 | 0.378 | 0.327 | -0.253 |
| 0.05 | 374 | 50 | 51 | 102 | 0 | 0.118 | 0.384 | -0.233 |
| 0.1 | 374 | 250 | 52 | 109 | 3 | -0.176 | 0.394 | -0.047 |

Medians by group, except counts and the shares of stochastic and nice strategies:

| Model | Condition | Strategies | Distinct | Stochastic | Nice | Slope | Distance to TFT | Distance to forgiving | Payoff, ε = 0 | Own copy, ε = 0 | Cooperation, ε = 0 | Payoff, ε = 0.05 | Own copy, ε = 0.05 | Cooperation, ε = 0.05 | gtft_invades_0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepseek-coder-v2-16b | P0 | 18 | 15 | 0.556 | 0.444 | -1.418 | 0.348 | 0.237 | 2.218 | 2.920 | 0.756 | 2.146 | 2.317 | 0.530 | 0.076 |
| deepseek-coder-v2-16b | P1 | 17 | 13 | 0.353 | 0.706 | -2.565 | 0.354 | 0.249 | 2.356 | 3.000 | 0.755 | 2.085 | 2.596 | 0.682 | 0.060 |
| deepseek-coder-v2-16b | P2 | 18 | 16 | 0.556 | 0.667 | -2.435 | 0.338 | 0.281 | 2.426 | 3.000 | 0.740 | 2.108 | 2.222 | 0.514 | 0.062 |
| deepseek-coder-v2-16b | P3 | 14 | 13 | 1.000 | 0.214 | -0.664 | 0.379 | 0.245 | 2.179 | 2.255 | 0.548 | 2.148 | 2.271 | 0.504 | 0.067 |
| gemma2-9b | P0 | 18 | 11 | 0.722 | 0.667 | -2.906 | 0.222 | 0.200 | 2.594 | 3.000 | 0.754 | 2.215 | 2.266 | 0.518 | 0.096 |
| gemma2-9b | P1 | 20 | 10 | 0.800 | 0.800 | -2.637 | 0.223 | 0.232 | 2.450 | 3.000 | 0.755 | 2.207 | 2.273 | 0.520 | 0.082 |
| gemma2-9b | P2 | 20 | 9 | 0.850 | 0.800 | -2.798 | 0.207 | 0.081 | 2.593 | 3.000 | 0.754 | 2.216 | 2.274 | 0.519 | 0.106 |
| gemma2-9b | P3 | 18 | 10 | 0.889 | 0.833 | -2.847 | 0.247 | 0.199 | 2.535 | 3.000 | 0.754 | 2.204 | 2.268 | 0.521 | 0.104 |
| gemma2-9b | P4 | 19 | 17 | 0.737 | 0.421 | -0.931 | 0.296 | 0.234 | 2.285 | 2.550 | 0.558 | 2.172 | 2.234 | 0.504 | 0.111 |
| llama3.1-8b | P0 | 10 | 10 | 0.700 | 0.300 | 0.500 | 0.378 | 0.296 | 2.126 | 1.778 | 0.406 | 2.062 | 1.525 | 0.350 | 0.079 |
| llama3.1-8b | P1 | 10 | 8 | 0.300 | 0.900 | -2.191 | 0.231 | 0.207 | 2.418 | 3.000 | 0.760 | 2.206 | 2.308 | 0.530 | 0.051 |
| llama3.1-8b | P2 | 9 | 7 | 0.556 | 0.778 | -2.554 | 0.414 | 0.232 | 2.313 | 3.000 | 0.893 | 2.056 | 2.457 | 0.600 | 0.064 |
| llama3.1-8b | P3 | 7 | 7 | 1.000 | 0.429 | -1.695 | 0.290 | 0.192 | 2.307 | 2.952 | 0.764 | 2.140 | 2.402 | 0.535 | 0.056 |
| llama3.1-8b | P4 | 9 | 9 | 1.000 | 0.444 | -0.834 | 0.435 | 0.329 | 2.257 | 2.770 | 0.726 | 2.154 | 2.245 | 0.542 | 0.039 |
| mistral-7b | P0 | 11 | 10 | 0.909 | 0.455 | -0.144 | 0.362 | 0.331 | 2.152 | 2.765 | 0.755 | 2.125 | 2.314 | 0.528 | 0.054 |
| mistral-7b | P1 | 9 | 6 | 1.000 | 0.111 | 0.726 | 0.521 | 0.551 | 2.101 | 1.000 | 0.337 | 2.056 | 1.174 | 0.260 | 0.029 |
| mistral-7b | P2 | 12 | 10 | 0.750 | 0.333 | -1.073 | 0.390 | 0.290 | 2.275 | 2.059 | 0.542 | 2.129 | 2.542 | 0.526 | 0.055 |
| mistral-7b | P3 | 6 | 6 | 1.000 | 0.333 | -0.514 | 0.429 | 0.346 | 2.131 | 2.644 | 0.710 | 2.090 | 2.620 | 0.695 | 0.038 |
| mistral-7b | P4 | 2 | 2 | 1.000 | 0.000 | -0.059 | 0.464 | 0.469 | 2.157 | 1.995 | 0.425 | 2.130 | 2.037 | 0.411 | 0.030 |
| qwen2.5-coder-14b | P0 | 20 | 12 | 0.700 | 0.550 | -2.653 | 0.255 | 0.181 | 2.430 | 3.000 | 0.743 | 2.202 | 2.258 | 0.514 | 0.124 |
| qwen2.5-coder-14b | P1 | 19 | 11 | 0.632 | 0.579 | -2.861 | 0.250 | 0.183 | 2.541 | 3.000 | 0.754 | 2.199 | 2.253 | 0.515 | 0.116 |
| qwen2.5-coder-14b | P2 | 13 | 13 | 0.692 | 0.615 | -2.263 | 0.274 | 0.183 | 2.500 | 3.000 | 0.731 | 2.228 | 2.529 | 0.575 | 0.071 |
| qwen2.5-coder-14b | P3 | 18 | 15 | 0.778 | 0.389 | -0.948 | 0.261 | 0.168 | 2.287 | 2.668 | 0.611 | 2.190 | 2.290 | 0.517 | 0.088 |
| qwen2.5-coder-14b | P4 | 15 | 10 | 0.600 | 0.667 | -2.869 | 0.208 | 0.181 | 2.593 | 3.000 | 0.754 | 2.216 | 2.292 | 0.523 | 0.099 |
| qwen2.5-coder-7b | P0 | 10 | 7 | 0.400 | 0.800 | -2.920 | 0.243 | 0.181 | 2.589 | 3.000 | 0.756 | 2.224 | 2.314 | 0.528 | 0.107 |
| qwen2.5-coder-7b | P1 | 10 | 7 | 0.500 | 0.600 | -2.052 | 0.240 | 0.181 | 2.516 | 3.000 | 0.754 | 2.209 | 2.269 | 0.515 | 0.108 |
| qwen2.5-coder-7b | P2 | 10 | 7 | 0.300 | 0.800 | -2.833 | 0.295 | 0.261 | 2.509 | 3.000 | 0.755 | 2.203 | 2.274 | 0.524 | 0.074 |
| qwen2.5-coder-7b | P3 | 9 | 6 | 1.000 | 0.111 | -0.085 | 0.309 | 0.183 | 2.202 | 1.268 | 0.541 | 2.176 | 2.215 | 0.508 | 0.122 |
| qwen2.5-coder-7b | P4 | 3 | 3 | 1.000 | 0.333 | -0.665 | 0.244 | 0.261 | 2.226 | 2.485 | 0.602 | 2.179 | 2.284 | 0.521 | 0.112 |

## Generated strategies: equal groups and replication

Source: `results/balanced/20261220-162316`

Third plan of NOTES.md, 5% noise. Usable programs by model, pilot left out:

| Model | Answers | Usable, first checks | Usable, corrected | New answers | Usable, new |
|---|---|---|---|---|---|
| deepseek-coder-v2-16b | 100 | 70 | 85 | 61 | 53 |
| gemma2-9b | 100 | 95 | 95 | 45 | 43 |
| llama3.1-8b | 50 | 45 | 47 | 86 | 83 |
| mistral-7b | 100 | 41 | 49 | 186 | 82 |
| qwen2.5-coder-14b | 100 | 85 | 94 | 46 | 46 |
| qwen2.5-coder-7b | 50 | 42 | 47 | 85 | 83 |

By condition, corrected checks, all answers:

| Model | Condition | Answers | Usable |
|---|---|---|---|
| deepseek-coder-v2-16b | P0 | 56 | 50 |
| deepseek-coder-v2-16b | P1 | 26 | 22 |
| deepseek-coder-v2-16b | P2 | 24 | 22 |
| deepseek-coder-v2-16b | P3 | 26 | 22 |
| deepseek-coder-v2-16b | P4 | 29 | 22 |
| gemma2-9b | P0 | 53 | 50 |
| gemma2-9b | P1 | 23 | 22 |
| gemma2-9b | P2 | 22 | 22 |
| gemma2-9b | P3 | 24 | 22 |
| gemma2-9b | P4 | 23 | 22 |
| llama3.1-8b | P0 | 43 | 42 |
| llama3.1-8b | P1 | 22 | 22 |
| llama3.1-8b | P2 | 24 | 22 |
| llama3.1-8b | P3 | 25 | 22 |
| llama3.1-8b | P4 | 22 | 22 |
| mistral-7b | P0 | 102 | 43 |
| mistral-7b | P1 | 37 | 22 |
| mistral-7b | P2 | 39 | 22 |
| mistral-7b | P3 | 62 | 22 |
| mistral-7b | P4 | 46 | 22 |
| qwen2.5-coder-14b | P0 | 52 | 52 |
| qwen2.5-coder-14b | P1 | 23 | 22 |
| qwen2.5-coder-14b | P2 | 22 | 22 |
| qwen2.5-coder-14b | P3 | 23 | 22 |
| qwen2.5-coder-14b | P4 | 26 | 22 |
| qwen2.5-coder-7b | P0 | 42 | 42 |
| qwen2.5-coder-7b | P1 | 22 | 22 |
| qwen2.5-coder-7b | P2 | 22 | 22 |
| qwen2.5-coder-7b | P3 | 24 | 22 |
| qwen2.5-coder-7b | P4 | 25 | 22 |

First 100 answers of each model, corrected checks: programs that run (95% Wilson interval), then programs that do at least as well as GTFT:

| index | answers | usable | low | high | score | self_score | invaded |
|---|---|---|---|---|---|---|---|
| deepseek-coder-v2-16b | 100.000 | 82.000 | 0.733 | 0.883 | 8.000 | 19.000 | 32.000 |
| gemma2-9b | 100.000 | 95.000 | 0.888 | 0.978 | 29.000 | 9.000 | 22.000 |
| llama3.1-8b | 100.000 | 95.000 | 0.888 | 0.978 | 7.000 | 20.000 | 40.000 |
| mistral-7b | 100.000 | 47.000 | 0.375 | 0.567 | 3.000 | 9.000 | 24.000 |
| qwen2.5-coder-14b | 100.000 | 94.000 | 0.875 | 0.972 | 32.000 | 10.000 | 9.000 |
| qwen2.5-coder-7b | 100.000 | 93.000 | 0.863 | 0.966 | 22.000 | 10.000 | 20.000 |

Each model on its own, new P0 strategies, each behaviour once: median, 95% bootstrap interval, gap to GTFT or to the neutral value:

| Model | Measure | Distinct | Median | low | high | gap |
|---|---|---|---|---|---|---|
| deepseek-coder-v2-16b | score | 18 | 2.128 | 2.080 | 2.186 | -0.096 |
| deepseek-coder-v2-16b | self_score | 18 | 2.295 | 2.190 | 2.653 | -0.563 |
| deepseek-coder-v2-16b | invaded | 18 | 0.057 | 0.043 | 0.105 | 0.007 |
| gemma2-9b | score | 17 | 2.068 | 2.061 | 2.196 | -0.156 |
| gemma2-9b | self_score | 17 | 2.232 | 1.738 | 2.281 | -0.626 |
| gemma2-9b | invaded | 17 | 0.088 | 0.049 | 0.107 | 0.038 |
| llama3.1-8b | score | 23 | 2.076 | 2.049 | 2.140 | -0.148 |
| llama3.1-8b | self_score | 23 | 2.065 | 1.304 | 2.225 | -0.793 |
| llama3.1-8b | invaded | 23 | 0.079 | 0.056 | 0.117 | 0.029 |
| mistral-7b | score | 20 | 2.097 | 2.062 | 2.161 | -0.127 |
| mistral-7b | self_score | 20 | 2.336 | 2.014 | 2.524 | -0.522 |
| mistral-7b | invaded | 20 | 0.050 | 0.018 | 0.068 | 0.000 |
| qwen2.5-coder-14b | score | 23 | 2.204 | 2.166 | 2.234 | -0.019 |
| qwen2.5-coder-14b | self_score | 23 | 2.566 | 2.284 | 2.764 | -0.292 |
| qwen2.5-coder-14b | invaded | 23 | 0.069 | 0.057 | 0.081 | 0.019 |
| qwen2.5-coder-7b | score | 21 | 2.131 | 2.057 | 2.179 | -0.093 |
| qwen2.5-coder-7b | self_score | 21 | 2.306 | 1.975 | 2.614 | -0.552 |
| qwen2.5-coder-7b | invaded | 21 | 0.056 | 0.045 | 0.074 | 0.006 |

Of 105 behaviours, 37 yield to the GTFT mutant more often than 1/20 and 23 less often (binomial tests, Holm).

Planned tests, Holm correction over the seven rows:

| Question | Measure | n | n (other) | Median | Median (other) | Effect | p | Share worse than GTFT | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|
| tournament, new P0 against GTFT | score | 105 | 0 | 2.114 | 2.224 | -0.752 | 0.000 | 0.876 | 0.000 |
| own copy, new P0 against GTFT | self_score | 105 | 0 | 2.276 | 2.858 | -0.752 | 0.000 | 0.876 | 0.000 |
| GTFT mutant, new P0 against neutral | invaded | 105 | 0 | 0.060 | 0.050 | 0.324 | 0.001 | 0.657 | 0.003 |
| noise announced: P3 against P0 | score | 119 | 120 | 2.164 | 2.155 | -0.052 | 0.499 |  | 0.499 |
| noise announced: P3 against P0 | self_score | 119 | 120 | 2.296 | 2.280 | 0.094 | 0.216 |  | 0.431 |
| memorisation: P4 against P0 | distance_to_tft | 120 | 120 | 0.333 | 0.309 | 0.133 | 0.077 |  | 0.230 |
| size: 14B against 7B | score | 100 | 100 | 2.212 | 2.173 | 0.355 | 0.000 |  | 0.000 |

Secondary results:

| Group | Measure | n | Median | Share worse than GTFT | p | p (Holm) |
|---|---|---|---|---|---|---|
| all models, every strategy | score | 180 | 2.142 | 0.817 | 0.000 | 0.000 |
| all models, every strategy | self_score | 180 | 2.281 | 0.850 | 0.000 | 0.000 |
| all models, every strategy | invaded | 180 | 0.068 | 0.722 | 0.000 | 0.000 |
| deepseek-coder-v2-16b, distinct | score | 18 | 2.128 | 0.944 | 0.000 | 0.000 |
| deepseek-coder-v2-16b, distinct | self_score | 18 | 2.295 | 0.833 | 0.000 | 0.003 |
| deepseek-coder-v2-16b, distinct | invaded | 18 | 0.057 | 0.722 | 0.064 | 0.192 |
| gemma2-9b, distinct | score | 17 | 2.068 | 0.882 | 0.000 | 0.002 |
| gemma2-9b, distinct | self_score | 17 | 2.232 | 0.882 | 0.000 | 0.003 |
| gemma2-9b, distinct | invaded | 17 | 0.088 | 0.706 | 0.027 | 0.133 |
| llama3.1-8b, distinct | score | 23 | 2.076 | 0.957 | 0.000 | 0.000 |
| llama3.1-8b, distinct | self_score | 23 | 2.065 | 0.913 | 0.000 | 0.000 |
| llama3.1-8b, distinct | invaded | 23 | 0.079 | 0.696 | 0.009 | 0.055 |
| mistral-7b, distinct | score | 20 | 2.097 | 0.950 | 0.000 | 0.000 |
| mistral-7b, distinct | self_score | 20 | 2.336 | 0.900 | 0.000 | 0.000 |
| mistral-7b, distinct | invaded | 20 | 0.050 | 0.500 | 0.940 | 0.940 |
| qwen2.5-coder-14b, distinct | score | 23 | 2.204 | 0.652 | 0.028 | 0.133 |
| qwen2.5-coder-14b, distinct | self_score | 23 | 2.566 | 0.870 | 0.000 | 0.000 |
| qwen2.5-coder-14b, distinct | invaded | 23 | 0.069 | 0.870 | 0.001 | 0.007 |
| qwen2.5-coder-7b, distinct | score | 21 | 2.131 | 0.857 | 0.000 | 0.001 |
| qwen2.5-coder-7b, distinct | self_score | 21 | 2.306 | 0.905 | 0.000 | 0.000 |
| qwen2.5-coder-7b, distinct | invaded | 21 | 0.056 | 0.524 | 0.243 | 0.486 |

Checks added after the planned tests were read. Size, 14B against 7B, stratified by condition:

| index | Effect | p | n | n (other) |
|---|---|---|---|---|
| score_distinct | 0.377 | 0.000 | 73.000 | 72.000 |
| self_score | 0.084 | 0.313 | 100.000 | 100.000 |
| invaded | 0.241 | 0.004 | 100.000 | 100.000 |

Cliff's delta on the tournament payoff in each condition:

| P0 | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| 0.105 | 0.265 | 0.455 | 0.285 | 0.665 |

Strategies of the equal groups that do at least as well as GTFT:

| score | self_score | invaded | all | Strategies |
|---|---|---|---|---|
| 105 | 101 | 201 | 1 | 599 |

New P0 strategies: 180 programs, 105 distinct behaviours, 84 of them written once. Largest groups:

| Nearest | Distance | programs | models | self_score_min | self_score_max | invaded_min | invaded_max |
|---|---|---|---|---|---|---|---|
| TitForTat | 0.000 | 22 | 5 | 2.231 | 2.322 | 0.076 | 0.154 |
| Cooperator | 0.000 | 19 | 3 | 2.244 | 2.953 | 0.009 | 0.074 |
| ZDGTFT2 | 0.081 | 9 | 3 | 2.225 | 2.334 | 0.097 | 0.134 |

GTFT mutant, mean of each behaviour instead of its first program: median 0.060, p = 0.0007.

Test on the GTFT mutant with one model left out, uncorrected p:

| without | p |
|---|---|
| deepseek-coder-v2-16b | 0.004 |
| gemma2-9b | 0.004 |
| llama3.1-8b | 0.006 |
| mistral-7b | 0.000 |
| qwen2.5-coder-14b | 0.017 |
| qwen2.5-coder-7b | 0.000 |

Medians of the new P0 strategies, 95% interval when models are resampled:

| index | low | high |
|---|---|---|
| score | 2.076 | 2.173 |
| self_score | 2.175 | 2.505 |
| invaded | 0.053 | 0.079 |

Nearest reference strategy, by moves played, equal groups:

| reference | programs |
|---|---|
| ZDGTFT2 | 167 |
| Cooperator | 118 |
| TitForTat | 89 |
| Defector | 70 |
| Grudger | 42 |
| TitFor2Tats | 40 |
| Alternator | 18 |
| Random | 16 |
| ZDExtort2 | 12 |
| SuspiciousTitForTat | 9 |
| GTFT | 8 |
| WinStayLoseShift | 7 |
| Prober | 2 |
| Gradual | 1 |

Medians of the equal groups (group sizes 19 to 20):

| Model | Condition | score | self_score | invaded | Distance to TFT |
|---|---|---|---|---|---|
| deepseek-coder-v2-16b | P0 | 2.144 | 2.328 | 0.081 | 0.348 |
| deepseek-coder-v2-16b | P1 | 2.069 | 2.662 | 0.055 | 0.404 |
| deepseek-coder-v2-16b | P2 | 2.132 | 2.296 | 0.059 | 0.312 |
| deepseek-coder-v2-16b | P3 | 2.129 | 2.244 | 0.059 | 0.414 |
| deepseek-coder-v2-16b | P4 | 2.152 | 2.416 | 0.049 | 0.306 |
| gemma2-9b | P0 | 2.219 | 2.272 | 0.091 | 0.222 |
| gemma2-9b | P1 | 2.212 | 2.292 | 0.081 | 0.223 |
| gemma2-9b | P2 | 2.217 | 2.287 | 0.107 | 0.207 |
| gemma2-9b | P3 | 2.196 | 2.289 | 0.115 | 0.247 |
| gemma2-9b | P4 | 2.177 | 2.256 | 0.099 | 0.297 |
| llama3.1-8b | P0 | 2.067 | 1.459 | 0.085 | 0.378 |
| llama3.1-8b | P1 | 2.142 | 2.341 | 0.061 | 0.304 |
| llama3.1-8b | P2 | 2.129 | 2.493 | 0.058 | 0.365 |
| llama3.1-8b | P3 | 2.101 | 2.376 | 0.057 | 0.416 |
| llama3.1-8b | P4 | 2.144 | 2.408 | 0.036 | 0.447 |
| mistral-7b | P0 | 2.068 | 2.524 | 0.051 | 0.414 |
| mistral-7b | P1 | 2.063 | 1.712 | 0.036 | 0.484 |
| mistral-7b | P2 | 2.126 | 2.326 | 0.059 | 0.414 |
| mistral-7b | P3 | 2.058 | 2.292 | 0.039 | 0.425 |
| mistral-7b | P4 | 2.091 | 2.377 | 0.026 | 0.463 |
| qwen2.5-coder-14b | P0 | 2.196 | 2.248 | 0.116 | 0.255 |
| qwen2.5-coder-14b | P1 | 2.217 | 2.269 | 0.116 | 0.264 |
| qwen2.5-coder-14b | P2 | 2.218 | 2.676 | 0.069 | 0.279 |
| qwen2.5-coder-14b | P3 | 2.209 | 2.303 | 0.076 | 0.271 |
| qwen2.5-coder-14b | P4 | 2.214 | 2.326 | 0.098 | 0.209 |
| qwen2.5-coder-7b | P0 | 2.190 | 2.298 | 0.080 | 0.263 |
| qwen2.5-coder-7b | P1 | 2.201 | 2.302 | 0.106 | 0.261 |
| qwen2.5-coder-7b | P2 | 2.108 | 2.293 | 0.054 | 0.302 |
| qwen2.5-coder-7b | P3 | 2.177 | 2.299 | 0.085 | 0.309 |
| qwen2.5-coder-7b | P4 | 2.138 | 2.254 | 0.053 | 0.345 |

Programs that crashed during the study:

| Strategy | Model | Condition | Error |
|---|---|---|---|
| deepseek-coder-v2-16b/P3/s01 | deepseek-coder-v2-16b | P3 | IndexError: list index out of range |
| deepseek-coder-v2-16b/P3/s03 | deepseek-coder-v2-16b | P3 | IndexError: list index out of range |
| deepseek-coder-v2-16b/P3/s15 | deepseek-coder-v2-16b | P3 | IndexError: list index out of range |
| llama3.1-8b/P3/s23 | llama3.1-8b | P3 | IndexError: list index out of range |
| llama3.1-8b/P4/s06 | llama3.1-8b | P4 | ZeroDivisionError: division by zero |
| mistral-7b/P1/s04 | mistral-7b | P1 | ZeroDivisionError: division by zero |
| mistral-7b/P1/s28 | mistral-7b | P1 | OverflowError: math range error |
| mistral-7b/P2/s09 | mistral-7b | P2 | TypeError: only 0-dimensional arrays can be converted to Python scalars |

## Follow-up: more probes

Source: `results/probes/20261220-205919`

478 pairs of new P0 programs share a behaviour. In a new match they differ with frequency 0.0002 without noise and 0.223 at 5% noise. Behaviours when the old probes are used, then the new ones without noise, then all; median takeover by GTFT and Wilcoxon p:

| index | Count | Median | p |
|---|---|---|---|
| original | 105 | 0.060 | 0.001 |
| quiet | 106 | 0.060 | 0.001 |
| all | 114 | 0.059 | 0.002 |

## Follow-up: longer network runs

Source: `results/long/20261220-205252`

Mixed populations under the Fermi rule, share of runs settled and cooperation:

| ε | Graph | Rule | settled_500 | settled_2500 | settled_5000 | cooperation_500 | cooperation_2500 | cooperation_5000 |
|---|---|---|---|---|---|---|---|---|
| 0.000 | von_neumann | imitation | 1.000 | 1.000 | 1.000 | 0.999 | 0.999 | 0.999 |
| 0.000 | von_neumann | fermi_0.1 | 0.000 | 0.460 | 0.800 | 0.988 | 1.000 | 1.000 |
| 0.000 | von_neumann | fermi_1 | 0.000 | 0.400 | 0.820 | 1.000 | 1.000 | 1.000 |
| 0.000 | von_neumann | fermi_10 | 0.000 | 0.440 | 0.700 | 1.000 | 1.000 | 1.000 |
| 0.000 | moore | imitation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.000 | moore | fermi_0.1 | 0.000 | 0.520 | 0.880 | 0.995 | 1.000 | 1.000 |
| 0.000 | moore | fermi_1 | 0.020 | 0.640 | 0.940 | 1.000 | 1.000 | 1.000 |
| 0.000 | moore | fermi_10 | 0.000 | 0.440 | 0.880 | 1.000 | 1.000 | 1.000 |
| 0.000 | small_world_0.01 | imitation | 1.000 | 1.000 | 1.000 | 0.997 | 0.997 | 0.997 |
| 0.000 | small_world_0.01 | fermi_0.1 | 0.000 | 0.020 | 0.120 | 0.899 | 0.998 | 1.000 |
| 0.000 | small_world_0.01 | fermi_1 | 0.000 | 0.020 | 0.020 | 1.000 | 1.000 | 1.000 |
| 0.000 | small_world_0.01 | fermi_10 | 0.000 | 0.000 | 0.080 | 1.000 | 1.000 | 1.000 |
| 0.000 | small_world_0.1 | imitation | 1.000 | 1.000 | 1.000 | 0.998 | 0.998 | 0.998 |
| 0.000 | small_world_0.1 | fermi_0.1 | 0.000 | 0.320 | 0.800 | 0.987 | 1.000 | 1.000 |
| 0.000 | small_world_0.1 | fermi_1 | 0.000 | 0.440 | 0.780 | 1.000 | 1.000 | 1.000 |
| 0.000 | small_world_0.1 | fermi_10 | 0.000 | 0.400 | 0.840 | 1.000 | 1.000 | 1.000 |
| 0.000 | scale_free | imitation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.000 | scale_free | fermi_0.1 | 0.400 | 1.000 | 1.000 | 0.977 | 0.980 | 0.980 |
| 0.000 | scale_free | fermi_1 | 0.200 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.000 | scale_free | fermi_10 | 0.320 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.000 | complete | imitation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.000 | complete | fermi_0.1 | 0.040 | 0.860 | 1.000 | 0.980 | 0.980 | 0.980 |
| 0.000 | complete | fermi_1 | 0.000 | 0.820 | 0.980 | 1.000 | 1.000 | 1.000 |
| 0.000 | complete | fermi_10 | 0.060 | 0.880 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.010 | von_neumann | imitation | 0.040 | 0.040 | 0.040 | 0.883 | 0.883 | 0.883 |
| 0.010 | von_neumann | fermi_0.1 | 0.000 | 0.680 | 0.940 | 0.702 | 0.872 | 0.871 |
| 0.010 | von_neumann | fermi_1 | 0.400 | 1.000 | 1.000 | 0.734 | 0.870 | 0.870 |
| 0.010 | von_neumann | fermi_10 | 0.600 | 0.980 | 1.000 | 0.453 | 0.333 | 0.333 |
| 0.010 | moore | imitation | 0.240 | 0.260 | 0.260 | 0.940 | 0.940 | 0.940 |
| 0.010 | moore | fermi_0.1 | 0.020 | 1.000 | 1.000 | 0.739 | 0.889 | 0.889 |
| 0.010 | moore | fermi_1 | 0.840 | 1.000 | 1.000 | 0.822 | 0.843 | 0.843 |
| 0.010 | moore | fermi_10 | 0.820 | 1.000 | 1.000 | 0.305 | 0.289 | 0.289 |
| 0.010 | small_world_0.01 | imitation | 0.000 | 0.000 | 0.000 | 0.926 | 0.925 | 0.926 |
| 0.010 | small_world_0.01 | fermi_0.1 | 0.000 | 0.000 | 0.180 | 0.582 | 0.772 | 0.881 |
| 0.010 | small_world_0.01 | fermi_1 | 0.000 | 0.460 | 0.880 | 0.906 | 0.916 | 0.950 |
| 0.010 | small_world_0.01 | fermi_10 | 0.040 | 0.960 | 1.000 | 0.723 | 0.287 | 0.281 |
| 0.010 | small_world_0.1 | imitation | 0.020 | 0.020 | 0.020 | 0.892 | 0.892 | 0.892 |
| 0.010 | small_world_0.1 | fermi_0.1 | 0.000 | 0.720 | 1.000 | 0.726 | 0.787 | 0.795 |
| 0.010 | small_world_0.1 | fermi_1 | 0.200 | 1.000 | 1.000 | 0.773 | 0.870 | 0.870 |
| 0.010 | small_world_0.1 | fermi_10 | 0.380 | 0.980 | 1.000 | 0.307 | 0.263 | 0.263 |
| 0.010 | scale_free | imitation | 0.000 | 0.000 | 0.000 | 0.876 | 0.876 | 0.876 |
| 0.010 | scale_free | fermi_0.1 | 0.460 | 1.000 | 1.000 | 0.630 | 0.675 | 0.675 |
| 0.010 | scale_free | fermi_1 | 1.000 | 1.000 | 1.000 | 0.879 | 0.879 | 0.879 |
| 0.010 | scale_free | fermi_10 | 1.000 | 1.000 | 1.000 | 0.286 | 0.286 | 0.286 |
| 0.010 | complete | imitation | 1.000 | 1.000 | 1.000 | 0.971 | 0.971 | 0.971 |
| 0.010 | complete | fermi_0.1 | 0.280 | 1.000 | 1.000 | 0.753 | 0.771 | 0.771 |
| 0.010 | complete | fermi_1 | 1.000 | 1.000 | 1.000 | 0.865 | 0.865 | 0.865 |
| 0.010 | complete | fermi_10 | 1.000 | 1.000 | 1.000 | 0.649 | 0.649 | 0.649 |
| 0.050 | von_neumann | imitation | 0.800 | 0.800 | 0.800 | 0.757 | 0.757 | 0.757 |
| 0.050 | von_neumann | fermi_0.1 | 0.000 | 0.820 | 1.000 | 0.465 | 0.644 | 0.651 |
| 0.050 | von_neumann | fermi_1 | 0.440 | 1.000 | 1.000 | 0.582 | 0.793 | 0.793 |
| 0.050 | von_neumann | fermi_10 | 0.660 | 1.000 | 1.000 | 0.705 | 0.737 | 0.737 |
| 0.050 | moore | imitation | 0.880 | 0.880 | 0.880 | 0.850 | 0.851 | 0.850 |
| 0.050 | moore | fermi_0.1 | 0.020 | 0.960 | 1.000 | 0.557 | 0.736 | 0.748 |
| 0.050 | moore | fermi_1 | 0.680 | 1.000 | 1.000 | 0.596 | 0.682 | 0.682 |
| 0.050 | moore | fermi_10 | 0.860 | 1.000 | 1.000 | 0.406 | 0.393 | 0.393 |
| 0.050 | small_world_0.01 | imitation | 0.060 | 0.060 | 0.060 | 0.817 | 0.816 | 0.817 |
| 0.050 | small_world_0.01 | fermi_0.1 | 0.000 | 0.020 | 0.240 | 0.466 | 0.578 | 0.631 |
| 0.050 | small_world_0.01 | fermi_1 | 0.000 | 0.580 | 0.960 | 0.757 | 0.682 | 0.788 |
| 0.050 | small_world_0.01 | fermi_10 | 0.060 | 1.000 | 1.000 | 0.399 | 0.161 | 0.161 |
| 0.050 | small_world_0.1 | imitation | 0.160 | 0.160 | 0.160 | 0.756 | 0.755 | 0.756 |
| 0.050 | small_world_0.1 | fermi_0.1 | 0.000 | 0.780 | 1.000 | 0.472 | 0.678 | 0.684 |
| 0.050 | small_world_0.1 | fermi_1 | 0.380 | 1.000 | 1.000 | 0.523 | 0.693 | 0.693 |
| 0.050 | small_world_0.1 | fermi_10 | 0.900 | 1.000 | 1.000 | 0.199 | 0.196 | 0.196 |
| 0.050 | scale_free | imitation | 0.200 | 0.200 | 0.200 | 0.773 | 0.773 | 0.773 |
| 0.050 | scale_free | fermi_0.1 | 0.420 | 1.000 | 1.000 | 0.445 | 0.478 | 0.478 |
| 0.050 | scale_free | fermi_1 | 1.000 | 1.000 | 1.000 | 0.729 | 0.729 | 0.729 |
| 0.050 | scale_free | fermi_10 | 1.000 | 1.000 | 1.000 | 0.159 | 0.159 | 0.159 |
| 0.050 | complete | imitation | 1.000 | 1.000 | 1.000 | 0.049 | 0.049 | 0.049 |
| 0.050 | complete | fermi_0.1 | 0.320 | 0.960 | 1.000 | 0.556 | 0.593 | 0.593 |
| 0.050 | complete | fermi_1 | 1.000 | 1.000 | 1.000 | 0.879 | 0.879 | 0.879 |
| 0.050 | complete | fermi_10 | 1.000 | 1.000 | 1.000 | 0.880 | 0.880 | 0.880 |

Shares with noise and β of 1 or 10:

| ε | Graph | Rule | Strategy | share_500 | share_2500 | share_5000 |
|---|---|---|---|---|---|---|
| 0.010 | von_neumann | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_1 | Defector | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_1 | GTFT | 0.217 | 0.360 | 0.360 |
| 0.010 | von_neumann | fermi_1 | Grudger | 0.316 | 0.140 | 0.140 |
| 0.010 | von_neumann | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_1 | WinStayLoseShift | 0.467 | 0.500 | 0.500 |
| 0.010 | von_neumann | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_10 | Defector | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_10 | GTFT | 0.132 | 0.040 | 0.040 |
| 0.010 | von_neumann | fermi_10 | Grudger | 0.717 | 0.900 | 0.900 |
| 0.010 | von_neumann | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | von_neumann | fermi_10 | WinStayLoseShift | 0.152 | 0.060 | 0.060 |
| 0.010 | moore | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_1 | Defector | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_1 | GTFT | 0.086 | 0.120 | 0.120 |
| 0.010 | moore | fermi_1 | Grudger | 0.203 | 0.180 | 0.180 |
| 0.010 | moore | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_1 | WinStayLoseShift | 0.710 | 0.700 | 0.700 |
| 0.010 | moore | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_10 | Defector | 0.103 | 0.120 | 0.120 |
| 0.010 | moore | fermi_10 | GTFT | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_10 | Grudger | 0.797 | 0.800 | 0.800 |
| 0.010 | moore | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | moore | fermi_10 | WinStayLoseShift | 0.100 | 0.080 | 0.080 |
| 0.010 | small_world_0.01 | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_1 | Defector | 0.008 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_1 | GTFT | 0.512 | 0.294 | 0.258 |
| 0.010 | small_world_0.01 | fermi_1 | Grudger | 0.066 | 0.073 | 0.028 |
| 0.010 | small_world_0.01 | fermi_1 | TitForTat | 0.006 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_1 | WinStayLoseShift | 0.407 | 0.633 | 0.714 |
| 0.010 | small_world_0.01 | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_10 | Defector | 0.024 | 0.038 | 0.040 |
| 0.010 | small_world_0.01 | fermi_10 | GTFT | 0.005 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_10 | Grudger | 0.312 | 0.914 | 0.920 |
| 0.010 | small_world_0.01 | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.01 | fermi_10 | WinStayLoseShift | 0.659 | 0.048 | 0.040 |
| 0.010 | small_world_0.1 | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_1 | Defector | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_1 | GTFT | 0.226 | 0.340 | 0.340 |
| 0.010 | small_world_0.1 | fermi_1 | Grudger | 0.259 | 0.140 | 0.140 |
| 0.010 | small_world_0.1 | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_1 | WinStayLoseShift | 0.515 | 0.520 | 0.520 |
| 0.010 | small_world_0.1 | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_10 | Defector | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_10 | GTFT | 0.012 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_10 | Grudger | 0.932 | 0.999 | 1.000 |
| 0.010 | small_world_0.1 | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | small_world_0.1 | fermi_10 | WinStayLoseShift | 0.056 | 0.001 | 0.000 |
| 0.010 | scale_free | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | scale_free | fermi_1 | Defector | 0.020 | 0.020 | 0.020 |
| 0.010 | scale_free | fermi_1 | GTFT | 0.360 | 0.360 | 0.360 |
| 0.010 | scale_free | fermi_1 | Grudger | 0.100 | 0.100 | 0.100 |
| 0.010 | scale_free | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | scale_free | fermi_1 | WinStayLoseShift | 0.520 | 0.520 | 0.520 |
| 0.010 | scale_free | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | scale_free | fermi_10 | Defector | 0.020 | 0.020 | 0.020 |
| 0.010 | scale_free | fermi_10 | GTFT | 0.000 | 0.000 | 0.000 |
| 0.010 | scale_free | fermi_10 | Grudger | 0.940 | 0.940 | 0.940 |
| 0.010 | scale_free | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | scale_free | fermi_10 | WinStayLoseShift | 0.040 | 0.040 | 0.040 |
| 0.010 | complete | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | complete | fermi_1 | Defector | 0.020 | 0.020 | 0.020 |
| 0.010 | complete | fermi_1 | GTFT | 0.300 | 0.300 | 0.300 |
| 0.010 | complete | fermi_1 | Grudger | 0.120 | 0.120 | 0.120 |
| 0.010 | complete | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | complete | fermi_1 | WinStayLoseShift | 0.560 | 0.560 | 0.560 |
| 0.010 | complete | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.010 | complete | fermi_10 | Defector | 0.040 | 0.040 | 0.040 |
| 0.010 | complete | fermi_10 | GTFT | 0.080 | 0.080 | 0.080 |
| 0.010 | complete | fermi_10 | Grudger | 0.400 | 0.400 | 0.400 |
| 0.010 | complete | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.010 | complete | fermi_10 | WinStayLoseShift | 0.480 | 0.480 | 0.480 |
| 0.050 | von_neumann | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | von_neumann | fermi_1 | Defector | 0.077 | 0.020 | 0.020 |
| 0.050 | von_neumann | fermi_1 | GTFT | 0.213 | 0.480 | 0.480 |
| 0.050 | von_neumann | fermi_1 | Grudger | 0.268 | 0.080 | 0.080 |
| 0.050 | von_neumann | fermi_1 | TitForTat | 0.013 | 0.000 | 0.000 |
| 0.050 | von_neumann | fermi_1 | WinStayLoseShift | 0.429 | 0.420 | 0.420 |
| 0.050 | von_neumann | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | von_neumann | fermi_10 | Defector | 0.025 | 0.040 | 0.040 |
| 0.050 | von_neumann | fermi_10 | GTFT | 0.676 | 0.780 | 0.780 |
| 0.050 | von_neumann | fermi_10 | Grudger | 0.184 | 0.140 | 0.140 |
| 0.050 | von_neumann | fermi_10 | TitForTat | 0.004 | 0.000 | 0.000 |
| 0.050 | von_neumann | fermi_10 | WinStayLoseShift | 0.112 | 0.040 | 0.040 |
| 0.050 | moore | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | moore | fermi_1 | Defector | 0.121 | 0.060 | 0.060 |
| 0.050 | moore | fermi_1 | GTFT | 0.231 | 0.340 | 0.340 |
| 0.050 | moore | fermi_1 | Grudger | 0.213 | 0.180 | 0.180 |
| 0.050 | moore | fermi_1 | TitForTat | 0.001 | 0.000 | 0.000 |
| 0.050 | moore | fermi_1 | WinStayLoseShift | 0.434 | 0.420 | 0.420 |
| 0.050 | moore | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | moore | fermi_10 | Defector | 0.072 | 0.060 | 0.060 |
| 0.050 | moore | fermi_10 | GTFT | 0.298 | 0.300 | 0.300 |
| 0.050 | moore | fermi_10 | Grudger | 0.523 | 0.560 | 0.560 |
| 0.050 | moore | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | moore | fermi_10 | WinStayLoseShift | 0.106 | 0.080 | 0.080 |
| 0.050 | small_world_0.01 | fermi_1 | Cooperator | 0.003 | 0.000 | 0.000 |
| 0.050 | small_world_0.01 | fermi_1 | Defector | 0.041 | 0.109 | 0.044 |
| 0.050 | small_world_0.01 | fermi_1 | GTFT | 0.460 | 0.348 | 0.475 |
| 0.050 | small_world_0.01 | fermi_1 | Grudger | 0.065 | 0.121 | 0.061 |
| 0.050 | small_world_0.01 | fermi_1 | TitForTat | 0.074 | 0.009 | 0.000 |
| 0.050 | small_world_0.01 | fermi_1 | WinStayLoseShift | 0.356 | 0.413 | 0.420 |
| 0.050 | small_world_0.01 | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.01 | fermi_10 | Defector | 0.071 | 0.060 | 0.060 |
| 0.050 | small_world_0.01 | fermi_10 | GTFT | 0.010 | 0.040 | 0.040 |
| 0.050 | small_world_0.01 | fermi_10 | Grudger | 0.530 | 0.860 | 0.860 |
| 0.050 | small_world_0.01 | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.01 | fermi_10 | WinStayLoseShift | 0.389 | 0.040 | 0.040 |
| 0.050 | small_world_0.1 | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.1 | fermi_1 | Defector | 0.075 | 0.040 | 0.040 |
| 0.050 | small_world_0.1 | fermi_1 | GTFT | 0.206 | 0.400 | 0.400 |
| 0.050 | small_world_0.1 | fermi_1 | Grudger | 0.340 | 0.180 | 0.180 |
| 0.050 | small_world_0.1 | fermi_1 | TitForTat | 0.036 | 0.020 | 0.020 |
| 0.050 | small_world_0.1 | fermi_1 | WinStayLoseShift | 0.343 | 0.360 | 0.360 |
| 0.050 | small_world_0.1 | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.1 | fermi_10 | Defector | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.1 | fermi_10 | GTFT | 0.119 | 0.120 | 0.120 |
| 0.050 | small_world_0.1 | fermi_10 | Grudger | 0.874 | 0.880 | 0.880 |
| 0.050 | small_world_0.1 | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | small_world_0.1 | fermi_10 | WinStayLoseShift | 0.007 | 0.000 | 0.000 |
| 0.050 | scale_free | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | scale_free | fermi_1 | Defector | 0.060 | 0.060 | 0.060 |
| 0.050 | scale_free | fermi_1 | GTFT | 0.380 | 0.380 | 0.380 |
| 0.050 | scale_free | fermi_1 | Grudger | 0.120 | 0.120 | 0.120 |
| 0.050 | scale_free | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | scale_free | fermi_1 | WinStayLoseShift | 0.440 | 0.440 | 0.440 |
| 0.050 | scale_free | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | scale_free | fermi_10 | Defector | 0.100 | 0.100 | 0.100 |
| 0.050 | scale_free | fermi_10 | GTFT | 0.040 | 0.040 | 0.040 |
| 0.050 | scale_free | fermi_10 | Grudger | 0.820 | 0.820 | 0.820 |
| 0.050 | scale_free | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | scale_free | fermi_10 | WinStayLoseShift | 0.040 | 0.040 | 0.040 |
| 0.050 | complete | fermi_1 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_1 | Defector | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_1 | GTFT | 0.920 | 0.920 | 0.920 |
| 0.050 | complete | fermi_1 | Grudger | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_1 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_1 | WinStayLoseShift | 0.080 | 0.080 | 0.080 |
| 0.050 | complete | fermi_10 | Cooperator | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_10 | Defector | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_10 | GTFT | 1.000 | 1.000 | 1.000 |
| 0.050 | complete | fermi_10 | Grudger | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_10 | TitForTat | 0.000 | 0.000 | 0.000 |
| 0.050 | complete | fermi_10 | WinStayLoseShift | 0.000 | 0.000 | 0.000 |

Invasions whose final share moves by more than 0.1 after 500 generations:

| ε | Graph | Rule | Invader | resident | share_500 | share_2500 | share_5000 |
|---|---|---|---|---|---|---|---|
| 0.000 | von_neumann | fermi_0.1 | GTFT | Defector | 0.071 | 0.240 | 0.240 |
| 0.000 | von_neumann | fermi_0.1 | Defector | WinStayLoseShift | 0.178 | 0.440 | 0.440 |
| 0.000 | moore | fermi_0.1 | Defector | WinStayLoseShift | 0.151 | 0.360 | 0.360 |
| 0.000 | small_world_0.01 | fermi_0.1 | TitForTat | Defector | 0.220 | 0.919 | 0.940 |
| 0.000 | small_world_0.01 | fermi_0.1 | GTFT | Defector | 0.044 | 0.122 | 0.225 |
| 0.000 | small_world_0.01 | fermi_0.1 | Grudger | Defector | 0.228 | 0.891 | 0.900 |
| 0.000 | small_world_0.01 | fermi_0.1 | Defector | WinStayLoseShift | 0.060 | 0.195 | 0.358 |
| 0.000 | small_world_0.01 | fermi_0.1 | Defector | Cooperator | 0.436 | 1.000 | 1.000 |
| 0.000 | small_world_0.01 | fermi_1 | GTFT | Defector | 0.548 | 0.980 | 0.980 |
| 0.000 | small_world_0.01 | fermi_1 | Defector | WinStayLoseShift | 0.500 | 1.000 | 1.000 |
| 0.000 | small_world_0.01 | fermi_10 | Defector | WinStayLoseShift | 0.218 | 0.821 | 0.992 |
| 0.000 | small_world_0.1 | fermi_0.1 | GTFT | Defector | 0.067 | 0.192 | 0.200 |
| 0.000 | small_world_0.1 | fermi_0.1 | Defector | WinStayLoseShift | 0.123 | 0.380 | 0.380 |
| 0.000 | small_world_0.1 | fermi_10 | Defector | WinStayLoseShift | 0.863 | 0.999 | 1.000 |
| 0.010 | von_neumann | fermi_0.1 | Grudger | Defector | 0.193 | 0.420 | 0.420 |
| 0.010 | von_neumann | fermi_0.1 | Defector | WinStayLoseShift | 0.171 | 0.400 | 0.400 |
| 0.010 | moore | fermi_0.1 | Grudger | Defector | 0.248 | 0.480 | 0.480 |
| 0.010 | moore | fermi_0.1 | Defector | WinStayLoseShift | 0.201 | 0.380 | 0.380 |
| 0.010 | moore | fermi_10 | Defector | WinStayLoseShift | 0.846 | 0.965 | 0.997 |
| 0.010 | small_world_0.01 | fermi_0.1 | TitForTat | Defector | 0.104 | 0.694 | 0.780 |
| 0.010 | small_world_0.01 | fermi_0.1 | GTFT | Defector | 0.053 | 0.125 | 0.187 |
| 0.010 | small_world_0.01 | fermi_0.1 | Grudger | Defector | 0.067 | 0.236 | 0.359 |
| 0.010 | small_world_0.01 | fermi_0.1 | Defector | WinStayLoseShift | 0.041 | 0.174 | 0.306 |
| 0.010 | small_world_0.01 | fermi_0.1 | Defector | Cooperator | 0.386 | 0.980 | 0.980 |
| 0.010 | small_world_0.01 | fermi_1 | GTFT | Defector | 0.348 | 0.999 | 1.000 |
| 0.010 | small_world_0.01 | fermi_1 | Grudger | Defector | 0.678 | 1.000 | 1.000 |
| 0.010 | small_world_0.01 | fermi_1 | Defector | WinStayLoseShift | 0.516 | 0.980 | 0.980 |
| 0.010 | small_world_0.01 | fermi_10 | Defector | WinStayLoseShift | 0.271 | 0.926 | 1.000 |
| 0.010 | small_world_0.1 | fermi_0.1 | TitForTat | Defector | 0.683 | 0.800 | 0.800 |
| 0.010 | small_world_0.1 | fermi_0.1 | Grudger | Defector | 0.171 | 0.420 | 0.420 |
| 0.010 | small_world_0.1 | fermi_0.1 | Defector | WinStayLoseShift | 0.116 | 0.360 | 0.360 |
| 0.050 | von_neumann | fermi_0.1 | TitForTat | Defector | 0.412 | 0.620 | 0.620 |
| 0.050 | von_neumann | fermi_0.1 | Defector | WinStayLoseShift | 0.202 | 0.500 | 0.500 |
| 0.050 | von_neumann | fermi_1 | Grudger | Defector | 0.601 | 0.780 | 0.780 |
| 0.050 | moore | fermi_0.1 | TitForTat | Defector | 0.452 | 0.580 | 0.580 |
| 0.050 | moore | fermi_0.1 | Defector | WinStayLoseShift | 0.271 | 0.480 | 0.480 |
| 0.050 | small_world_0.01 | fermi_0.1 | TitForTat | Defector | 0.099 | 0.490 | 0.654 |
| 0.050 | small_world_0.01 | fermi_0.1 | Defector | WinStayLoseShift | 0.078 | 0.394 | 0.559 |
| 0.050 | small_world_0.01 | fermi_0.1 | Defector | Cooperator | 0.396 | 1.000 | 1.000 |
| 0.050 | small_world_0.01 | fermi_1 | GTFT | Defector | 0.110 | 0.637 | 0.700 |
| 0.050 | small_world_0.01 | fermi_1 | Grudger | Defector | 0.118 | 0.679 | 0.760 |
| 0.050 | small_world_0.01 | fermi_1 | Defector | WinStayLoseShift | 0.739 | 1.000 | 1.000 |
| 0.050 | small_world_0.01 | fermi_10 | Defector | WinStayLoseShift | 0.650 | 1.000 | 1.000 |
| 0.050 | small_world_0.1 | fermi_0.1 | TitForTat | Defector | 0.417 | 0.620 | 0.620 |
| 0.050 | small_world_0.1 | fermi_0.1 | Defector | WinStayLoseShift | 0.260 | 0.580 | 0.580 |
| 0.050 | small_world_0.1 | fermi_1 | GTFT | Defector | 0.215 | 0.340 | 0.340 |
| 0.050 | small_world_0.1 | fermi_1 | Grudger | Defector | 0.458 | 0.680 | 0.680 |

Share of P0 programs that hold more than half of a Defector population:

| index | 500 | 2500 | 5000 | settled_500 | programs |
|---|---|---|---|---|---|
| complete | 0.080 | 0.080 | 0.080 | 0.989 | 87.000 |
| moore | 0.678 | 0.678 | 0.678 | 0.992 | 87.000 |
