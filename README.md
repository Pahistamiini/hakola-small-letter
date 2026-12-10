# Hakola Small Letter v0.1.0

Kevyt työpöytäsovellus käsinkirjoitetun näköisten kirjeiden kirjoittamiseen, muotoiluun ja tulostamiseen/PDF-tallennukseen `pywebview`-ikkunassa.

## Ominaisuudet

- Avautuu suoraan maksimoituna `Hakola Small Letter v0.1.0` -otsikolla
- A4-arkkinäkymä valinnaisella ruudukolla ja reunaviivalla (`Ruudukko`-valintaruutu)
- Päivämäärän lisäys/piilotus oikeaan yläkulmaan (`Päiväys`)
- Allekirjoituksen lisäys/piilotus alareunaan ja muokkaus lennossa (`Allekirjoitus` / `Muokkaa allekirjoitusta`)
- Tekstin tasaus vasemmalle, keskelle ja oikealle (`Vasemmalle`, `Keskitä`, `Oikealle`)
- Tekstitiedostojen avaus ja tallennus (`.txt`) sekä tulostus / PDF-tallennus
- Tab-näppäin lisää neljä välilyöntiä

## Tiedostot

- `kirjevihko.py` – Python-käynnistys ja tiedostodialogit (`pywebview`)
- `letter.html` – Käyttöliittymä, tyylit ja muokkaustoiminnot

## Käynnistys kehityksessä

Varmista, että `pywebview` on asennettuna:

```powershell
pip install pywebview
python kirjevihko.py
