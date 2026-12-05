# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 579, joista 147 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 18.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 147 |         300 | -1.04 %   | [-3.79, +1.38] | n kesken |
| markkina          | ou25       |   5 |         300 | +2.29 %   | [-3.47, +7.54] | n kesken |
| Kaunitz           | 1x2        | 139 |         300 | -0.37 %   | [-2.29, +1.09] | n kesken |
| Kaunitz           | ou25       |   4 |         300 | +1.00 %   | [-3.47, +4.01] | n kesken |
| kerroinliikemalli | 1x2        | 130 |         300 | -0.48 %   | [-2.33, +1.30] | n kesken |
| kerroinliikemalli | ou25       |   7 |         300 | +3.07 %   | [-2.40, +6.42] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV        |   ka. kerroin | välittäjät                                                                           |
|:------------------|:-----------|:-------------------|----:|:----------|:---------------|--------------:|:-------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 139 | -0.37 %   | [-1.66, +0.68] |          2.38 | matchbook 65, unibet_se 45, coolbet 13, leovegas_se 12, betfair_ex_eu 4              |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |   4 | +1.00 %   | [-2.11, +3.73] |          2.03 | matchbook 4                                                                          |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |   4 | +3.23 %   | [+2.50, +5.42] |          5.71 | unibet_se 3, matchbook 1                                                             |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 130 | -0.48 %   | [-1.91, +0.91] |          3.46 | unibet_se 70, matchbook 32, leovegas_se 17, coolbet 11                               |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |   7 | +3.07 %   | [-0.81, +5.44] |          1.96 | matchbook 4, unibet_se 2, coolbet 1                                                  |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  14 | -2.49 %   | [-9.37, +3.27] |          6.45 | unibet_se 9, matchbook 5                                                             |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 147 | -1.04 %   | [-3.21, +0.86] |          3.57 | unibet_se 70, matchbook 44, leovegas_se 19, coolbet 12, nordicbet 1, betfair_ex_eu 1 |
| markkina          | ou25       | signaali (EV ≥ 0)  |   5 | +2.29 %   | [-2.13, +5.46] |          1.95 | unibet_se 2, matchbook 2, coolbet 1                                                  |
