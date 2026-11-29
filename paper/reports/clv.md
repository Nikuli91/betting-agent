# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 407, joista 139 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 11.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        |  92 |         300 | -0.53 %   | [-6.08, +1.95] | n kesken |
| markkina          | ou25       |   4 |         300 | +3.06 %   | [-3.47, +7.54] | n kesken |
| Kaunitz           | 1x2        |  88 |         300 | -0.31 %   | [-1.98, +1.91] | n kesken |
| Kaunitz           | ou25       |   1 |         300 | -3.47 %   | [-3.47, -3.47] | n kesken |
| kerroinliikemalli | 1x2        |  78 |         300 | -0.50 %   | [-3.84, +1.02] | n kesken |
| kerroinliikemalli | ou25       |   5 |         300 | +4.07 %   | [-3.47, +7.54] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV         |   ka. kerroin | välittäjät                                                            |
|:------------------|:-----------|:-------------------|----:|:----------|:----------------|--------------:|:----------------------------------------------------------------------|
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  |  88 | -0.31 %   | [-1.44, +1.11]  |          2.41 | matchbook 44, unibet_se 27, leovegas_se 8, coolbet 6, betfair_ex_eu 3 |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |   1 | -3.47 %   | [-3.47, -3.47]  |          2.04 | matchbook 1                                                           |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |   3 | +2.50 %   | [+2.50, +2.50]  |          6.43 | unibet_se 2, matchbook 1                                              |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  |  78 | -0.50 %   | [-2.71, +0.69]  |          3.28 | unibet_se 41, matchbook 21, leovegas_se 11, coolbet 5                 |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |   5 | +4.07 %   | [-3.47, +7.54]  |          1.95 | matchbook 3, unibet_se 1, coolbet 1                                   |
| markkina          | 1x2        | veto (EV ≥ kynnys) |   8 | -5.58 %   | [-17.69, -0.24] |          6.72 | matchbook 4, unibet_se 4                                              |
| markkina          | 1x2        | signaali (EV ≥ 0)  |  92 | -0.53 %   | [-4.13, +1.48]  |          3.35 | unibet_se 45, matchbook 28, leovegas_se 11, coolbet 8                 |
| markkina          | ou25       | signaali (EV ≥ 0)  |   4 | +3.06 %   | [-3.47, +7.54]  |          1.93 | matchbook 2, unibet_se 1, coolbet 1                                   |
