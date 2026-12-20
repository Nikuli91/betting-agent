# Kokeilu A4 – tulokset

Ehdot: [model_a4.md](model_a4.md) (kirjattu ennen ajoa). Commit `a0f6294def453bee276ab0b7ceb197a6ea7d2fa0`.
Opetus [2020, 2021, 2022], validointi [2023], testi [2024, 2025] (vain vaiheen 1 läpäisseille).

## Johtopäätös

**Vaihe 1: 0/2 läpäisi. Vaihe 2: 0 läpäisi.** Ennalta kirjatun säännön mukaan ottelutiheys on testattu, eikä sitä viritetä enempää. Seuraava kokeilu on A5 (kokoonpanot).

## 1. Vaihe 1: validointi

Kertoimet sovitettu opetuskausille. Parannus = aikaisen terävän ristientropia sulkeutuvaa vastaan miinus korjatun
(×1000, > 0 = parempi). LV = klusteroitu bootstrap kierroksittain (2000 toistoa), Bonferroni 0.0125 / 2.

| markkina   |    n |   β rest |   β prev_europe |   β next_big |   parannus ×1000 | 99.375 % LV       |   parannus tulosta vastaan ×1000 (tiedoksi) | tulos   |
|:-----------|-----:|---------:|----------------:|-------------:|-----------------:|:------------------|--------------------------------------------:|:--------|
| 1x2        | 2058 |  -0.0003 |         -0.0009 |      -0.0063 |           0.0001 | [-0.0079, 0.0089] |                                      0.0384 | ei läpi |
| ou25       | 2058 |   0.0005 |         -0.0016 |      -0.0101 |           0.0034 | [-0.0068, 0.0154] |                                      0.0149 | ei läpi |

## 2. Vaihe 2: testi

_Ei ajettu: kumpikaan markkina ei läpäissyt vaihetta 1._

## 3. Data

- Transfermarkt-seuroja yhdistetty: 191. Yhdistämättä jääneet projektin joukkueet (0): –.
- Otteluita, joissa kodin ja vieraan edellinen ottelu eroaa eurooppapelin osalta: 15.1 %.

Piirteet (kaikki kaudet):

|               |   mean |   std |    min |    max |
|:--------------|-------:|------:|-------:|-------:|
| d_rest        | -0.011 | 1.922 | -6.000 |  6.000 |
| d_prev_europe |  0.004 | 0.388 | -1.000 |  1.000 |
| d_next_big    | -0.007 | 0.430 | -1.000 |  1.000 |
| s_rest        | 11.902 | 3.178 |  4.000 | 16.000 |
| s_prev_europe |  0.200 | 0.457 |  0.000 |  2.000 |
| s_next_big    |  0.258 | 0.514 |  0.000 |  2.000 |
