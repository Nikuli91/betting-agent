# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 746, joista 136 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 30.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 207 |         300 | -0.86 %   | [-3.16, +0.97] | n kesken |
| markkina          | ou25       |   6 |         300 | +3.31 %   | [-2.40, +7.89] | n kesken |
| Kaunitz           | 1x2        | 196 |         300 | -0.32 %   | [-1.50, +0.84] | n kesken |
| Kaunitz           | ou25       |  10 |         300 | -2.27 %   | [-5.87, +2.61] | n kesken |
| kerroinliikemalli | 1x2        | 183 |         300 | -0.23 %   | [-1.77, +0.99] | n kesken |
| kerroinliikemalli | ou25       |   8 |         300 | +3.74 %   | [-1.23, +6.95] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV        |   ka. kerroin | välittäjät                                                                           |
|:------------------|:-----------|:-------------------|----:|:----------|:---------------|--------------:|:-------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 196 | -0.32 %   | [-1.14, +0.54] |          2.39 | matchbook 90, unibet_se 61, leovegas_se 20, coolbet 18, betfair_ex_eu 7              |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |  10 | -2.27 %   | [-4.86, +1.50] |          1.99 | matchbook 10                                                                         |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |  10 | +5.57 %   | [+2.08, +9.30] |          5.62 | unibet_se 7, leovegas_se 2, matchbook 1                                              |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 183 | -0.23 %   | [-1.28, +0.70] |          3.45 | unibet_se 93, matchbook 49, leovegas_se 28, coolbet 13                               |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |   8 | +3.74 %   | [-0.15, +6.16] |          1.97 | matchbook 4, unibet_se 3, coolbet 1                                                  |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  20 | -0.49 %   | [-5.82, +4.32] |          6.42 | unibet_se 13, matchbook 5, leovegas_se 2                                             |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 207 | -0.86 %   | [-2.49, +0.48] |          3.62 | unibet_se 94, matchbook 64, leovegas_se 32, coolbet 14, betfair_ex_eu 2, nordicbet 1 |
| markkina          | ou25       | signaali (EV ≥ 0)  |   6 | +3.31 %   | [-0.56, +6.69] |          1.96 | unibet_se 3, matchbook 2, coolbet 1                                                  |
