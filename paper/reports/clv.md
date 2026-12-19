# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 859, joista 107 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 42.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 254 |         300 | -0.69 %   | [-2.49, +0.76] | n kesken |
| markkina          | ou25       |   9 |         300 | +3.48 %   | [-0.70, +6.44] | n kesken |
| Kaunitz           | 1x2        | 241 |         300 | -0.41 %   | [-1.36, +0.63] | n kesken |
| Kaunitz           | ou25       |  15 |         300 | -2.31 %   | [-5.44, +1.38] | n kesken |
| kerroinliikemalli | 1x2        | 222 |         300 | -0.01 %   | [-1.34, +1.11] | n kesken |
| kerroinliikemalli | ou25       |  11 |         300 | +2.88 %   | [-1.84, +5.75] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV          |   ka. kerroin | välittäjät                                                                            |
|:------------------|:-----------|:-------------------|----:|:----------|:-----------------|--------------:|:--------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | veto (EV ≥ kynnys) |   1 | +21.37 %  | [+21.37, +21.37] |          4.2  | unibet_se 1                                                                           |
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 241 | -0.41 %   | [-1.11, +0.35]   |          2.37 | matchbook 119, unibet_se 68, leovegas_se 24, coolbet 22, betfair_ex_eu 8              |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |  15 | -2.31 %   | [-4.78, +0.56]   |          1.99 | matchbook 15                                                                          |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |  14 | +7.09 %   | [+3.29, +10.19]  |          5.11 | unibet_se 10, leovegas_se 3, matchbook 1                                              |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 222 | -0.01 %   | [-1.01, +0.82]   |          3.57 | unibet_se 111, matchbook 63, leovegas_se 34, coolbet 14                               |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |  11 | +2.88 %   | [-0.42, +5.19]   |          1.97 | matchbook 7, unibet_se 3, coolbet 1                                                   |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  27 | +1.86 %   | [-3.08, +6.41]   |          6.74 | unibet_se 17, matchbook 8, leovegas_se 2                                              |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 254 | -0.69 %   | [-2.06, +0.38]   |          3.72 | unibet_se 113, matchbook 85, leovegas_se 37, coolbet 15, nordicbet 2, betfair_ex_eu 2 |
| markkina          | ou25       | signaali (EV ≥ 0)  |   9 | +3.48 %   | [+0.64, +5.71]   |          1.95 | unibet_se 5, matchbook 3, coolbet 1                                                   |
