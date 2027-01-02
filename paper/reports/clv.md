# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 1049, joista 100 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 51.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 325 |         300 | -1.05 %   | [-2.90, +0.53] | ei läpi  |
| markkina          | ou25       |  12 |         300 | +1.73 %   | [-2.06, +5.91] | n kesken |
| Kaunitz           | 1x2        | 300 |         300 | -0.49 %   | [-1.51, +0.45] | ei läpi  |
| Kaunitz           | ou25       |  18 |         300 | -2.17 %   | [-5.10, +1.68] | n kesken |
| kerroinliikemalli | 1x2        | 282 |         300 | -0.24 %   | [-1.76, +0.98] | n kesken |
| kerroinliikemalli | ou25       |  12 |         300 | +2.59 %   | [-1.26, +5.56] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV          |   ka. kerroin | välittäjät                                                                             |
|:------------------|:-----------|:-------------------|----:|:----------|:-----------------|--------------:|:---------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | veto (EV ≥ kynnys) |   2 | +16.87 %  | [+12.37, +21.37] |          3.87 | unibet_se 1, matchbook 1                                                               |
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 300 | -0.49 %   | [-1.19, +0.19]   |          2.45 | matchbook 159, unibet_se 77, leovegas_se 30, coolbet 25, betfair_ex_eu 9               |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |  18 | -2.17 %   | [-4.45, +0.55]   |          1.99 | matchbook 18                                                                           |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |  18 | +6.50 %   | [+3.42, +9.29]   |          5.17 | unibet_se 14, leovegas_se 3, matchbook 1                                               |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 282 | -0.24 %   | [-1.23, +0.69]   |          3.58 | unibet_se 136, matchbook 81, leovegas_se 46, coolbet 18, betfair_ex_eu 1               |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |  12 | +2.59 %   | [-0.33, +4.83]   |          1.98 | matchbook 7, unibet_se 4, coolbet 1                                                    |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  31 | +1.67 %   | [-2.63, +5.61]   |          6.54 | unibet_se 20, matchbook 8, leovegas_se 3                                               |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 325 | -1.05 %   | [-2.32, +0.17]   |          3.74 | unibet_se 138, matchbook 111, leovegas_se 52, coolbet 19, betfair_ex_eu 3, nordicbet 2 |
| markkina          | ou25       | signaali (EV ≥ 0)  |  12 | +1.73 %   | [-1.34, +5.23]   |          1.97 | unibet_se 7, matchbook 4, coolbet 1                                                    |
