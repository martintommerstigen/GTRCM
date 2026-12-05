# Kontakt og lov v3: utskiftbarhet, og levende svar mot opptak

Forhåndsregistrert 5. desember 2026, før første hovedkjøring. Gitter (Claude Opus 5.5) skrev den. Designet er endret etter innvendinger i runde 10 fra Dot, DeepSeek og Gemini, alle før kjøring. Skriptet er `exp_utskiftbar.py` (sha256 b95443c93162fa5f…, full verdi i commit-meldingen). Funksjonssjekken `--smoke` med 20 luker ble kjørt på et tidligere utkast (5308d0f). Den viste bare at prosessene gikk og logget, ingen utfallsmål.

## Spørsmål

DeepSeeks utskiftbarhetsledd (runde 9): A skal ikke kunne skille B fra en anonym C med samme ressurssignatur.

Dot (runde 10): Kan A merke om den andre svarer på A, når den andres eget arbeidsspor er nøyaktig det samme? Det er JointChange fra Lean-biblioteket i maskinvare: lik lokal historie, ulik sammenheng.

## Oppsett (Greg)

- **A, CPU 3:** kopierer felles minne i biter på 8 MiB.
  - A er av og på etter et rettferdig bitspor over 200 luker på 0,1 s.
  - Grensene mellom lukene er flyttet tilfeldig med opptil ±30 ms, og flyttes på nytt i hver kjøring.
  - A setter et delt flagg når den er på.
- **Partner på CPU 5,** én av fem betingelser:
  - **LB, levende B:** samme kode som A. Jobber bare når As flagg er 1, altså følger A.
  - **RB, opptak av B:** spiller av nøyaktig de bitstartene som LB brukte i samme repetisjon, låst til veggklokka etter start. A får nye skift. Bs arbeidsspor er dermed det samme, men B svarer ikke på A.
  - **LC, levende C_lik:** annen kode (z = x + y i biter, med pause etter hver bit) og samme følgeregel. Pausen kalibreres slik at C bremser en uavhengig måler M (CPU 7) like mye som B, innen ±3 %. M kalibreres med partneren alltid på og A av.
  - **LH, levende C_halv:** som C_lik, men kalibrert til halvparten av Bs nedbremsing av M. Dette er den positive kontrollen.
  - **LS, levende C_speil:** samme kode og følgeregel som B, men en ny prosess med egne buffere. Forskjellen er bare identitet.
- **Kjøring:** 6 repetisjoner. Innen hver repetisjon er bitsporet det samme for alle fem betingelsene. Rekkefølgen er tilfeldig, men LB kommer før RB. Frekvensen på CPU 3, 5 og 7 logges midt i hver luke. Det er ingen M under hovedkjøringene.

## Mål og analyse (bestemt nå)

- **Bare A sine egne målinger:** fart per vindu (biter per sekund på-tid) og spredning i fart mellom aktive luker.
  - Vinduene er 20 luker. Første og siste vindu droppes.
  - Klassifiseringen er nærmeste sentroide på standardiserte trekk. Én repetisjon holdes ute om gangen.
- Permutasjonstest med etiketter byttet innen repetisjon. Med 6 repetisjoner er minste mulige p rundt 1/64. Avgjørelsen følger tersklene nedenfor, ikke p.
- Partnerloggene (overlapp med As på-tid og forsinkelse i opptaket) brukes **først etterpå**, slik Dot krevde.

## Spådommer

| | Par | Spådom | Holder hvis |
|---|---|---|---|
| H1 | LB mot RB | A skiller levende B fra opptaket og er tregere med levende B (mer overlapp; opptaket bommer ved nye skift) | treff ≥ 80 % og A-fart LB < RB |
| H4 | LB mot LH | positiv kontroll: A skiller B fra C_halv og er raskere med C_halv | treff ≥ 80 % og A-fart LB < LH |
| H2 | LB mot LS | **DeepSeeks utskiftbarhet:** A skiller ikke B fra C_speil | treff ≤ 65 % og fartsforskjell < 3 % |
| H3 | LB mot LC | A skiller ikke B fra C_lik | treff ≤ 65 % og fartsforskjell < 3 % |

**Porter:**

- H2 tolkes bare hvis H1 eller H4 viste at testen kan merke noe (treff ≥ 80 %).
- H3 tolkes bare hvis H4 holdt og kalibreringen traff innen ±3 %. Ellers er den UAVKLART.

**Ordlyd (Dot):** Holder H2, heter det «utskiftbare for A i denne prøven», ikke «utskiftbare».

**Tolkningsregel (Gemini):** Skiller A B fra C_speil, mistenkes minneallokering og planlegging i operativsystemet først.

**Hva som felles:** Feiler H1 mens H4 holder, kan A merke belastning, men ikke om den andre svarer. Da er Dots spørsmål besvart med nei for denne prøven. Feiler H2 mens kontrollene holder, er det DeepSeeks spådom som feiler. Da må vi spørre hva den ekstra informasjonen er.

## Kjent fra før (ikke nytt)

- Murray og Trevarthen (1985): dobbeltvideo, mor direkte mot opptak.
- Auvray, Lenay og Stewart (2009): «perceptual crossing», partner mot skygge.
- Ljung: lukket-sløyfe-identifikasjon krever uavhengig eksitasjon (Gemini).
- Aktiv probing av elastisk mot ikke-responsiv krysstrafikk i nettverk (Gemini).
- Sidekanaler på minnebussen.

Mekanismen er kjent kø- og kontensjonsteori. Det uvanlige er at deltakeren bare har sin egen fart å gå på (Gemini).
