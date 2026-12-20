# Kokeilu A3 – tulokset

Ehdot: [model_a3.md](model_a3.md) (kirjattu ennen ajoa). Commit `93151363035d813badfd0d9a03e7d2f332f64659`.
Opetus [2020, 2021, 2022], validointi [2023], testi [2024, 2025] (vain vaiheen 1 läpäisseille).

## Johtopäätös

**Vaihe 1: 1/10 paria läpäisi. Vaihe 2: 0 paria läpäisi.** Ennalta kirjatun säännön mukaan heikommat sarjat on testattu, eikä niitä viritetä enempää. Seuraava kokeilu on A4 (ottelutiheys).

**Toteutusvirheiden korjaukset (ehtoja ei muutettu):** ajo kaatui kahdesti ennen tulosten tallennusta, kun
vaihe 1 oli jo valmis: (1) testikausien suojalukko esti ennalta kirjatun vaiheen 2
(commit `60a696c`: `allow_test=True` vain vaiheessa 2), (2) kierrostunnus oli merkkijono eikä numero (commit `9315136`). Vaihe 1 on deterministinen
(kiinteä siemen), joten sen tulos ei riipu uusinnasta.

## 1. Vaihe 1: validointi

w mallissa p ∝ p_A^w · p_aikainen_terävä^(1−w), kohde = katteeton terävä sulkeutuva todennäköisyys.
LV = klusteroitu bootstrap kierroksittain (2000 toistoa), Bonferroni 0.025 / 10.
Läpäisy: alaraja > 0.001 **ja** siirto > 0.

| sarja       | markkina   |   n (validointi) |      w | 99.75 % LV        |   w (opetus) |   siirto ×1000 | tulos   |
|:------------|:-----------|-----------------:|-------:|:------------------|-------------:|---------------:|:--------|
| LEAGUE1     | 1x2        |              552 | 0.0121 | [0.000006, 0.064] |       0.0084 |         0.0020 | ei läpi |
| LEAGUE1     | ou25       |              552 | 0.0806 | [0.040789, 0.142] |       0.0338 |         0.0458 | LÄPI    |
| LEAGUE2     | 1x2        |              552 | 0.0000 | [0.000006, 0.036] |       0.0000 |        -0.0000 | ei läpi |
| LEAGUE2     | ou25       |              552 | 0.0327 | [0.001236, 0.065] |       0.0923 |        -0.0451 | ei läpi |
| BUNDESLIGA2 | 1x2        |              306 | 0.0000 | [0.000006, 0.043] |       0.0064 |        -0.0033 | ei läpi |
| BUNDESLIGA2 | ou25       |              306 | 0.0083 | [0.000006, 0.066] |       0.0155 |         0.0003 | ei läpi |
| SERIEB      | 1x2        |              379 | 0.0229 | [0.000006, 0.070] |       0.0048 |         0.0052 | ei läpi |
| SERIEB      | ou25       |              379 | 0.0104 | [0.000006, 0.081] |       0.0403 |        -0.0086 | ei läpi |
| SEGUNDA     | 1x2        |              462 | 0.0450 | [0.000006, 0.128] |       0.0755 |         0.0134 | ei läpi |
| SEGUNDA     | ou25       |              462 | 0.0000 | [0.000006, 0.044] |       0.0362 |        -0.0273 | ei läpi |

## 2. Vaihe 2: testi

| sarja   | markkina   |   n (testi) |   w (2020–23) |   parannus ×1000 | 99.750 % LV       | tulos   |
|:--------|:-----------|------------:|--------------:|-----------------:|:------------------|:--------|
| LEAGUE1 | ou25       |        1104 |        0.0457 |           0.3936 | [-0.0031, 1.6019] | ei läpi |

## 3. Valitut parametrit (opetuskausilla)

| sarja       |      ξ |   puoliintumisaika vrk |   τ_early |
|:------------|-------:|-----------------------:|----------:|
| LEAGUE1     | 0.002  |                    347 |        10 |
| LEAGUE2     | 0.0015 |                    462 |        10 |
| BUNDESLIGA2 | 0.002  |                    347 |        10 |
| SERIEB      | 0.002  |                    347 |        10 |
| SEGUNDA     | 0.002  |                    347 |        10 |

## 4. Tiedoksi: lopputulos kohteena (validointi)

| sarja       | markkina   |   log loss A2 |   log loss aikainen terävä |   w (kohde tulos) |   parannus ×1000 (in-sample) |
|:------------|:-----------|--------------:|---------------------------:|------------------:|-----------------------------:|
| LEAGUE1     | 1x2        |        1.0308 |                     1.0263 |            0.3508 |                       1.8417 |
| LEAGUE1     | ou25       |        0.7043 |                     0.6814 |            0.0000 |                      -0.0001 |
| LEAGUE2     | 1x2        |        1.0706 |                     1.0495 |            0.0384 |                       0.0324 |
| LEAGUE2     | ou25       |        0.7018 |                     0.6778 |            0.0000 |                      -0.0000 |
| BUNDESLIGA2 | 1x2        |        1.0409 |                     1.0225 |            0.0000 |                      -0.0000 |
| BUNDESLIGA2 | ou25       |        0.6790 |                     0.6726 |            0.3042 |                       1.5463 |
| SERIEB      | 1x2        |        1.0869 |                     1.0549 |            0.0000 |                      -0.0000 |
| SERIEB      | ou25       |        0.7019 |                     0.6930 |            0.0949 |                       0.0991 |
| SEGUNDA     | 1x2        |        1.0588 |                     1.0439 |            0.0000 |                      -0.0000 |
| SEGUNDA     | ou25       |        0.6729 |                     0.6582 |            0.0000 |                      -0.0000 |

## Liite: ξ-ruudukko

| sarja       |     xi |    n |   ll_1x2 |   ll_ou |   ll_sum |
|:------------|-------:|-----:|---------:|--------:|---------:|
| LEAGUE1     | 0.0020 | 1656 |   1.0427 |  0.7026 |   1.7453 |
| LEAGUE1     | 0.0030 | 1656 |   1.0412 |  0.7047 |   1.7459 |
| LEAGUE1     | 0.0015 | 1656 |   1.0445 |  0.7016 |   1.7461 |
| LEAGUE1     | 0.0010 | 1656 |   1.0472 |  0.7008 |   1.7480 |
| LEAGUE1     | 0.0040 | 1656 |   1.0413 |  0.7069 |   1.7483 |
| LEAGUE1     | 0.0005 | 1656 |   1.0510 |  0.7001 |   1.7511 |
| LEAGUE2     | 0.0015 | 1656 |   1.0723 |  0.6851 |   1.7574 |
| LEAGUE2     | 0.0010 | 1656 |   1.0730 |  0.6847 |   1.7577 |
| LEAGUE2     | 0.0020 | 1656 |   1.0720 |  0.6859 |   1.7579 |
| LEAGUE2     | 0.0005 | 1656 |   1.0744 |  0.6846 |   1.7590 |
| LEAGUE2     | 0.0030 | 1656 |   1.0724 |  0.6882 |   1.7606 |
| LEAGUE2     | 0.0040 | 1656 |   1.0736 |  0.6909 |   1.7645 |
| BUNDESLIGA2 | 0.0020 |  918 |   1.0519 |  0.6894 |   1.7414 |
| BUNDESLIGA2 | 0.0015 |  918 |   1.0525 |  0.6894 |   1.7419 |
| BUNDESLIGA2 | 0.0030 |  918 |   1.0530 |  0.6907 |   1.7437 |
| BUNDESLIGA2 | 0.0010 |  918 |   1.0540 |  0.6900 |   1.7440 |
| BUNDESLIGA2 | 0.0005 |  918 |   1.0565 |  0.6913 |   1.7478 |
| BUNDESLIGA2 | 0.0040 |  918 |   1.0556 |  0.6927 |   1.7483 |
| SERIEB      | 0.0020 | 1140 |   1.0758 |  0.6997 |   1.7755 |
| SERIEB      | 0.0030 | 1140 |   1.0744 |  0.7014 |   1.7758 |
| SERIEB      | 0.0015 | 1140 |   1.0767 |  0.6992 |   1.7760 |
| SERIEB      | 0.0040 | 1140 |   1.0736 |  0.7033 |   1.7769 |
| SERIEB      | 0.0010 | 1140 |   1.0779 |  0.6992 |   1.7771 |
| SERIEB      | 0.0005 | 1140 |   1.0795 |  0.6998 |   1.7793 |
| SEGUNDA     | 0.0020 | 1386 |   1.0618 |  0.6719 |   1.7338 |
| SEGUNDA     | 0.0015 | 1386 |   1.0622 |  0.6716 |   1.7338 |
| SEGUNDA     | 0.0010 | 1386 |   1.0630 |  0.6715 |   1.7345 |
| SEGUNDA     | 0.0030 | 1386 |   1.0620 |  0.6732 |   1.7352 |
| SEGUNDA     | 0.0005 | 1386 |   1.0644 |  0.6717 |   1.7360 |
| SEGUNDA     | 0.0040 | 1386 |   1.0631 |  0.6749 |   1.7380 |
