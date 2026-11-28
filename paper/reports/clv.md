# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 397, joista 129 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 11 (portti: ≥ 300,
keskimääräinen CLV > 0 ja 95 %:n alaraja > 0).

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
