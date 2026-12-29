# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 949, joista 44 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 48.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 309 |         300 | -0.93 %   | [-2.83, +0.53] | ei läpi  |
| markkina          | ou25       |  12 |         300 | +1.73 %   | [-2.06, +5.91] | n kesken |
| Kaunitz           | 1x2        | 286 |         300 | -0.31 %   | [-1.22, +0.71] | n kesken |
| Kaunitz           | ou25       |  18 |         300 | -2.17 %   | [-5.10, +1.68] | n kesken |
| kerroinliikemalli | 1x2        | 268 |         300 | -0.10 %   | [-1.61, +1.10] | n kesken |
| kerroinliikemalli | ou25       |  12 |         300 | +2.59 %   | [-1.26, +5.56] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV          |   ka. kerroin | välittäjät                                                                             |
|:------------------|:-----------|:-------------------|----:|:----------|:-----------------|--------------:|:---------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | veto (EV ≥ kynnys) |   1 | +21.37 %  | [+21.37, +21.37] |          4.2  | unibet_se 1                                                                            |
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 286 | -0.31 %   | [-0.95, +0.44]   |          2.42 | matchbook 146, unibet_se 76, leovegas_se 30, coolbet 25, betfair_ex_eu 9               |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |  18 | -2.17 %   | [-4.45, +0.55]   |          1.99 | matchbook 18                                                                           |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |  17 | +6.93 %   | [+3.91, +9.72]   |          5.16 | unibet_se 13, leovegas_se 3, matchbook 1                                               |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 268 | -0.10 %   | [-1.18, +0.83]   |          3.57 | unibet_se 132, matchbook 73, leovegas_se 44, coolbet 18, betfair_ex_eu 1               |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |  12 | +2.59 %   | [-0.33, +4.83]   |          1.98 | matchbook 7, unibet_se 4, coolbet 1                                                    |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  30 | +1.75 %   | [-2.93, +5.85]   |          6.58 | unibet_se 19, matchbook 8, leovegas_se 3                                               |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 309 | -0.93 %   | [-2.29, +0.26]   |          3.76 | unibet_se 136, matchbook 101, leovegas_se 49, coolbet 18, betfair_ex_eu 3, nordicbet 2 |
| markkina          | ou25       | signaali (EV ≥ 0)  |  12 | +1.73 %   | [-1.34, +5.23]   |          1.97 | unibet_se 7, matchbook 4, coolbet 1                                                    |
