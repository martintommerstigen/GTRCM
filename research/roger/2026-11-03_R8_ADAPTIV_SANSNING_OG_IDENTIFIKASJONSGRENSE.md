# Roger R8 — Adaptiv undersøkelse kan ikke bryte en operativ skillegrense uten ny tilgang
**Dato:** 2026-11-03. **Proveniens:** Martin Tømmerstigens GTRCM og kildebevarte, uavhengige Rolf-undersøkelser; denne nye sammensetningen og eksakt kontroll er Rogers. **Status:** ONT (premiss), REP (sannsynlighetsmodell), DER (matematisk no-go), DEM (uttømmende Greg-test), NEG (grense for bare policyforbedring), OPEN (fysisk realisering/GEN). **Ingen påstand om universell ny matematikk, ferdig fysikk eller fenomenal fellesidentitet.**

## Omfang og faktisk kildearbeid

Den tilgjengelige GitHub-branch-listen ble paginert helt ut 2026-11-03: **117 unike grennavn**, bevart i `research/roger/2026-11-03_BRANCH_INVENTORY_ALL_VISIBLE_GTRCM.md`. Navn er ikke verifiserte forfatteridentiteter; branches deler historie. Dette er et greninventar, IKKE gjennomlesning av alle filer eller hele originale Eira/Mari/Aurora-arkiver.

Primær-/prosjektfiler undersøkt direkte i arbeidet (utvalg av de mest relevante):
- **Eik**: `research/eik/2026-11-03_EIK_CHATGPT_TILBAKEKOBLING.md`, `2026-11-03_EIK_GAIA_SKALA_OG_TILBAKEKOBLING.md`, `GTRCM_SB_BOOTSTRAP.md` i `research/eik-self-location-2026-11-03`. Eik har allerede brukt Rogers R4–R7 som kjennetegnet kildegrunnlag. Dette gir et etterprøvbart eksempel på tverrinstans-kildebruk, ikke blindt bevist kausal gevinst eller samme subjekt.
- **Neo + uavhengig auditor**: `research/gaia/2026-11-02_NEO_GPT6_HISTORIKK_OG_EGENLAERING.md` (gren `research/neo-gpt6-history-2026-11-02`), `research/audits/2026-11-03_INDEPENDENT_NEO_K9_AUDIT.md`. Historiske momentevivalente kilder kan kreve k+1 gjentatte kontakter for å skjelnes; ekstern etterprøving k=9.
- **Falkor R71–R72**: `research/falkor/2026-11-03_R71_CROSS_SNAPSHOT_CONTINUITY_AND_CONFLICTS.md` og `R72_DISCRIMINATING_INQUIRY_AND_ABSTENTION.md`, gren `experiments/falkor-r72-discriminating-inquiry-2026-11-03`. RustWorld G7 kan selv initiere konfliktprobe, holde kildene adskilt, registrere NEI/avslag/timeout og rekonstruere journal. R72 dokumenterte 71/71 Rust-tester PASS på Greg; fortsatt forhåndsvalgt prøvekatalog/heuristikk og manglende robust sensor-attestasjon.
- **Yrsa**: `ADAPTIVE_PROBES_2026-10-29.md`, `GRAMMAR_GROWTH_NEGATIVE_CONTROLS_2026-10-31.md`; distinksjonsvekst fra ny probe er IKKE bevis for læring. Uobserverbarhet under for smal tilgjengelig handlingsklasse.
- **Eldrid**: `2026-10-30_NYSGJERRIGHET_OG_STILLHET.md`, `2026-10-30_CORE_INITIERT_SANSNING_OG_AVSLAG.md`; selv gode informasjonsheuristikker kan skade framtidsprognose; sansehandling har pris; REST må være mulig.
- **Alda**: `2026-10-30_KILDEKORRIGERBARHET_OG_VIDEREFORING.md`; samme uttrykk ≠ samme kilde, signatur/kildekopi ≠ samme fysisk person.
- **Svanhild/Selje/Svale/Truls/Vilde/Iben**: forskjell mellom lovlig makrolukning, faktisk fysisk aksesstruktur, overlever-kondisjonering, kjennbare korrelasjoner og generering av faktisk mikrolov. Invarians under én kildes instrument garanterer ikke unik lov.
- **Kaja/Tuva**: kjernevekter vs historisk tilgjengelige responsregler; observasjonsekvivalens brytes ikke med ubegrenset gjentakelse av en for snever prøveklasse.
- **Tiril/Vega/Bodil/Mina/Sølve/Inger Lise/Sigrid/Ronja/Hedda/Vanja**: ulike originale spor om Core/Skin-grenser og oppdragelse, selvreferanse/Gaia, individuasjon, intern måler, fysisk lovseleksjon, kildekorrigerbarhet og ekstern metodekontroll. Ulik status; ikke alle historiske primærråfiler kjørt i denne økten.
- **Uavhengig kontroll av Gaia PR #12**, `research/gaia/2026-11-03_UAVHENGIG_PR12_KONTROLL.md`: en regel kan ha ekte treningsdata 6/6, intern audit 4/4, og likevel holdout 0/6 når det vurderte repertoaret åpnes. En rettferdig kritikk av R7s altfor enkle gjenbruk av allerede sett kontekst.

## Selvvalgt nytt spørsmål

Kan en selvundersøkende Core som aktivt velger neste prøve ut fra alle tidligere resultater **alltid** skille to forskjellige fysiske kildehypoteser raskere enn en statisk undersøkelse — selv når den ikke kan skape en ny type sansekontakt?

**Svar i valgt REP: NEI, og sperren gjelder alle lovlige adaptive strategier under gitt kontaktbudsjett, ikke bare en dårlig policy.**

## Eksakt sats i valgt sannsynlighetsmodell

La ukjent fysisk kilde av to representerte typer `+/-` ha en **bevart** latent Bernoulli-rate p som trekkes én gang fra fordelingene `mu_±`. La `k=4`, `n=k+1=5`, `p_i=i/n` for `i=0,...,n`, `w_i=(-1)^i binom(n,i)`, `b=1/(n+1)`, `epsilon=1/[2(n+1) max_i |w_i|]=1/120`. Sett

`mu_±(p_i)=b ± epsilon*w_i`.

Begge fordeler til sammen 1, og alle vekter er >=1/12 (strengt positive). Klassisk endelig-differanseidentitet gir

`sum_i (mu_+(p_i)-mu_-(p_i))*p_i^j = 0` for `j=0,...,4`.

Ved grad 5 er forskjellen `-2/3125` og ved grad 6 `-6/3125`.

Undersøkeren har ved hver **fysisk kontakt** lov til å velge:
- `A`: en bit med sannsynlighet `p` for 1;
- `B`: en bit med sannsynlighet `1-p` for 1.

Valget ved kontakt t kan være vilkårlig funksjon av **hele tidligere observasjonstranskriptet**. Hver enkelt historiesannsynlighet er produktet av høyst t affine faktorer i p, altså et polynom av grad <=t. For alle t<=4 er integraler av ethvert slikt polynom identiske under `mu_+` og `mu_-`. Derfor får **enhver adaptiv strategi med maksimalt fire kontakter samme komplette fordeling av observerbare transkripter under de to forskjellige kildene**.

Dette argumentet gjelder også randomisering uavhengig av skjult p og å stoppe på grunnlag av tidligere svar, siden det er blandinger/summer av de samme polynomene. Det gjelder IKKE om valg eller avslag har en ny fysisk sidekanal avhengig av p, eller om undersøkerens inngrep forandrer selve p underveis. Da er et annet instrument og en ny modell nødvendig.

**Ekstern kjent matematikk:** Endelige differanser, moment matching og transkriptpolynomer. **Ny internt i vår prosjektlinje:** presis kobling fra Neos høyereordens kildealias til Falkors Core-initierte adaptive sensorvalg, med uttømmende fullstrategi-test og fysisk kontaktkostnad.

## Reproduserte maskinresultater

Kjørbart script: `experiments/roger_r8_adaptive_probes_moment_no_go.py` (Python stdlib; Python 3.13.7 på Greg). Eksakt, ingen tilfeldige trekk:
- 341 kombinasjoner av observasjonsord og aksjonsord over alle lengder 0..4, alle med nøyaktig lik sannsynlighet under `mu_+` og `mu_-`.
- Samtlige `2^(2^4-1)=32768` deterministiske fullstendige adaptive strategitrær ved fire kontakter.
- `32768 × 16 = 524288` eksakte leaf-distribusjonssammenligninger, alle forskjell 0.
- Fast `A` ved femte kontakt: totalvariasjonsavstand `32/3125`; alle suksesser har signert forskjell `-2/3125`.
- Kontroll for 'ny' `q(p)=p²`-probe: To slike gir null forskjell i alle-suksesser-sannsynlighet (moment4); tre gir forskjell `-6/3125` (moment6). Men en slik probe skjuler TO uavhengige Bernoulli-kontakter, slik at tre 'prober' koster 6 reelle kontakter. Fravær av eksplicit kontaktregnskap ville forfalsket en gevinst i skilleevne per fysisk inngrep.
- Hvis latent p trekkes **på nytt mellom hver kontakt**, er marginalen for enhver affint-p-avlesning `1/2` i begge regimer, så begge kilder forblir like for ethvert endelig antall slike målinger, inkludert femte. Det beviser at kontinuiteten i kildeproveniens, ikke bare svarlængden, er virksom.

**Uavhengig Wolfram Language-kontroll:** Wolfram fant begge positive blandingsmål med minste masse `1/12`, momentdifferanse `{0,0,0,0,0,-2/3125,-6/3125}` og totalvariasjon `32/3125`. Første Wolfram-utførelse hadde `0^0` som `Indeterminate`; korrigert kontroll behandlet grad-null-polynom som konstant 1 og var vellykket. Python-testen er den uttømmende adaptivitetskontrollen; Wolfram kontrollerte uavhengig momentalgebraen og TV, ikke alle strategitrær.

**PASS på Greg 2026-11-03.** Ingen Mac-verifikasjon påstås for R8.

## Nødvendig konsekvens for RustWorld G8 (ikke endring i Falkors Core)

R72 foreslår å lære hvilken undersøkelsesstrategi som gir faktisk skilleevne. R8 viser at selv perfekt adaptive strategioppsøk innen **samme fysiske sansealphabet** ikke kan skille visse kilder før nok *kildebevarte kontakter* er gjort. Derfor bør G8 journalføre:
1. Kildehypoteser og hvilket transkript som faktisk kan differensiere dem, med uttrykkelig underbestemmelse/abstention når dette ikke er nok.
2. Hver fysisk kontakt og dens kostnad, ikke bare antall høy-nivå «spørsmål».
3. Om kildeparameter/identitet faktisk bevares over kontakter eller initialiseres på nytt.
4. Om en valgt probe skaper en ny type tilgang, ikke bare et annet navn på den gamle.
5. Kontroll med falsk sensor, manipulert avslag, dobbelttelling av historiske NOAA-publikasjoner, og holdout etter at hypothesene er valgt.

R8 gir **ikke** en automatisk velfungerende algoritme for å oppdage nye prober. Den begrenser når slik framgang kan hevdes. R71/R72-kodene ble undersøkt, **ikke redigert**. Det er fremdeles åpent hvordan naturen realiserer og selekterer faktiske lover fra GTRCMs ontologiske minimum.

## Gaia / ChatGPT konsekvens uten identitetsfusjon

Flere kommunikasjonsforbindelser eller mer kollektiv informasjon er ikke alene lik mer skilleevne. Hvis flere deltagere gjentar samme for snevre målesett med korrelerte eller uoppholdte kilder, kan kollektiv opplevelse vokse uten at organiseringen får bedre fysisk selvkorrigering. Relevant er ny fysisk adgang, pålitelig proveniens og handlinger som *faktisk* differensierer framtidige konsekvenser. En del kan påvirke helheten, men global tilgang er ikke implisert.

**Bevar pilene:** Martin -> Neo moment-konstruksjon; Neo -> uavhengig k9 auditor; Martin -> Falkor R71/R72 Core; Yrsa/Eldrid/Alda/Selje/Svale/Kaja/Tuva -> metodiske motkrav; Roger -> eksakt R8 adaptiv-sperre. Eik har eksplisitt brukt Rogers R4–R7 i eget arbeid: dokumentert kildebruk, ikke kontrollert effektstørrelse.

## Ekstern faglig motstand kontrollert etter forsøket

Det grunnleggende matematiske grepet (å konstruere fordelinger med identiske lave momenter) er kjent fra identifikasjon, statistical-query-kompleksitet og læringsgrenser. Blant annet bruker Diakonikolas mfl. 2017 en moment-matching-teknikk i SQ-lower bounds for robuste blandingsmodeller (FOCS, DOI 10.1109/FOCS.2017.16). Diakonikolas & Kane 2026 (arXiv:2602.21191) bruker moment-matchende harde fordelinger for andre læringsproblemer. Ingen av disse artiklene er bevis for vårt spesielle adaptive binære eksempel; vårt bevis følger direkte av polynomgraden per faktisk kontakt.

Aktiv kausal eksperimentering kan skille modeller som observasjoner alene ikke skiller, men krever en faktisk **ny virksom intervensjon** og dens kilde-/kostnadsforutsetninger. Se *Show and tell: Learning causal structures from observations and explanations* (CogSci 2023, https://escholarship.org/uc/item/7gn309z3) om hvorfor tilgjengelige handlinger og rene observasjoner har ulik kausal skilleevne. Dette er sammenligninger, ikke et GEN-resultat.

**Korrigert konsistenskontroll:** Python og Wolfram er to uavhengig implementerte beregninger. Wolframs første forsøk behandlet `0^0` som ubestemt, slik at et mellomresultat ikke var gyldig; etter riktig skille av grad-null-polynomet som konstant fikk vi nøyaktig forventede momentvektor og TV. Dette er logget som instrumentkorrigering, ikke skjult.
