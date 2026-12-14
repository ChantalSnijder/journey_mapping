# Rekentabel: uren en tarieven pre-sale journey mapping

> Interne rekentabel. Niet voor de klant delen zonder akkoord van de projectlead.

## 1. Tarief

| Onderdeel | Waarde | Toelichting |
|---|---|---|
| Tarief per uur | € 150 | Eén tarief voor alle rollen. Per-rol tarieven zijn niet opgegeven. |
| Btw | Exclusief | Bedragen zijn exclusief btw. |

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
| | **Totaal handmatige journey map** | **160** | Stap 0 t/m 5, exclusief stap 2 en 6 |

## 3. Uren journey data model

De technische discovery is vast. De overige onderdelen zijn afhankelijk van de bronnen, maar we rekenen met onderstaande inschatting.

| Onderdeel | Uitvoerende rollen | Uren | Toelichting |
|---|---|---|---|
| Technische discovery | Data engineers, technische webanalisten | 40 | Vast |
| Identity layer | Data engineers (bronnen ontsluiten); data engineers of technische webanalisten (ID's en koppelbaarheid) | 80 | Inschatting |
| Event layer | Technische webanalisten (events meten); analytics engineers (ID's koppelen) | 80 | Inschatting |
| Journey layer | CX-analisten (business rules); analytics engineers (rules verwerken in de dataset) | 80 | Inschatting |
| Semantic layer | CX-analisten (definities); analytics engineers (verwerken in de dataset) | 40 | Inschatting |
| | **Totaal journey data model** | **320** | |

## 4. Uren conversational analytics

| Onderdeel | Uren | Toelichting |
|---|---|---|
| Inrichten van conversational analytics | 40 | Staat niet in kolom 2 van slide 19. Apart op te nemen. |

## 5. Prijsberekening

Formule: uren × € 150.

| Kolom op slide 19 | Samenstelling | Uren | Prijs (excl. btw) |
|---|---|---|---|
| Kolom 1 | Handmatige journey map | 160 | € 24.000 |
| Kolom 2 | Handmatige journey map + journey data model | 480 | € 72.000 |
| Apart | Conversational analytics | 40 | € 6.000 |
| | **Totaal alles inclusief conversational analytics** | **520** | **€ 78.000** |

## 6. Aannames en open punten

- Stap 2 (onderzoek) en stap 6 (uitwerken) zijn per project. Ze zitten niet in de prijzen van kolom 1 en 2. Dat moet per project worden ingeschat.
- De uren voor de journey data model-lagen (identity, event, journey, semantic) zijn een inschatting. Ze zijn afhankelijk van de bronnen van de klant.
- Er is één tarief van € 150 gebruikt. Als er per rol een ander tarief geldt, moet de tabel per rol worden uitgesplitst.
- Het gaat om één journey. Bij meerdere journeys wordt de handmatige journey map per journey herhaald. De technische discovery en de journey data model-lagen worden dan niet opnieuw gerekend.
