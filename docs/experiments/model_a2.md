# Kokeilu: malli A2 (ennalta kirjattu 2026-11-29)

Käyttäjä hyväksyi 29.11.2026 aikarajatun kokeilun: tuoko jalostettu tilastomalli markkinan rinnalle mitään.
Tämä tiedosto on kirjattu ennen yhdenkään A2-tuloksen ajamista. Ehtoja ei muuteta tulosten perusteella.

## Malli

A2 = vaiheen 3 Dixon–Coles (aikapainotus ξ, Elo-prior) seuraavin muutoksin:

1. **Maalien ja xG:n yhdistelmä.** Kohde on y = α · maalit + (1 − α) · xG (pseudo-Poisson; ρ = 0, kun α < 1).
   α = 1 on vaiheen 3 maalimalli. xG:tä on EPL:lle, Bundesliigalle, La Ligalle, Serie A:lle ja Ligue 1:lle
   (Understat/Kaggle 2015/16–2023/24). Championshipissä ja Eredivisiessä xG:tä ei ole, joten niissä α = 1.
2. **Kaikki seitsemän sarjaa** arvioidaan erikseen (heikommat markkinat: Championship, Eredivisie).

Ei mukana: lepopäivät ja ottelutiheys. football-data.co.uk sisältää vain sarjaottelut, ei cup- eikä
eurooppalaisia otteluita, joten lepopäivät olisivat väärin juuri niille joukkueille, joilla niillä on väliä.
Kokoonpanot ja poissaolot (malli C) eivät ole mukana (käyttäjän päätös 29.11.2026).

## Jako ja viritys

- Opetus 2020/21–2022/23, validointi 2023/24. Testikaudet 2024–2025 eivät ole mukana (jo kerran käytetty).
- Hyperparametrit (α, ξ) valitaan opetuskausien walk-forward-log lossilla (1X2 + yli/alle), xG-sarjoille
  yhteisesti ja muille sarjoille erikseen. τ_early = 10 (vaihe 3). Validointikautta ei käytetä valintaan.

## Ensisijainen mittari

Poolipaino w mallissa p ∝ p_A2^w · p_aikainen_terävä^(1−w), **kohde = katteeton terävä sulkeutuva
todennäköisyys** (vaiheen 3 sovitus 2). Se mittaa, ennustaako malli markkinan liikettä. Agentin mahdollinen etu
syntyy juuri siitä.

## Läpäisyehto (sarja × markkina, 7 × 2 = 14 paria)

Pari läpäisee, jos **molemmat** pätevät:
1. Validointikauden w:n klusteroidun bootstrap-välin (kierroksittain, 1 − 0,05/14 ≈ 99,64 %) alaraja > 0.
2. Opetuskausilla sovitettu w parantaa validointikauden ristientropiaa (otoksen ulkopuolinen siirto > 0).

## Seuraukset

- **Jos yksikään pari ei läpäise:** kokeilu lopetetaan. Tilastomallia ei viritetä enempää, ja tulos kirjataan PLAN.md:hen.
- **Jos jokin pari läpäisee:** A2 lisätään paperiajoon neljänneksi strategiaksi omalla versiotunnisteella vain
  läpäisseillä pareilla. Se ei vaikuta paperikauden porttiin (`paper-v1`, päätös 30.1.2027). A2:n todellinen
  testi on sen oma paperiotos.

Aikaraja: tämän kokeilun toteutus ja ajo, enintään kaksi istuntoa.
