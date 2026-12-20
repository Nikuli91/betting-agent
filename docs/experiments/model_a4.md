# Kokeilu A4: ottelutiheys (ennalta kirjattu)

**Kirjattu 2026-12-20 ennen yhtään ajoa.** Ehtoja ei muuteta tulosten nähtyä. Toteutusvirheet saa korjata, mutta
korjaus ja sen vaikutus kirjataan tulostiedostoon, ja alkuperäinen tulos säilytetään.

## Kysymys

Hinnoitteleeko markkina ottelutiheyden (lepopäivät, cup- ja eurooppapelit) täysin jo aikaisessa kertoimessa, vai
liikkuuko kerroin sulkeutumiseen mennessä ennustettavasti sen suuntaan? Jos liikkuu, aikaista kerrointa voi korjata
ottelutiheydellä ja saada etua sulkeutuvaan nähden.

Tämä on uutta tietoa: aiemmissa malleissa (A, A2, A3) ei ollut muita kuin sarjaotteluita.

## Data

- **Sarjaottelut:** football-data.co.uk (projektin tietokanta).
- **Cup- ja eurooppapelit:** Transfermarkt-aineisto (dcaribou/transfermarkt-datasets, lisenssi CC0), ladattu
  20.12.2026. Mukaan otetaan kilpailutyypit `domestic_cup`, `international_cup` ja `other` (Eurooppa-liiga,
  Konferenssiliiga, karsinnat, supercupit). Maajoukkueottelut eivät ole mukana.
- **Puutteet:** aineistossa ei ole Englannin liigacupia (EFL Cup) eikä Ranskan cupia (Coupe de France). Kyseisten
  joukkueiden lepopäivät ovat siksi osin liian pitkiä. Aineisto päättyy 6.7.2026.
- **Joukkueiden yhdistäminen:** Transfermarktin seura-id liitetään projektin joukkueeseen sarjaotteluiden avulla
  (sama päivä ja sama lopputulos). Yhdistämättömät seurat raportoidaan.

## Sarjat

Valioliiga, Bundesliiga, La Liga, Serie A, Ligue 1 ja Eredivisie, **yhdessä** (yksi yhteinen malli). Championship
jää pois, koska Transfermarktissa ei ole sen sarjaotteluita yhdistämistä varten eikä sen joukkueilla ole eurooppapelejä.

## Piirteet (jokaiselle ottelulle, koti miinus vieras)

1. Lepopäivät edellisestä ottelusta mistä tahansa kilpailusta, rajattu välille 2–8 päivää.
2. Edellinen ottelu oli eurooppapeli (0/1).
3. Seuraava ottelu 2–4 päivän sisällä on eurooppapeli tai cupottelu (0/1). Kuvaa kierrätystä ennen tärkeää peliä.
   Otteluohjelma tunnetaan etukäteen, mutta cupottelun tarkka päivä voi varmistua vasta arvonnan jälkeen.

## Malli

Aikainen terävä katteeton todennäköisyys korjataan log-asteikolla:

- **1X2:** z_koti = log p_koti + β·x, z_tasapeli = log p_tasapeli, z_vieras = log p_vieras − β·x, sitten softmax.
  x = kolme yllä olevaa erotuspiirrettä, β = 3 kerrointa.
- **Yli/alle 2,5:** z_yli = log p_yli + γ·s, z_alle = log p_alle. s = samat kolme piirrettä summana (koti + vieras),
  γ = 3 kerrointa.

β ja γ sovitetaan suurimman uskottavuuden menetelmällä niin, että kohteena on katteeton terävä sulkeutuva
todennäköisyys.

## Vaihe 1: validointi (2023/24)

β ja γ sovitetaan opetuskausille 2020–2022. Validointikaudella mitataan parannus ristientropiaan sulkeutuvaa
todennäköisyyttä vastaan (aikainen terävä vs. korjattu aikainen), ×1000.

**Virhebudjetti:** A4 saa 0,0125 (puolet A3:sta). Testattavia pareja on 2 (1X2 ja yli/alle), joten Bonferroni
0,0125 / 2 → **99,375 %:n väli**. Läpäisy: klusteroidun bootstrap-välin (kierroksittain, 2000 toistoa) alaraja > 0.

## Vaihe 2: testi (2024/25–2025/26), vain läpäisseille, kerran

Kertoimet sovitetaan kausille 2020–2023 ja kiinnitetään. Sama mittari ja sama väli. **Huomio:** näitä testikausia
käytettiin näissä sarjoissa jo vaiheessa 4 eri malleilla. Testi ei siksi ole täysin koskematon. Lopullinen todiste
on paperiajo.

## Seuraukset

- **0 läpäisyä vaiheessa 1 tai 2:** ottelutiheys on testattu, eikä sitä viritetä enempää. Seuraava idea on A5
  (kokoonpanot), virhebudjetti 0,00625.
- **Läpäisy molemmissa:** korjaus lisätään paperiajoon versiolla `paper-a4`. Tämä vaatii ensin reaaliaikaisen
  lähteen cup- ja eurooppapeleille, koska Transfermarkt-aineisto päättyy 6.7.2026. Ehdokas: The Odds APIn
  tapahtumalistat, jotka eivät kuluta kiintiötä. Lisäys ei vaikuta 30.1.2027 porttiin. Oikeaa rahaa ei käytetä
  ennen kuin paperiajossa on positiivinen CLV.

## Tiedoksi (ei läpäisyehto)

Sovitetut kertoimet ja niiden välit, sekä parannus lopputulosta vastaan.
