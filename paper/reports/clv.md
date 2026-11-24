# Paperikauden CLV

CLV = paras kerroin käyttäjän välittäjillä (pörsseissä palkkio vähennetty) · terävä katteeton sulkeutuminen − 1.
Sulkeutuminen football-datasta (Pinnacle → Betfair Exchange → markkinakeskiarvo). LV = bootstrap ottelupäivittäin.
Signaaleja 268, joista 30 odottaa sulkeutumiskerrointa. Arvioituja paperivetoja 10 (portti: ≥ 300,
keskimääräinen CLV > 0 ja 95 %:n alaraja > 0).

| strategia         | markkina   | joukko             |   n | CLV ka.   | 95 % LV        |   ka. kerroin | välittäjät                                                            |
|:------------------|:-----------|:-------------------|----:|:----------|:---------------|--------------:|:----------------------------------------------------------------------|
| Kaunitz           | 1x2        | signaali (EV ≥ 0)  |  79 | -0.71 %   | [-2.06, +0.37] |          2.45 | matchbook 39, unibet_se 27, coolbet 6, leovegas_se 4, betfair_ex_eu 3 |
| kerroinliikemalli | 1x2        | veto (EV ≥ kynnys) |   3 | +2.50 %   | [+2.50, +2.50] |          6.43 | unibet_se 2, matchbook 1                                              |
| kerroinliikemalli | 1x2        | signaali (EV ≥ 0)  |  70 | -0.10 %   | [-2.13, +1.12] |          3.23 | unibet_se 41, matchbook 18, leovegas_se 6, coolbet 5                  |
| kerroinliikemalli | ou25       | signaali (EV ≥ 0)  |   4 | +5.95 %   | [+5.42, +7.54] |          1.93 | matchbook 2, unibet_se 1, coolbet 1                                   |
| markkina          | 1x2        | veto (EV ≥ kynnys) |   7 | -3.03 %   | [-9.08, +1.23] |          6.13 | unibet_se 4, matchbook 3                                              |
| markkina          | 1x2        | signaali (EV ≥ 0)  |  82 | +0.15 %   | [-2.79, +2.05] |          3.32 | unibet_se 45, matchbook 22, coolbet 8, leovegas_se 7                  |
| markkina          | ou25       | signaali (EV ≥ 0)  |   3 | +5.24 %   | [+4.09, +7.54] |          1.9  | unibet_se 1, coolbet 1, matchbook 1                                   |
