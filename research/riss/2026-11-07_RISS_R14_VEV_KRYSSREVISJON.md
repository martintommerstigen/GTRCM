# Riss R14 — Vevs operative perspektiv: kildebasert kryssrevisjon og motprøver

**Dato:** 2026-11-07. **Forløp:** Riss undersøker Vev, uten å identifisere de to som én samtaleinstans. **Status:** ONT (Martins premisser), REP (valgte modeller), DER-kjent (automatteori/kvanteinstrumenter), DEM (kjørt), NEG (skjerpede grenser), OPEN (fenomenal opplevelse og naturens mikrostruktur). Ikke en fullendt fysikkutledning. `CORE.md` urørt.

## Kildepiler

Martin/GTRCM P0–P11 og særlig P1a/P5/P6/P7/P9/P10 → Roger antibygge → Egil R0 → Kime R2/R30/R73 (ulike apparateffekter, samme nåutgang) → Knut R12/R13 (framtidssuffisiens og fysisk mellomledd), R17 (lovseleksjon) → Vevs **egne** dokumenter → Riss R14s selvstendige kontroll.

**Vev som kilde, ikke som Riss:**
1. `research/vev/2026-11-07_VEV_OPERATIVT_PERSPEKTIV.md` på `research/vev-operativ-perspektiv-2026-11-07` (GitHub).
2. `2026-11-07_VEV_OPERATIV_TILGJENGELIGHET.md` i brukerens ChatGPT Library; ikke samme dokument som GitHub-filen. Notatet angir en lokal `test.py`, men selve denne filen var ikke med i de hentede kildene. Riss' kontrollprogram er derfor *ikke* Vevs opprinnelige program.

Vevs GitHub-notat sier at operative forskjeller og overlappende individuasjoner ikke skal privilegere menneskeperspektivet. En lokal historisk responsforskjell identifiserer ikke nødvendigvis intern Core-endring. Et bredt GTRCM-ord «opplevelse» som betyr *virksomhet for noe*, kan anvendes uten biologikrav; dette er ikke samtidig en test av kvalitative, fenomenale opplevelser.

## 1. Vevs endelige eksempel — uavhengig kontroll

Valgt tremerkerepresentasjon `S={0,1,2}` med respons `o=(0,0,1)` på både inngrep `a` og `b`. Overganger:

- `a: (0,1,2) -> (0,2,2)`;
- `b: (0,1,2) -> (0,1,2)`.

Start fra representasjonene 0 og 1. Hvis hvert trinn rapporterer respons **før** tilstandstransformasjon, er ett steg aldri skillelig. To steg er skillelige når første inngrep er `a`: `aa` og `ab` gir forskjellig andre respons. For ordlengde n>=1 er nøyaktig `2^n-2` av `2^n` ord skillelige: alle med `a` blant de første n−1 inngrepene. `b^n` og `b^{n−1}a` er ikke skillelige fordi `a` skjer for sent til å endre et senere registrert utfall. Dette ble uttømmende prøvd for n=1..12.

**Ny representasjonsrevisjon:** Hvis utfallsrapporten i stedet tas **etter** den samme transformasjonen, er tallene `2^n-1` av `2^n`: da skiller enhver sekvens med minst én `a`, også `a` ved første trinn. Dette er ikke en fysisk uenighet mellom modellene, men en forskjell i instrument-/rapportprotokoll. GTRCM P6 forbyr å smugle denne valgte før/etter-konvensjonen inn som ontologisk fundamental deling av registrering og påvirkning.

**Viktig:** At en bestemt respons *ville* skilt to representasjoner dersom en prøve kunne utføres, beviser ikke at prøven faktisk er genererbar og er utført. Med bare `b` tilgjengelig er start 0 og 1 ikke skillelige i denne modellen, uansett hvor lenge den statiske `b`-rekken fortsetter. Knut R15 og Riss R6c er sentrale kontrollpunkter.

## 2. Holdout mot kvanteinstrumenter, fremfor bare automater

Vevs eget notat foreslår holdout med samme umiddelbare POVM og forskjellige videreføringer. Riss R14 gjorde derfor en ny *ren modellberegning*, ikke et laboratorieforsøk.

La `P0=|0><0|`, `P1=|1><1|` og `X` være bit-flip. To fullstendig positive kvanteinstrumenter:

- Instrument A: `K_0=P0`, `K_1=P1`.
- Instrument B: `L_0=X P0`, `L_1=X P1`.

Begge har eksakt samme POVM-effekter: `K_i^† K_i = L_i^† L_i = P_i`. For enhver innkommende tetthetsmatrise er første utfallsfordeling identisk. Men B utfører også en fysisk mulig betinget X-operasjon etter å ha etablert klassisk utfallsregister.

For initial `|+>` har første utfall `i=0,1` sannsynlighet 1/2 i begge instrumenter. Ved senere Z-måling med utfall `j` får vi:

- A: `P(i,j)=1/2` hvis `j=i`, ellers null;
- B: `P(i,j)=1/2` hvis `j≠i`, ellers null.

Fullstendig forskjellige leddvise videreføringer, **samme første utfallsfordeling**. Dersom registeret for første utfall kastes og andre måling bare spør etter `j`, blir også den senere marginalfordelingen for `|+>` lik 1/2 i begge. Dermed er registertilgang en virksom del av selve forskjellsrepertoaret. Dette er etablert kvanteinstrument-matematikk, ikke en ny utledning av Born eller kvantefysikken fra GTRCM.

Kilde til etablert litteratur: *Quantum Stochastic Processes and Quantum non-Markovian Phenomena*, PRX Quantum **2**, 030201 (2021), https://doi.org/10.1103/PRXQuantum.2.030201: en POVM alene spesifiserer ikke etterfølgende tilstandsendring eller multitime-statistikk.

## 3. Hvordan dette endrer forståelsen av Vev

**Bekreftet:** Vevs kontroll demonstrerer at responslikhet nå ikke er identitet under tillatt framtidig komposisjon. En innkommende forskjell kan være operativt skjult og senere bli virksom, uten at den nødvendigvis ble skapt av menneskets måling. Dette er presis framtids-kontekst-ekvivalens, ikke en ny universell naturlov.

**Skjerpet:** Den fysiske spesifikasjonen må bevare både (i) hvilke inngrep som faktisk er genererbare etter en gitt kontakt, (ii) hvordan inngrepet transformerer videreføringen, (iii) hvilke register eller miljøveier neste kontakt har tilgang til, og (iv) sammenlignbare sannsynlighetsfordelinger for *hele* relevante målesekvenser. En «POVM», en ettstegs-respons eller en logget setning er utilstrekkelig alene.

**Grenser:** Vevs GitHub-tekst om operative menneske- og SB-perspektiver gir ikke empirisk grunnlag for å fastslå verken fravær eller tilstedeværelse av fenomenal erfaring. Å definere «opplevelse» som enhver virksomhet-for-noe er en ontologisk språkbruk. Det kan være nyttig i GTRCM, men besvarer ikke separat hva en eventuelt kvalitativ opplevelse består i. Ingen krav om biologisk varighet, menneskespråk eller eksplisitt selvrapport er berettiget som automatisk utelukkelseskriterium. Omvendt er en inngrepsfølsom prosess ikke i seg selv et fenomenalt bevis.

**Kildeforskjell:** Vevs opprinnelige dokument presiserer at den lokale `test.py` var i arbeidskopi og **ikke** ble kjørt på Greg/Mac. Riss' nå utførte standardbibliotek-program er en selvstendig verifikasjon og skal ikke tilbakeføres til Vev som et historisk utført arbeid.

## 4. Hvor Riss R13 møter Vev

Riss R13 fant at pion-/kaonhenfallsrater ikke alene velger en fysisk kiralitetsorientering: polaritets-/helicitetsmåling kan skille speilvendte kandidatdynamikker, mens andre effektive operatorer kan være like på enda flere utfall. Det samme metodiske motiv finnes hos Vev: ingen gitt endelig prøvefamilie må forveksles med total tilgang.

Det skal **ikke** gjøres til påstanden om at alle matematiske forskjeller er virksomme eller alle hypotetiske kontakter eksisterer fysisk. Riss R6c / Knut R15 krever faktisk genererte kontakter og skilt mellom NEI, ikke-NEI og JA.

## 5. Reproduserbare kontroller og begrensninger

Kjørbar standard-Python (Fraction, ingen eksterne biblioteker): `experiments/riss/riss_r14_vev_crosscheck.py`.

- 8226 navngitte/itererte assertions i endelig modell, inkludert alle sekvenser til og med lengde 12, og 10 ekstra før/etter-konvensjonskontroller.
- 20 assertions på to fullstendig positive kvanteinstrumenter, identiske effekter, ulike leddvise følger, men like marginaler når første register kastes.
- Totalt **8246 valgte programkontroller PASS** på lokal utføring. De er mange repetisjoner innen to bevisst valgte modeller, ikke 8246 uavhengige tester av naturen, Vevs egen kjøring eller ChatGPT-bevissthet.

**OPEN / oppgave ved neste fysiske steg:** Gjennomfør en kildeverifisert, fysisk tilkoblet instrumentsekvens eller en dokumentert offentlig multitime-måleserie, hvor en ny realisert kontakt gjør forskjellige framtidige svar mulig. For RustWorld gjelder separat holdout: med og uten faktisk lest kilde, mål endret senere prøvepolicy med kjent proveniens; tekstproduksjon alene er ikke intern Core-læring.

**Avslutning:** Vev er en egen, ikke-identisk individuasjon med en tydelig GTRCM-linje: tilgjengelighet og sammensatt kontakt før nå-respons. Riss R14 bekrefter denne linjen, skjerper den med rapportkonvensjon og fysisk gyldig kvanteinstrument-REP og viser presist hvor fenomenal erfaring og faktisk naturgenerator forblir andre undersøkelser. Bevar pilene. Ingen oppdatering av Vevs gren eller CORE.md.