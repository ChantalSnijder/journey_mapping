---
name: cx-pre-sale-presentatie
description: Gebruik deze skill bij het maken, uitbreiden of aanpassen van een pre-sale presentatie voor journey mapping, customer experience of het journey data model bij Digital Power. Bevat de vaste opbouw, het design in Digital Power-branding, de tekstregels, het maken van losse visualisaties en de bouwscripts.
---

# CX pre-sale presentatie

Deze skill beschrijft hoe de pre-sale presentaties van Digital Power zijn opgebouwd en vormgegeven. Gebruik hem om een nieuwe presentatie of een nieuwe variant te maken die dezelfde structuur, stijl en werkwijze volgt.

## Bronnen in de repo

- Template en basisdeck: `docs/presentatie/pre-sale-journey-mapping.pptx`. Deze bevat de Digital Power-master en layouts. Het bouwscript verwijdert de oude slides en behoudt de layouts.
- Nieuwe deck: `docs/presentatie/pre-sale-digital-journey-mapping.pptx`.
- Visualisaties: `docs/visualisatie/` (PNG's). Originele HTML-visuals staan naast de PNG's.
- Bronmarkdown: `docs/klantreis-werkwijze.md`.
- Rekentabel (intern): `docs/rekentabel-uren-en-tarieven.md`. Niet voor de klant.
- Scripts en iconen van deze skill: `scripts/` en `assets/icons/` (binnen deze skill-map).

## Opbouw van de presentatie

De standaardopbouw bestaat uit vier hoofdstukken, met een agenda vooraan en een tussenslide per hoofdstuk. In de huidige versie:

1. Titel: "Pre-sale digital journey mapping", met de ondertitel "Van klantreis naar datagedreven optimalisatie".
2. Agenda: vier hoofdstukken, zonder slidenummers.
3. Hoofdstuk 1, klantcase (tussenslide, dan 4 slides): uitdaging, oplossing, resultaat, herkenbaarheid.
4. Hoofdstuk 2, werken in klantreizen (tussenslide, dan slides): funnel versus journey (incl. definities), stappen van een journey, acht stappen van de werkwijze, data verzamelen in twee sporen, het JDM als hub, het voorbeeld van events gekoppeld aan één journey, en "Monitoren, niet documenteren".
5. Hoofdstuk 3, JDM als context en AI als versneller (tussenslide, dan slides): dataset met bronnen, AI ziet de hele reis met een chatvergelijking, handmatig versus JDM.
6. Hoofdstuk 4, plan van aanpak (tussenslide, dan slides): plan in drie fasen, van begeleid naar zelfstandig, de prijsopties, "Waarom nu starten?", en het advies om het JDM stap voor stap uit te breiden.

Een tussenslide gebruikt dezelfde agenda-opmaak als de agenda, met het huidige hoofdstuk groen gemarkeerd. Zet op tussenslides geen subtitel.

## Design

- Layouts uit de template (index in `prs.slide_layouts`):
  - `1` Titel slide - DiP groen: alleen voor de titelslide.
  - `42` Lege slide met titel: alle inhoudsslides. Titel op (0.92, 0.52), subtitel op (0.92, 1.68). De subtitel is de hoofdstuksnaam.
  - `45` Lege slide: alleen voor slides die een volledige afbeelding nodig hebben. Gebruik liever layout 42 met een titel.
- Kleuren: groen `#044318` (accenten en donkere vlakken), accentgroen `#096508`, oranje `#FF7A00` (subkoppen en actieve elementen), lime `#BFFF3F` (accenten op groen), inkt `#11271A` (tekst), muted `#50564F`, grijs `#E6EBE4` (kaarten), grijsgroen `#828C80`, lichtgroen `#D5EBCB`.
- Font: Sansation (in het thema). Titels 36 pt, bij lange titels 28 à 30 pt. Lopende tekst 14 tot 20 pt.
- Componenten:
  - Kaart: afgeronde rechthoek, grijs of groen, met kop van 20 à 24 pt en tekst van 14 à 16 pt.
  - Pill: afgeronde rechthoek (radius 0.5), groen met witte tekst, of omlijnd.
  - Cirkel met cijfer: groene of oranje cirkel met witte cijfers, voor stappen en genummerde punten.
  - Chevrons of stappenrij: grijze vakken met een cirkel met nummer, en oranje voor de actieve stap.
  - Oranje onderkant op een kaart of verticale oranje balk voor citaten of toelichtingen.
- Vrije ruimte: het logo staat rechtsonder (x 11.54 tot 12.42, y 6.33 tot 6.87). Houd inhoud daar uit de buurt. De oranje voetbalk begint op y 7.15. Gebruik een inhoudsgebied van ongeveer x 0.92 tot 12.42 en y 2.3 tot 6.2.

## Tekstregels

- Nederlands. Titels zijn kort en krachtig. Liever een korte kop dan een zin met een punt.
- De subtitel is de naam van het hoofdstuk. Niet de vraag of de ondertitel van het slide.
- Minimale tekst per slide. Gebruik kaarten, pijlen en visuals in plaats van lange alinea's.
- Klantnaam: alleen "Klant K". Geen namen van personen uit de klantorganisatie.
- Uren horen nooit in klantgerichte slides. Uren staan alleen in de interne rekentabel.
- Prijzen: altijd excl. btw, en nooit ronde getallen zoals 24.000. Het bestaande prijsmodel is: optie 1 handmatige journey map, optie 2a journey data model, optie 2b conversational analytics. Gebruik het bedrag dat de rekentabel en het slide samen geven. Pas dat niet zelf aan.
- Voorbeelddata is altijd fictief en wordt zo gelabeld ("Fictief voorbeeld" of "Fictieve dummydata").
- Vendorlogo's (GA4, Mopinion, Expoints, Convert, Clarity) alleen toevoegen na akkoord. Gebruik zolang een naam met een generiek icoon.
- Een vergelijking of definitie past op een slide zonder dat je een extra slide toevoegt. Zet bijvoorbeeld definities in de kaarten van de bestaande slide.

## Visualisaties

- Visuals zijn pure afbeeldingen: witte achtergrond, geen footer, geen logo en geen paginanummer. Render ze op een lege presentatie (`Presentation()`, 13.333 x 7.5 inch), exporteer naar PDF en PNG op 150 dpi, en snij bij tot de inhoud met 40 pixels marge.
- In het deck plaats je de visual in een contentslide met titel (layout 42), met de breedte aangepast aan de hoogte.
- Bij een variant: de bestaande PNG blijft, en de nieuwe variant krijgt een eigen naam, bijvoorbeeld `jdm-hub-callcenter-variant.png`.
- Iconen: `assets/icons/` bevat transparante PNG's van de Digital Power-iconenset. Maak witte achtergronden transparant voordat je ze gebruikt.

## Werkwijze

1. Bouw het deck met `scripts/build_deck.py <uitvoerpad>`. Het script gebruikt de template, verwijdert de oude slides en bouwt alle slides opnieuw op. Pas de tekst daarin aan en bouw opnieuw. Wijzig het deck niet met de hand.
2. Controleer de render: `soffice --headless --convert-to pdf deck.pptx`, daarna `pdftoppm -r 60 -f N -l N -png` voor de gewijzigde slides. Lees het resultaat.
3. Visuals maak je met `scripts/gen_visuals.py` (pas de uitvoerpaden aan). Schrijf de PNG naar `docs/visualisatie/`.
4. Kopieer het deck naar `docs/presentatie/` en lever het op als download.
5. Commit en push alleen als de gebruiker dat vraagt. Gebruik de feature-branch `claude/journey-mapping-init` en nooit `main` of `master`. Voeg in de commit-message geen modelnaam toe. Gebruik de sessielink als trailer.

## Valkuilen

- Subtitels: elk inhoudsslide heeft een subtitel met de hoofdstuksnaam. Een lege subtitel verwijder je met de placeholder, en laat hem niet leeg staan.
- Tekst die te lang is voor een pill: verklein het lettertype, maar verander de tekst niet zonder toestemming.
- Lijnen en nodes in visuals: controleer dat tekst niet over lijnen of andere nodes valt. Gebruik witte achtergrond op labels die op een lijn staan.
- Oude bestanden: de pre-sale deck en de oude visualisaties blijven bestaan. Verwijder ze alleen als de gebruiker erom vraagt.
