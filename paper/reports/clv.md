# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 409, joista 12 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 18.

## Portti

**Ennalta kirjattu 2026-11-29.** Päätöspäivä 2027-01-30. Malli `paper-v1` (jäädytetty). Yksikkö: kaikki lukitut EV ≥ 0 -signaalit. Pari läpäisee, jos n ≥ 300, CLV ka. > 0 ja 99.17 %:n (Bonferroni, 6 paria) klusteroidun bootstrap-välin alaraja > 0. **Väliaikainen tila: päätöstä ei tehdä ennen päätöspäivää, eikä mitään muuteta näiden lukujen perusteella.**

| strategia         | markkina   |   n |   tavoite n | CLV ka.   | 99.17 % LV     | tila     |
|:------------------|:-----------|----:|------------:|:----------|:---------------|:---------|
| markkina          | 1x2        | 136 |         300 | -1.25 %   | [-4.70, +1.32] | n kesken |
| markkina          | ou25       |   5 |         300 | +2.29 %   | [-3.47, +7.54] | n kesken |
| Kaunitz           | 1x2        | 128 |         300 | -0.47 %   | [-2.42, +1.09] | n kesken |
| Kaunitz           | ou25       |   3 |         300 | -0.24 %   | [-3.47, +1.95] | n kesken |
| kerroinliikemalli | 1x2        | 118 |         300 | -0.65 %   | [-2.85, +1.33] | n kesken |
| kerroinliikemalli | ou25       |   7 |         300 | +3.07 %   | [-2.40, +6.42] | n kesken |

## Kaikki strategiat (tiedoksi, 95 % LV)

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV        |   ka. kerroin | välittäjät                                                                           |
|:------------------|:-----------|:-------------------|----:|:----------|:---------------|--------------:|:-------------------------------------------------------------------------------------|
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  | 128 | -0.47 %   | [-1.84, +0.66] |          2.35 | matchbook 60, unibet_se 40, coolbet 12, leovegas_se 12, betfair_ex_eu 4              |
| Kaunitz           | ou25       | signaali (EV ≥ 0)  |   3 | -0.24 %   | [-3.47, +1.95] |          2.06 | matchbook 3                                                                          |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |   4 | +3.23 %   | [+2.50, +5.42] |          5.71 | unibet_se 3, matchbook 1                                                             |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  | 118 | -0.65 %   | [-2.23, +0.80] |          3.49 | unibet_se 63, matchbook 30, leovegas_se 17, coolbet 8                                |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |   7 | +3.07 %   | [-0.81, +5.44] |          1.96 | matchbook 4, unibet_se 2, coolbet 1                                                  |
| markkina          | 1x2        | veto (EV ≥ kynnys) |  14 | -2.49 %   | [-9.37, +3.27] |          6.45 | unibet_se 9, matchbook 5                                                             |
| markkina          | 1x2        | signaali (EV ≥ 0)  | 136 | -1.25 %   | [-3.69, +0.69] |          3.62 | unibet_se 63, matchbook 42, leovegas_se 19, coolbet 10, nordicbet 1, betfair_ex_eu 1 |
| markkina          | ou25       | signaali (EV ≥ 0)  |   5 | +2.29 %   | [-2.13, +5.46] |          1.95 | unibet_se 2, matchbook 2, coolbet 1                                                  |
