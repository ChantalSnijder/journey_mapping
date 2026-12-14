# Rekentabel: uren en tarieven pre-sale journey mapping

> Interne rekentabel. Niet voor de klant delen zonder akkoord van de projectlead.

## 1. Tarief

| Onderdeel | Waarde | Toelichting |
|---|---|---|
| Tarief per uur | € 149 | Psychologisch tarief net onder € 150. Eén tarief voor alle rollen; per-rol tarieven zijn niet opgegeven. |
| Btw | Exclusief | Bedragen zijn exclusief btw. |

| Optie | Uren | Tarief per uur | Totaal |
|---|---|---|---|
| Optie 1: handmatige journey map | 160 | € 149 | € 23.840 |
| Optie 2a: journey data model | 320 | € 149 | € 47.680 |
| Optie 2b: conversational analytics | 40 | € 149 | € 5.960 |

## 2. Uren handmatige journey map (één journey)

| Stap | Activiteit | Uren | Toelichting |
|---|---|---|---|
| 0 | De basis leggen | 16 | Vast |
| 1 | Bestaande data bekijken | 80 | Vast |
| 2 | Onderzoek uitvoeren | n.v.t. | Situatieafhankelijk, per project inschatten. Niet in de prijs. |
| 3 | Verbind de punten | 24 | Vast |
| 4 | Definieer kansen | 24 | Vast |
| 5 | Ideeën genereren | 16 | Vast |
| 6 | Ideeën uitwerken | n.v.t. | Situatieafhankelijk, per project inschatten. Niet in de prijs. |
| | **Totaal handmatige journey map** | **160 uur × € 149 = € 23.840** | Stap 0 t/m 5, exclusief stap 2 en 6 |

## 3. Uren journey data model

De technische discovery is vast. De overige onderdelen zijn afhankelijk van de bronnen, maar we rekenen met onderstaande inschatting.

| Onderdeel | Uitvoerende rollen | Uren | Toelichting |
|---|---|---|---|
| Technische discovery | Data engineers, technische webanalisten | 40 | Vast |
| Identity layer | Data engineers (bronnen ontsluiten); data engineers of technische webanalisten (ID's en koppelbaarheid) | 80 | Inschatting |
| Event layer | Technische webanalisten (events meten); analytics engineers (ID's koppelen) | 80 | Inschatting |
| Journey layer | CX-analisten (business rules); analytics engineers (rules verwerken in de dataset) | 80 | Inschatting |
| Semantic layer | CX-analisten (definities); analytics engineers (verwerken in de dataset) | 40 | Inschatting |
| | **Totaal journey data model** | **320 uur × € 149 = € 47.680** | |

## 4. Uren conversational analytics

| Onderdeel | Uren | Toelichting |
|---|---|---|
| Inrichten van conversational analytics | 40 | Optie 2b op slide 19. Apart op te nemen naast optie 2a. |
| | **Totaal conversational analytics** | **40 uur × € 149 = € 5.960** | |

## 5. Rollen en taken

Per taak welke rol het uitvoert. Uren per onderdeel staan in hoofdstuk 2 en 3.

| Taak | Laag | Data engineer | Technische webanalist | Analytics engineer | CX-analist |
|---|---|:-:|:-:|:-:|:-:|
| Technische discovery | Discovery | ● | ● | | |
| Bronnen ontsluiten | Identity | ● | | | |
| ID's hebben en koppelbaar maken | Identity | ● | ● | | |
| Alle events meten | Event | | ● | | |
| ID's aan elkaar koppelen | Event | | | ● | |
| Business rules opstellen | Journey | | | | ● |
| Business rules verwerken in de dataset | Journey | | | ● | |
| Definities opzetten | Semantic | | | | ● |
| Definities verwerken in de dataset | Semantic | | | ● | |

Rollen voor de handmatige journey map (stap 0 t/m 5) en conversational analytics zijn nog niet opgegeven. Die vullen we per project in.

## 6. Aannames en open punten

- Stap 2 (onderzoek) en stap 6 (uitwerken) zijn per project. Ze zitten niet in de prijzen van optie 1. Dat moet per project worden ingeschat.
- De uren voor de journey data model-lagen (identity, event, journey, semantic) zijn een inschatting. Ze zijn afhankelijk van de bronnen van de klant.
- Er is één tarief van € 149 gebruikt. Als er per rol een ander tarief geldt, moet de tabel per rol worden uitgesplitst.
- Het gaat om één journey. Bij meerdere journeys wordt de handmatige journey map per journey herhaald. De technische discovery en de journey data model-lagen worden dan niet opnieuw gerekend.

## 7. Best practices voor tarieven en prijzen in dienstverlening

Bron: online zoekresultaten (december 2026). De meeste bronnen zijn blogs en calculators van leveranciers. De cijfers zijn daarom indicatief en niet getoetst aan een benchmarkstudie.

### 7.1 Kernpunten

- **Prijsmodel hangt af van de scope.** Uurtarief past bij onzekere of verkennende werkzaamheden. Vaste prijs past bij afgebakende deliverables. Waarde-gebaseerd past als het resultaat meetbaar en geloofwaardig is. Bronnen: [Toggl, Consulting Pricing Models](https://toggl.com/blog/consulting-pricing-models), [Professional Services Pricing: Hourly, Fixed Fee, or Value-Based?](https://nstarfinance.com/resources/professional-services-pricing-strategy).
- **Begin met een kostenvloer.** Reken eerst de kosten door: loonkosten, niet-declarabele tijd, overhead, risico en winst. Pas daarna de prijs erboven vast op basis van waarde. Bron: [Consulting Pricing Strategy: Value vs Hourly Rates](https://trustedadvisorsnetworkllc.com/how-to-price-your-consulting-services-value-vs-hourly/), [How to Price Consulting Services: A Practical Guide](https://adam-fineberg.com/blog/how-to-price-consulting-services).
- **Hybride is gebruikelijk.** Waarde-gebaseerd voor de kern van een traject, uurtarief voor aanvullend werk. Bron: [Pricing Strategy for Consulting Services](https://dragodimitrov.com/pricing-strategy-consulting-services/).
- **Uren × tarief is geen waardeprijs.** Een uurbedrag vermenigvuldigen met geschatte uren is in feite een uurtarief. Dat maakt het verschil met een echte vaste prijs klein. Bron: [Project-Based Consulting Fees](https://www.teamwork.com/blog/project-based-consulting-fees/).
- **Blended tarief verbergt marge-verlies.** Als de bezetting zwaarder wordt dan gepland, daalt de marge. Vaste tarieven per rol geven meer grip. Bron: [Blended rate: meaning and how to calculate it for consulting](https://usepike.com/glossary/blended-rate).

### 7.2 Formules

Prijs op basis van kosten en gewenste marge:

> Prijs = (geschatte uren × gewogen kostentarief) ÷ (1 − doelmarge)

Voorbeeld uit de bron: 200 uur × €75 kostentarief bij 40% doelmarge = €25.000. Bron: [Blended Hourly Rate Calculator](https://www.optivation.io/resources/tools/blended-hourly-rate-calculator).

Tarief op basis van bezetting:

> Vereist tarief = (jaarkosten + gewenste winst) ÷ (beschikbare uren × bezettingsgraad × realisatie)

Bron: [Consulting Rate Calculator](https://www.todaycalculator.com/calculators/consulting-rate/), [How to Set Consulting Rates That Cover Costs](https://hourcap.com/blog/how-to-set-consulting-rates). Lagere bezetting duwt het vereiste tarief omhoog.

Gewogen gemiddelde voor een blended tarief:

> Blended tarief = Σ(uren per rol × tarief per rol) ÷ totaal uren

### 7.3 Open punten voor het interne tarief

- Vaststellen van de werkelijke kosten per rol (data engineer, analytics engineer, CX-analist, technische webanalist).
- Vaststellen van de planbare bezetting (declarabele uren per jaar, per rol).
- Beslissen of de prijs per optie vast wordt aangeboden, of per uur met een maximum.
- Controleren of €149 per uur past bij de markt voor data- en AI-diensten. De bronnen geven geen specifiek cijfer voor deze markt.

### 7.4 Let op bij de bronnen

- Een onderzoek met cijfers over waarde-prijzen (bijvoorbeeld tarieven van $400 versus $175) is van een consultancy zelf en is gelabeld als benchmark voor 2027. Dat is vreemd gezien de datum en moet dus met voorzichtigheid worden gebruikt. Bron: [How to Set Consulting Fees](https://www.consultingsuccess.com/consulting-fees).
- Een bewering dat waarde-prijzen 30% tot 50% hogere marges geven, wordt niet onderbouwd door een gecite studie.
- Formules over overhead (35%) en 1.100 declarabele uren gelden voor zzp'ers en niet direct voor een team. Bron: [How Much Should a Freelance Consultant Charge?](https://www.blockerry.com/blog-consultant-rates).
