# Kokeilu A3: tilastomalli heikommissa sarjoissa (ennalta kirjattu)

**Kirjattu 2026-12-20 ennen yhtään ajoa.** Ehtoja ei muuteta tulosten nähtyä. Toteutusvirheet saa korjata, mutta
korjaus ja sen vaikutus kirjataan tulostiedostoon, ja alkuperäinen tulos säilytetään (kuten A2:ssa).

## Tausta ja kysymys

Mallit A (vaihe 3) ja A2 eivät tuoneet Pinnaclen kertoimiin mitään lisää pääsarjoissa. Käyttäjä haluaa jatkaa
tilastomallin kehittämistä. Jatkon säännöt (PLAN.md, 20.12.2026): jokainen yritys tuo uutta tietoa, ratkaiseva testi
tehdään datalla, jota malli ei ole nähnyt, yritykset kirjataan ja virhebudjetti pienenee yritys yritykseltä.

**Uusi tieto tässä:** heikommat sarjat, joissa markkina on ohuempi. Kysymys: ennustaako maalipohjainen
Dixon–Coles-malli Pinnaclen kertoimen liikettä aikaisesta sulkeutuvaan näissä sarjoissa?

## Sarjat (5) ja markkinat (2) = 10 paria

| Sarja | football-data | Elo-pooli, taso | The Odds API |
|---|---|---|---|
| League One | E2 | ENG, 3 | soccer_england_league1 |
| League Two | E3 | ENG, 4 | soccer_england_league2 |
| 2. Bundesliga | D2 | GER, 2 | soccer_germany_bundesliga2 |
| Serie B | I2 | ITA, 2 | soccer_italy_serie_b |
| La Liga 2 | SP2 | ESP, 2 | soccer_spain_segunda_division |

Markkinat 1X2 ja yli/alle 2,5. Ligue 2 jää pois, koska The Odds API ei tarjoa sitä. Tarkistettu 20.12.2026: kaikki
viisi sarjaa ovat The Odds APIssa, ja Pinnacle sekä käyttäjän välittäjät tarjoavat niitä.

Kokeilu ajetaan omassa tietokannassa (`BAGENT_LEAGUE_SET=experiment`), jotta paperiajon data, Elo ja API-kiintiö
eivät muutu. Syöttösarjoja (esim. National League) ei ole, joten alempaa tulevat nousijat saavat Elon tasopriorista.

## Malli (ei muutoksia tulosten jälkeen)

- Dixon–Coles maaleista (A2:n muuttuja α = 1, DC-korjaus ρ mukana), Elo-priori τ_early = 10.
- Aikapaino ξ viritetään **sarjakohtaisesti** opetuskausilla 2020–2022 samalla ruudukolla kuin A2:ssa
  (0,0005 … 0,004), mittarina walk-forward-log loss 1X2 + yli/alle.
- xG:tä ei ole näille sarjoille, joten sitä ei käytetä.

## Vaihe 1: validointi (kausi 2023/24)

Sama mittari kuin A2:ssa: w mallissa p ∝ p_A^w · p_aikainen_terävä^(1−w), kohteena katteeton terävä sulkeutuva
todennäköisyys. Pari läpäisee, jos

1. w:n klusteroidun bootstrap-välin (kierroksittain, 2000 toistoa) alaraja > 0,001 (optimoijan toleranssi) **ja**
2. opetuskausilla sovitettu w parantaa validointikauden ristientropiaa (siirto > 0).

**Virhebudjetti:** tästä eteenpäin jokainen yritys saa puolet edellisen budjetista. A3 = 0,025, A4 = 0,0125 jne.
A3:ssa 10 paria → Bonferroni 0,025 / 10 → **99,75 %:n väli**.

## Vaihe 2: kertaluonteinen testi (kaudet 2024/25–2025/26)

Testikausia ei ole käytetty näissä sarjoissa. Testi ajetaan **vain vaiheen 1 läpäisseille pareille** ja vain kerran:

- Malli ja ξ kuten vaiheessa 1. w kiinnitetään sovittamalla kausille 2020–2023.
- Mitataan parannus testikausien ristientropiaan sulkeutuvaa todennäköisyyttä vastaan (aikainen terävä vs. yhdistelmä).
- Läpäisy: parannuksen klusteroidun bootstrap-välin (99,75 %, 2000 toistoa) alaraja > 0.

## Seuraukset

- **0 paria läpäisee vaiheen 1 tai 2:** heikommat sarjat on testattu, eikä niitä viritetä enempää. Seuraava idea
  (ottelutiheys: cup- ja eurooppapelit) kirjataan omana kokeilunaan A4.
- **Pari läpäisee molemmat:** sarja lisätään paperiajoon omalla versiotunnisteella (`paper-a3`). Lisäys ei vaikuta
  30.1.2027 porttiin. API-kiintiö (ilmaistaso 500/kk, nykyinen kulutus noin 420/kk) ei riitä lisäsarjoihin, joten
  ennen lisäystä käyttäjä päättää maksullisesta tasosta tai muiden sarjojen karsimisesta. Oikeaa rahaa ei käytetä
  ennen kuin paperiajossa on positiivinen CLV.

## Tiedoksi (ei läpäisyehto)

Mallin ja terävän aikaisen kertoimen log loss lopputulosta vastaan, Pinnaclen kate sarjoittain ja w lopputulos
kohteena.
