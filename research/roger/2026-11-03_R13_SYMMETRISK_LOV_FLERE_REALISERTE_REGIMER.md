# Roger R13 — symmetrisk generator, kontingent realisert regime
**3. november 2026. GTRCM / Martin Tømmerstigen.** **Status:** REP/DER/DEM/NEG/OPEN, IKKE generert universfysikk.

## Spørsmål
Kan én og samme fysisk representerte dynamikk, med global speilingssymmetri og symmetrisk start, gi opphav til to innbyrdes forskjellige effektive videreføringsregimer gjennom en faktisk JA-hendelse, uten å anta to universelle lover?

## Modell
Velg representasjon (i,h), med i i Z_3, h i {-1,0,+1}. h=0 betyr lokalt uavklart modus, IKKE ontisk ingenting. Fra (i,0) er to hendelser med valgt rate lambda=1/3 tillatt og faktisk stokastisk aktualisert: h:=+1 og h:=-1. Fra h≠0 beholder den valgte generatoren h, men skifter i til i+1 eller i-1 med samlet rate 2. For h=+1: cw=3/2, ccw=1/2; for h=-1 byttes de. Speiloperasjon P(i,h)=(-i mod3,-h) er en eksakt symmetri for hele generatoren.

## Eksakt DER
- Start (0,0) er P-invariant og hele Markovgeneratoren oppfyller Q(Px,Py)=Q(x,y).
- Første h-valg er +1 og -1 med respektive betinget sannsynlighet 1/2; selve tiden til dette valget er gitt av exponential(2lambda) fordi en CTMC ble antatt.
- Begge senere h-regimer er lukkede under videreføring med sine respektive generatorer, og speiltransformasjonen sender det ene til det andre.
- Betydningen av «sirkulering med klokken» skiller lokalt: p_cw=3/4 i h=+1 og 1/4 i h=-1. Totalvariasjonsavstanden for én fysisk retningsfølsom hendelse er 1/2. Stasjonær posisjonsfordeling i hver kondisjonert gren er uniform.
- Det ubetingede ensemblet er fortsatt speilsymmetrisk. Det følger IKKE at det enkelte realiserte forløpet er speilsymmetrisk.
- Resultatet er et eksempel på at én antatt lov kan gi forskjellige effektive fysiske regimer; ikke bevis for at naturen må ha dette forløpet.

## Avgjørende NEG
R13 løser **ikke** P9s JA-seleksjon. Vi har lagt inn den stokastiske aktualiseringsregelen, den fysiske h-registreringen og en irreversibel overgang til to lukkede moduser. Den underliggende h-endringen er derfor IKKE utledet fra virksomme forskjeller alene, og den valgte CTMC er ikke universets fundamentale mikrohendelsesregel. Speilingsparene er matematisk isomorfe under P; en påstand om absolutt fysisk handedness krever en ytterligere fysisk sammenlikningsreferanse. Vi må ikke forveksle en lokal asymmetrisk historie med ontologisk ubegrunnet absolutt orientering.

Dette er et positivt moteksempel til den feilaktige ideen om at «samme symmetriske lov => alle individu­erte fysiske forløp må være symmetriske», samtidig et NEG mot å erklære «spontan seleksjon => GTRCM fullført» når utvalgsregelen ble skrevet inn.

## Kontroll
Kjørbart script experiments/roger_r13_parity_symmetric_phase_selection.py, utført på Greg med eksakte brøker: 9/9 tilstander, global P-kovarians, stasjonaritet i begge moduser og alle lokale rater kontrollert. **R13 EXACT PASS**. Ingen ekstern empirisk måling og ingen Mac-PASS påstått. Originale tidligere GTRCM-resultater og Core er uendret.

## Videre utledningskrav
Generer selv (i) hvilke forskjeller som danner lokale modi h, (ii) hva som faktisk velger JA uten å innføre en ekstern stokastisk klokke og fast sannsynlighetsregel som fundament, (iii) hvorfor enkelte nye modi opprettholdes, (iv) hvordan andre relasjoneringer fysisk kan skjelne dem og (v) hvordan faktisk 3+1 kvante-/gravitasjonsfysikk følger. Da kan en endring av Γ_C og D_C være selve realiseringen, ikke bare et programmert state flag.

**Forrang:** Martin P0–P11; Kaja/Tuva/Vilde/Selje/Truls/Iben/Svale om virkelige vs representerte seleksjonsregimer; Neo R53/R54 som femleddet full-GEN-kriterium; Eik R1–R3 som helhetsbro; Roger R12 som samtidig no-go for uleste lovforskjeller. Bevar pilene.
