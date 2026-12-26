# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 905, joista 39 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 47.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 292 |         300 | -0.75 %   | [-2.57, +0.83] | n kesken |
| markkina          | ou25       |  12 |         300 | +1.73 %   | [-2.06, +5.91] | n kesken |
| Kaunitz           | 1x2        | 276 |         300 | -0.37 %   | [-1.19, +0.61] | n kesken |
| Kaunitz           | ou25       |  17 |         300 | -2.75 %   | [-5.43, +0.93] | n kesken |
| kerroinliikemalli | 1x2        | 257 |         300 | -0.03 %   | [-1.55, +1.22] | n kesken |
| kerroinliikemalli | ou25       |  12 |         300 | +2.59 %   | [-1.26, +5.56] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV          |   ka. kerroin | välittäjät                                                                            |
|:------------------|:-----------|:-------------------|----:|:----------|:-----------------|--------------:|:--------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | veto (EV ≥ kynnys) |   1 | +21.37 %  | [+21.37, +21.37] |          4.2  | unibet_se 1                                                                           |
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 276 | -0.37 %   | [-1.00, +0.31]   |          2.39 | matchbook 140, unibet_se 74, leovegas_se 28, coolbet 25, betfair_ex_eu 9              |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |  17 | -2.75 %   | [-4.80, -0.09]   |          2    | matchbook 17                                                                          |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |  17 | +6.93 %   | [+3.91, +9.72]   |          5.16 | unibet_se 13, leovegas_se 3, matchbook 1                                              |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 257 | -0.03 %   | [-1.12, +0.96]   |          3.59 | unibet_se 128, matchbook 70, leovegas_se 40, coolbet 18, betfair_ex_eu 1              |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |  12 | +2.59 %   | [-0.33, +4.83]   |          1.98 | matchbook 7, unibet_se 4, coolbet 1                                                   |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  29 | +2.20 %   | [-2.83, +6.47]   |          6.7  | unibet_se 19, matchbook 8, leovegas_se 2                                              |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 292 | -0.75 %   | [-2.21, +0.50]   |          3.77 | unibet_se 132, matchbook 93, leovegas_se 44, coolbet 18, betfair_ex_eu 3, nordicbet 2 |
| markkina          | ou25       | signaali (EV ≥ 0)  |  12 | +1.73 %   | [-1.34, +5.23]   |          1.97 | unibet_se 7, matchbook 4, coolbet 1                                                   |
