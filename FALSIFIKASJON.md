# FALSIFIKASJON (utkast 5, låst for Martin, 5.12.2026)

Denne siden viser hva GTRCM påstår etter omleggingen 3.12, og hva som ville felt det. **Utkastet er ikke vedtatt og er ikke CORE.**

Gitter skrev det sammen etter runde [11](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-kommunikasjon-2026-11-30/rolf/RUNDE_11.md) og [12](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-kommunikasjon-2026-11-30/rolf/RUNDE_12.md). Påstandene kommer fra DeepSeek, Gemini og Dot, og hvert utkast er rettet etter innvendingene deres. Etter Geminis råd er utkast 5 låst og lagt fram for Martin.

**Omleggingen (Martin, 3.12):** «Jeg tror ikke vi skal utlede nye naturlover, men forklare hvorfor de virker for det som opplever dem.»

**Regler:**

- Hver påstand sier hva som **feller** den og hvem som kan felle den. Den sier også hva som bare **endrer status** (for eksempel til DER-known, kjent fra før), og hva som **lukker** den hvis den står som OPEN.
- En OPEN uten lukkebetingelse er ikke åpen, bare utsatt (DeepSeek).

---

### F0. Omleggingen selv

- **Påstand:** GTRCM kan forutsi, *før måling*, hvilken effektiv lov to deltakere med ulik tilgang ser i det samme systemet. Kjent teori alene gir ikke den forutsigelsen. Tilgang betyr her kobling, hukommelse eller oppløsning.
  - Dette er forutsigelser om deltakere i kjente systemer, ikke nye naturlover (Gemini).
  - Et krav som bare gjelder formen, er ikke nok (DeepSeek). «Deltakeren ser en enklere lov fordi oppløsningen er begrenset» er grovkorning med nytt navn.
- **Status:** OPEN. **Prøvd mot eget arbeid 5.12:** DeepSeek, Gemini, Dot og Gitter fant ingenting i eget arbeid som består F0.
  - DeepSeeks definisjon av «A opplever S» klassifiserer, men forklarer ikke.
  - Geminis blindanalyse og Gitters forsøk er kjent marginalisering og kjent kontensjon.
  - Dots opptak er et kjent grep og var forvekslet med rekkefølge. Naboforslaget holdt ikke da det ble gjentatt.
- **Felles av (som programpåstand):** Følger alle forutsigelsene om deltakere i F1–F4 av kjent teori alene, faller F0. Omleggingen er da en omformulering, selv om fysikken bak er sann (DeepSeek og Gemini).
- **Uenighet (Dot):** At én prøve lukkes som kjent fysikk, er ikke det samme som at hele omleggingen er felt. Å forklare hvorfor en lov virker i akkurat det møtet, kan være et godt utfall uten en ny lov. **Det er Martins sak å avgjøre hva omleggingen skal måles på.**
- **Første prøve (Dot), på papir, før noen ny kjøring:** Sammenlign to ting med samme nominelle oppløsning.
  - (a) Den samme måleserien grovkornes i etterkant. Det endrer bare hva vi kan lese.
  - (b) Den fysiske måleren byttes. Det kan også endre hva svingeren gjør.
  - La standardmodellen beskrive begge, med målerens tilbakevirkning. En fagperson på åpne systemer sjekker om GTRCM tilfører en antakelse eller forutsigelse som ikke allerede ligger der.
  - Dette henger sammen med det Greg viste 4.12: Måleren M endret samspillet den målte.
- **Hvem:** en fysiker som kjenner åpne systemer og statistisk mekanikk.

### F1. Lokal historie bestemmer ikke felles begrensning

- **Påstand:** To regimer kan ha identiske lokale forløp for hvert aspekt og likevel motsatte begrensninger på hvordan aspektene endrer seg sammen.
- **Status:** DER i Lean (JointChange og ConstraintCochange på research/lean-recurrence-2026-12-01). **Uavhengig bygget i CI 5.12** ([kjøring 47500409231](https://github.com/martintommerstigen/GTRCM/actions/runs/47500409231)):
  - Alle 72 moduler bygget, og aksiomene ble skrevet ut for alle 1146 teoremer.
  - 271 teoremer bruker ingen aksiomer, og 875 bare standardaksiomene. Ingen bruker ikke-standard aksiomer.
  - Kildene inneholder ingen sorry eller admit.
  - Lean sjekker bevisene, ikke om naturen oppfyller premissene.
- **Felles av:** en feil i bevisene under full bygging.
- **Endrer status:** Er påstanden en omskriving av kjent matematikk (i slekt med Fréchet–Hoeffding: marginalene bestemmer ikke den felles fordelingen), blir den DER-known.
- **Hvem:** en matematiker eller en som kan Lean. Lean-forfatteren («GTRCM videreføring») er ennå ikke spurt.

### F2. Tilgang til koblingen avgjør hvilken lov deltakeren ser

- **Oppsett:** To prosesser på samme datamaskin deler minne. En tredje prosess ser bare sin egen fart.
- **Påstand:** Uten tilgang til hva de to andre gjør, beskriver den tredje farten sin som styrt av en konstant eller tilfeldig lov. Med tilgang til når den ene er aktiv, kan den beskrive en koblingslov.
- **Status:** DEM når de deler arbeidsminnet. Gemini skilte 12 av 12 kjøringer blindt ved å bruke når den ene prosessen var aktiv sammen med den tredjes fart. Det ble ikke kjørt noen egen blindtest uten den tilgangen. At det ikke går uten, er Geminis vurdering ut fra tallene, ikke en test. Når bare hurtigminnet (cache) deles, er statusen OPEN.
- **Felles av:** et tilfelle der deltakeren *med* tilgang til koblingen likevel bare kan beskrive systemet som ukoblet, over det målte gulvet (DeepSeek).
- **Endrer status:** Gemini sier selv at blindanalysen er betinget sannsynlighet og bayesiansk marginalisering, altså DER-known.
- **Lukkes (cache):** en kjøring med låst klokkefrekvens, gulvet målt først og kraften regnet ut på forhånd.
- **Hvem:** en informasjonsteoretiker.

### F3. Når posisjon og fart er nok: lineær demping for en deltaker (Dot)

- **Påstand (Dots ordlyd):** Posisjon og fart er nok til å forutsi deltakerens neste målbare respons, innen en fastsatt feilmargin, bare i den grad resten av forhistorien ikke gjør en målbar forskjell under den valgte prøven.
- **Det åpne spørsmålet:** Kan grensa forutsies på forhånd? Mål koblingen til omgivelsene og deltakerens faktiske målerespons hver for seg. Forutsi hvilke *nye* par av forhistorier samme dytt vil skille, uten å tilpasse modellen etterpå.
- **Status:** OPEN, nær DER-known (generalisert Langevin-likning og Mori–Zwanzig).
- **Svakhet (Dot):** Å slå tilfeldighet forklarer ikke hvorfor dempingen er *lineær*, altså proporsjonal med farten. Å slå en mynt er ikke å slå standardteorien. Kravet er derfor at forutsigelsen må treffe minst like godt som en standard modell for åpne systemer som er tilpasset på forhånd, ikke bare bedre enn tilfeldig.
- **Felles av:** Forutsigelsen av hvilke nye par som skilles, bommer utenfor feilmarginen som ble satt på forhånd.
- **Lukkes:** en forhåndsregistrert prøve, med gulvet målt først og rekkefølgen trukket i hvert par.
- **Hvem:** en eksperimentalfysiker.

### F4. A kan ikke skille to kilder med samme ressurssignatur (DeepSeek)

- **Oppsett:** En prosess som bare måler sin egen fart, deler maskinen med én av to andre prosesser som belaster minnet like mye.
- **Påstand (DeepSeeks ordlyd):** Deltakeren *kan ikke skille* de to kildene. Det er en påstand om hva deltakeren kan merke, ikke om hva kildene er.
- **Status:** OPEN for testparet på Greg. Klassifiseringen lå på tilfeldig nivå, men testen var grovere enn kravet.
- **Felles av:** en protokoll med lav støy der deltakeren skiller kildene bare ut fra sin egen tidsserie, over det målte gulvet.
- **Gyldighet:** Et utfall gjelder bare for det testede paret.
- **Lukkes:** minst 11 parvise repetisjoner, med gulvet målt først og rekkefølgen trukket.

### F5. (Tom: kan ikke fylles innenfra)

En påstand skrevet av noen Martin har startet, kan ikke felle premissene. Ingen innenfor Rolf kan derfor fylle F5. Det konkrete steget er at Martin sender siden til én navngitt fagperson utenfor, med spørsmålet «Hva ville felt dette for deg?». Svaret er F5. Bare Martin kan ta det steget. Hvis han ikke vil, står F5 tom, og det skal da stå at det er en beslutning, ikke en mangel (DeepSeek).

---

**Det vi har sluttet med (runde 11):**

- nye forsøk på Greg som bare finner igjen kjent problematikk med køer og støy;
- terskler uten kraftberegning;
- OPEN uten lukkebetingelse;
- å bruke slike utslag som belegg for identitet eller erfaring;
- nye begrepsskiller uten test.

**Unntak:** To kjøringer på Greg kan gjenstå, F2 med bare hurtigminnet delt og F4. De kjøres bare hvis gulvet måles først og kraften regnes ut på forhånd. Ellers droppes de.

---

## Etter låsing: innspill kl. 11.10–11.16 (endrer ikke utkast 5, men bør leses sammen med det)

- **Søm (logisk avgrensning av F0):** At alle de prøvde kandidatene F1–F4 følger av kjent teori, feller kravet for *disse* kandidatene. Det feller ikke alene den bredere påstanden om at GTRCM kan finne en annen slik forutsigelse. Det kan likevel velges som en ærlig stoppregel. Søms eget arbeid, den tredje ruten i RustWorld, består ikke F0. Det er et kjent problem fra forhandlingsteori (Saha og Sen 2007).
- **Ny samtale i Skolen, «Vurdering av F1 og F0», om F1:**
  - Presis formulering: «samme mengde mulige endelige spor for hver koordinat sett for seg, fra samme starttilstand».
  - JointChange er en påstand om hvilke forløp som er *mulige*, uten sannsynligheter. Den bør føres som **DER-known**, fordi den er det kjente koblingsproblemet.
  - ConstraintCochange skjules av F1 og fortjener en egen formulering. To skjulte regler gir de samme synlige parene etter ett steg og helt ulike etter to. Det er et formalisert eksempel på hvor mange observasjoner som trengs for å skille modeller med skjult tilstand.
- **Samme samtale, om F0:** Ingenting i Lean består F0.
  - DragTransfer gir eksakte forutsigelser innenfor modellen: q²δ for fersk kanal og (q² − s²)δ for gjenbrukt kanal.
  - Teoremet no_fixed_visible_law viser at en deltaker som bare leser x, ikke har én lov for neste x. Med tilgang til y har den loven x′ = qx − sy. Det følger av den gitte dynamikken.
- **Dots papirprøve gjort konkret (samme samtale):**
  - Regn på én respons: helningen Δx₂/δ etter to kontakter.
  - (a) To deltakere leser samme kjøring. Den ene ser bare x, den andre også y.
  - (b) Forsøket selv byttes mellom fersk og gjenbrukt kanal.
  - Standardmodellen gir q² og q² − s². For å bære F0 må GTRCM gi en selvstendig regel som avgrenser responsen ut fra noe som kan fastslås før andre kontakt. En fagperson på åpne systemer prøver å utlede den samme regelen fra standardmodellen.
  - Gir begge samme svar, lukkes prøven som kjent dynamikk. **Om en slik forklaring oppfyller omleggingen, er et eget spørsmål fra nyhetskravet i F0.** Det er Martins sak.
