# Kokeilu A2 – tulokset

Ehdot: [model_a2.md](model_a2.md) (kirjattu ennen ajoa). Commit `52c59e025c621a0b2ca7d1ca6d0176bb1c348212`.
Opetus [2020, 2021, 2022], validointi [2023]. Testikaudet eivät ole mukana.

## Johtopäätös

**0/14 paria läpäisi.** Ennalta kirjatun säännön mukaan kokeilu lopetetaan, eikä tilastomallia viritetä enempää.

## 1. Läpäisy (ensisijainen mittari)

w mallissa p ∝ p_A2^w · p_aikainen_terävä^(1−w), kohde = katteeton terävä sulkeutuva todennäköisyys.
LV = klusteroitu bootstrap kierroksittain (2000 toistoa), Bonferroni 14 paria.
Siirto = opetuskausilla sovitetun w:n parannus validointikauden ristientropiaan (×1000, > 0 = parempi).
Läpäisy vaatii: LV:n alaraja > 0 **ja** siirto > 0.

**Toteutusvirheen korjaus:** ensimmäisessä ajossa (commit `25f80f1`) kolme paria "läpäisi", koska painon
optimoija palauttaa nollan sijaan noin 0,000006 ja alaraja oli siksi muodollisesti > 0. Ehto tarkoittaa aidosti
positiivista painoa, joten alarajaa verrataan nyt toleranssiin 0.001 (optimoijan tarkkuus 0,00001). Ehtoa
itsessään ei muutettu. Alaraja näytetään kuudella desimaalilla.

| sarja        | markkina   |   n (validointi) |      w | 99.64 % LV        |   w (opetus) |   siirto ×1000 | tulos   |
|:-------------|:-----------|-----------------:|-------:|:------------------|-------------:|---------------:|:--------|
| EPL          | 1x2        |              380 | 0.0000 | [0.000006, 0.045] |       0.0194 |        -0.0156 | ei läpi |
| EPL          | ou25       |              380 | 0.0019 | [0.000006, 0.069] |       0.0268 |        -0.0041 | ei läpi |
| BUNDESLIGA   | 1x2        |              306 | 0.0289 | [0.000006, 0.099] |       0.0545 |         0.0017 | ei läpi |
| BUNDESLIGA   | ou25       |              306 | 0.0000 | [0.000006, 0.068] |       0.0218 |        -0.0088 | ei läpi |
| LALIGA       | 1x2        |              380 | 0.0000 | [0.000006, 0.023] |       0.0000 |        -0.0000 | ei läpi |
| LALIGA       | ou25       |              380 | 0.0000 | [0.000006, 0.037] |       0.0033 |        -0.0032 | ei läpi |
| SERIEA       | 1x2        |              380 | 0.0689 | [0.000006, 0.189] |       0.0121 |         0.0121 | ei läpi |
| SERIEA       | ou25       |              380 | 0.0000 | [0.000006, 0.062] |       0.0654 |        -0.0359 | ei läpi |
| LIGUE1       | 1x2        |              306 | 0.0222 | [0.000006, 0.087] |       0.0449 |        -0.0002 | ei läpi |
| LIGUE1       | ou25       |              306 | 0.0301 | [0.000006, 0.141] |       0.0068 |         0.0016 | ei läpi |
| CHAMPIONSHIP | 1x2        |              552 | 0.0000 | [0.000006, 0.031] |       0.0000 |        -0.0000 | ei läpi |
| CHAMPIONSHIP | ou25       |              552 | 0.0000 | [0.000006, 0.006] |       0.0044 |        -0.0034 | ei läpi |
| EREDIVISIE   | 1x2        |              306 | 0.0000 | [0.000006, 0.035] |       0.0000 |        -0.0000 | ei läpi |
| EREDIVISIE   | ou25       |              306 | 0.0000 | [0.000006, 0.081] |       0.0280 |        -0.0185 | ei läpi |

## 2. Valitut parametrit (opetuskausilla)

| sarja        |   α |      ξ |   puoliintumisaika vrk |   τ_early |
|:-------------|----:|-------:|-----------------------:|----------:|
| EPL          | 0.3 | 0.004  |                    173 |        10 |
| BUNDESLIGA   | 0.3 | 0.004  |                    173 |        10 |
| LALIGA       | 0.3 | 0.004  |                    173 |        10 |
| SERIEA       | 0.3 | 0.004  |                    173 |        10 |
| LIGUE1       | 0.3 | 0.004  |                    173 |        10 |
| CHAMPIONSHIP | 1   | 0.002  |                    347 |        10 |
| EREDIVISIE   | 1   | 0.0015 |                    462 |        10 |

xG-sarjojen yhteinen viritys (10 parasta; α = 1 on vaiheen 3 maalimalli):

|   alpha |     xi |         n |   ll_1x2 |   ll_ou |   ll_sum |
|--------:|-------:|----------:|---------:|--------:|---------:|
|  0.3000 | 0.0040 | 5478.0000 |   0.9916 |  0.6815 |   1.6731 |
|  0.3000 | 0.0030 | 5478.0000 |   0.9920 |  0.6812 |   1.6732 |
|  0.0000 | 0.0040 | 5478.0000 |   0.9921 |  0.6815 |   1.6736 |
|  0.0000 | 0.0030 | 5478.0000 |   0.9927 |  0.6813 |   1.6740 |
|  0.3000 | 0.0020 | 5478.0000 |   0.9933 |  0.6813 |   1.6747 |
|  0.5000 | 0.0030 | 5478.0000 |   0.9928 |  0.6820 |   1.6748 |
|  0.5000 | 0.0040 | 5478.0000 |   0.9927 |  0.6826 |   1.6754 |
|  0.5000 | 0.0020 | 5478.0000 |   0.9938 |  0.6819 |   1.6757 |
|  0.0000 | 0.0020 | 5478.0000 |   0.9942 |  0.6817 |   1.6758 |
|  0.3000 | 0.0015 | 5478.0000 |   0.9945 |  0.6817 |   1.6762 |

## 3. Tiedoksi: lopputulos kohteena (validointi)

w > 0 tässä voi johtua myös markkinan lievästä ylivarmuudesta eikä mallin omasta informaatiosta, joten tämä ei ole
läpäisyehto.

| sarja        | markkina   |   log loss A2 |   log loss aikainen terävä |   w (kohde tulos) |   parannus ×1000 (in-sample) |
|:-------------|:-----------|--------------:|---------------------------:|------------------:|-----------------------------:|
| EPL          | 1x2        |        0.9372 |                     0.9068 |            0.0000 |                      -0.0001 |
| EPL          | ou25       |        0.6520 |                     0.6469 |            0.1180 |                       0.0930 |
| BUNDESLIGA   | 1x2        |        0.9772 |                     0.9454 |            0.0000 |                      -0.0001 |
| BUNDESLIGA   | ou25       |        0.6467 |                     0.6406 |            0.0000 |                      -0.0000 |
| LALIGA       | 1x2        |        0.9625 |                     0.9466 |            0.0000 |                      -0.0001 |
| LALIGA       | ou25       |        0.6623 |                     0.6529 |            0.0000 |                      -0.0000 |
| SERIEA       | 1x2        |        0.9842 |                     0.9669 |            0.0000 |                      -0.0001 |
| SERIEA       | ou25       |        0.6785 |                     0.6810 |            0.7959 |                       2.7577 |
| LIGUE1       | 1x2        |        1.0351 |                     1.0151 |            0.0000 |                      -0.0001 |
| LIGUE1       | ou25       |        0.6900 |                     0.6863 |            0.0638 |                       0.0174 |
| CHAMPIONSHIP | 1x2        |        1.0388 |                     1.0148 |            0.0000 |                      -0.0000 |
| CHAMPIONSHIP | ou25       |        0.6995 |                     0.6817 |            0.0000 |                      -0.0000 |
| EREDIVISIE   | 1x2        |        0.9286 |                     0.9028 |            0.0000 |                      -0.0001 |
| EREDIVISIE   | ou25       |        0.6560 |                     0.6428 |            0.0000 |                      -0.0000 |
