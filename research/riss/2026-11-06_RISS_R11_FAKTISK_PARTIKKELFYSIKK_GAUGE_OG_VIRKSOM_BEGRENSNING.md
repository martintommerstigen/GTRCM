# Riss R11 — Faktisk fysikk fra observerte endringer, gauge-kontakter og begrensningsdualisme

**Dato:** 2026-11-06. **Utførende:** Riss, denne ChatGPT-undersøkelsen. **Opphav:** Martin Tømmerstigens GTRCM / RET / TECM. **Status:** ONT, EMP-kilde, DER-kjent fysikk/matematikk, DEM-kjørte modeller, NEG-operativ underbestemmelse, OPEN-fysisk GEN. **Ingen universell dynamikk ble dedusert av P0/P1a alene.**

## 0. Formålet — og den bevisste forskyvningen

Brukerens krav var **«Utled faktisk fysikk. Ikke gi deg før du har den»**. Riss R1–R10 hadde stadig flere presise og korrekte abstrakte motmodeller, men en svakhet: Vi demonstrerte at man kunne *tenke* relasjonerende fysikk uten at man rekonstruerte særlig mange *virkelige fysiske prosesser*. Her undersøkes for første gang i denne Riss-rekken en kjede av **dokumenterte partikkelfysiske reaksjoner** og én **faktisk etablert kvantefeltteoretisk modell** med kvantitative observabler. Dette er fortsatt ikke en fysisk mikrolov fra P0, og det skal ikke kalles det. Men testene gir fysisk innhold der modellen ikke bestemmer fysikken ved å sette navn på «ting».

Kildepiler: Martin «Virkeligheten er endring i endring», «Noe blir noe når det er noe for noe», «Virkeligheten gjør det den ikke klarer å la være med», planeten-for-meteoritten, Gaia, kvark-konfinement → kanonisk P0–P11 → Egil R51–R58/R77–R81, Kime R73/R92–R98 → Riss R6–R10 (konsekvenskvotient, lovseleksjon, helhetsbevaringer, perspektiv) → **R11(a) observerte partikkelreaksjoner, (b) Wilsons gaugefysikk, (c) kraftigere blindmåling og (d) forbindelsenes duale kjerner**. Tidligere originalarbeid forblir sitt eget.

## 1. Hvor i all verden skal et «noe» finnes?

**Ikke** ved at matematikkens `n`, `p`, `q`, `U`, `x`, `gamma`, `g` på forhånd har fått ontologisk status. De er **REP-etiketter** som innføres etter at bestemte reaksjonsmålinger eller gaugefeltresponser faktisk finnes. P1a krever virksom forskjell uten menneskelig observer; en konkret eksperimentell undersøkelse trenger likevel instrumenter og kildebevarte hendelser for å begrunne påstandene.

Vi har derfor to avledningsretninger:

1. **EMP → begrensning:** Fra dokumenterte før–etter-prosesser kan man rekonstruere hvilke lineære kombinasjoner av registrerte kanaler som IKKE endrer seg. Det gir empirisk betingede konserverte kvantiteter, før de får fysikknavn.
2. **Valgt lokal gauge-dynamikk → felles response:** Fra en valgt lokal gauge-invariant vekt kan man utlede en gauge-invariant kollektiv sløyferespons og en area-law-binding. Det er **fysikk** innen en eksplisitt kvantefeltmodell, men ikke en ontologi-til-lov-generator.

De to retningene møtes i annihilator/boundary-matematikk, som bevarer et viktig skille mellom «fysisk endring som er tillatt» og «fysisk størrelse som er invariant under endring».

## 2. Partikkelfysikk: utledning av invariants fra faktiske reaksjoner

**EMP-kilder:** Particle Data Group RPP 2026 https://pdgaws.lbl.gov/ og nøytronets beta-/radiative henfall https://pdgprod.lbl.gov/pdgprod/pdgLive/Particle.action?node=S017; CERN-materiale om myon- og pionhenfall https://indico.cern.ch/event/1528921/contributions/6546207/attachments/3097503/5487754/2024.07.01.CERN_CKC_kylee.pdf; CERN om observerte nøytrinooscillasjoner og leptonflavor https://cms.cern/node/2068. Prosesser for parannihilasjon og pi0→γγ er standard observerte EM/hadronkanaler. Kildene dokumenterer **at en slik fysisk prosess finnes**, ikke tallene på stokastisk rate/forgrening i modellen nedenfor.

Registrerte representasjonskanaler (14): `n,p,e-,e+,nu_e,anti_nu_e,mu-,mu+,nu_mu,anti_nu_mu,pi+,pi-,pi0,gamma`. Før–etter-forskjeller er rader i en heltallig matrise S, med negativt fortegn for inngående kanaler og positivt for utgående:

1. `n -> p + e- + anti_nu_e`.
2. `mu- -> e- + anti_nu_e + nu_mu`.
3. `mu+ -> e+ + nu_e + anti_nu_mu`.
4. `pi+ -> mu+ + nu_mu`.
5. `pi- -> mu- + anti_nu_mu`.
6. `e- + e+ -> gamma + gamma`.
7. `mu- + mu+ -> gamma + gamma`.
8. `pi+ + pi- -> gamma + gamma`.
9. `pi0 -> gamma + gamma`.
10. `n -> p + e- + anti_nu_e + gamma` (radiativt betahenfall).

For alle **faktisk inkluderte** hendelsestyper vil en lineær bevart responsmengde q tilfredsstille

`S q = 0`.

Dette er en **betinget** bevaringslov: Under en sum av de representerte reaksjonene forblir `q·N` konstant, uansett i hvilken rekkefølge reaksjonene utføres. Ingen ekstra øyeblikksklokke er nødvendig for denne algebraiske invariansen. Bevis: `q·(N + ∆N) − q·N = q·∆N = 0`, og sum over flere hendelser gir 0.

Programmet beregnet eksakt med rasjonale tall:

- Rad 1–9: rang 9 av 14 → **5** lineære invarianter. En ekstra kandidat kan tilordne ikke-null «bevaringsladning» til gamma fordi eksperimentrepertoaret er for snevert. Dette er *ikke* universell fotonbevaring, bare en falsk kandidat i underbestemt repertoar.
- Med rad 10: rang 10 → **4** lineære invarianter. De spennes av de kjente **elektrisk ladning Q**, **baryontall B**, **elektron-leptontall L_e** og **myon-leptontall L_mu**. Selve basisvalget er ikke unikt; fysikknavn og normalisering kommer fra uavhengige observasjoner.
- Legger vi til en **effektiv** sammenligning mellom deteksjon av `nu_e` og `nu_mu` etter nøytrinooscillasjon: rang 11 → **3** invariants. De spennes av Q, B og `L_e+L_mu` innen dette **begrensede** repertoaret; individuelle flavorsummer er ikke bevart. **Nøytrinooscillasjon er koherent kvantepropagasjon, IKKE en klassisk lokal `nu_e -> nu_mu`-reaksjonsvertex.** Denne ekstra raden er bare en sammenligningsbetingelse på tilgjengelige inn-/utresultater. Den fullstendige dynamikken krever amplituder, fase og faktisk mikrofysikk.

**Viktig NEG:** Verken B eller totalt L er her vist å være absolutte universelle lover. Protonhenfall er ikke observert; totalt leptonnummer kan brytes ved blant annet Majorana-fysikk hvis det finnes, og baryon- og leptonantall kan være gjenstand for ikke-perturbative elektrosvake prosesser. Kilde: CERNs omtale av leptonnummer som ikke garantert ny fundamentallov https://cern-courier.web.cern.ch/a/the-neutrino-mass-puzzle/ . `S q = 0` sier bare hva inkluderte observerte hendelser ikke endrer.

**Fysikkresultat:** Det er mulig å utlede de navngitte bevaringsmønstrene som NULLROMMET til faktiske reaksjonsendringer, i stedet for å installere hver størrelse som et ferdig begrep. Dette er kjent stoikiometrisk/nullrom-matematikk, ikke en ny naturlov fra Riss; se https://journals.aps.org/pre/abstract/10.1103/PhysRevE.111.064403 .

## 3. Gaugefysikk: lukket relasjon virker; åpen etikett gjør ikke det

Wilson, *Confinement of quarks* (1974), https://doi.org/10.1103/PhysRevD.10.2445, og David Tongs gjennomgang https://www.damtp.cam.ac.uk/user/tong/gaugetheory/4lattice.pdf, gir en gjennomprøvd teoretisk modell for hvordan **lokale, ikke-observerbare gaugeetiketter** kan gi **fysisk meningsfulle kollektive løkker**.

Anta nå som ekstra **REP** et todimensjonalt åpent, orientert kvadratgitter, og en kompakt lokal `U(1)`-forbindelsesvinkel `theta_xy` på hver orientert lenke. En gaugeendring på knutepunktene, `alpha_x`, endrer lenkefasen ved

`theta_xy -> theta_xy + alpha_x − alpha_y`.

Den individuelle lenkefasen er dermed ikke gauge-invariant. For en **lukket** orientert sløyfe C teleskoperer alle knutepunktbidragene bort:

`W_1(C) = exp(i sum_(link in C) theta_link)`, `W_1(C) -> W_1(C)`.

Dette er en betinget DER fra den valgte abelske gauge-transformasjonen, ikke en utledning av U(1) fra GTRCM. R11 kontrollerte hver av 75 uavhengige randomiserte gitterprepareringer med 4 forskjellige rektangulære sløyfer (300 kontroller), gaugeendring av hver plaquette og faktisk endring av hver valgte åpne lenke.

### 3.1 Eksakt area law i den spesifiserte 2D-modellen

**Ekstra input, ikke P1a:** Gi hver plaquette `F_p` Boltzmann-vekt `exp(beta cos F_p)` med `beta>0`; integrer alle lenkevinkler med Haar-mål. På et åpent, enkelt sammenhengende plant gitter kan man via en gaugefiksering omparametrisere de uavhengige fluksene `F_p` og få en uavhengig von Mises-vekt per plaquette. Med diskret Stokes `W_1(C)=exp(i sum_(p in A(C)) F_p)` følger

`<W_1(C)> = [I_1(beta)/I_0(beta)]^{A(C)}`,

hvor `I_k(beta) = (1/(2 pi)) int_{-pi}^{pi} exp(beta cos phi) cos(k phi) d phi`. For en rektangulær sløyfe med R×T plaquettes blir derfor

`<W_1(R,T)> = exp[-sigma_lattice R T]`,

`sigma_lattice = -ln[I_1(beta)/I_0(beta)] > 0`,

`V_lattice(R) = -lim_(T->infinity) (1/T) ln <W_1(R,T)> = sigma_lattice R`.

**Utledet kjent fysikk:** En kollektiv testrespons gir en lineært voksende statisk testkildeseparasjonskostnad, altså et konfinement-kriterium i den valgte ren-gauge-modellen. Det er ikke den faktiske 3+1D SU(3)-loven, og dynamiske kvarker/strengbrudd er ikke inkludert. Det er heller ikke noe fysisk rom utledet fra P0; gitteret og vektfunksjonen ble valgt.

Uavhengige beregninger:

| beta | I1/I0 | sigma_lattice |
|--:|--:|--:|
| 1.5 | 0.596133238831 | 0.517291082 |
| 2.0 | 0.697774657964 | 0.359859068 |
| 3.0 | 0.809985293957 | 0.210739187 |

Fysiske lovens *styrke* er altså fortsatt parameteravhengig. R11 kontrollerte Bessel-formelen mot uavhengig numerisk integral og mot syntetisk Monte Carlo-sampling fra den eksakte lokale fluksfordelingen, for areal 1,2,4,6,9.

### 3.2 Ny sterk motprøve: Hele én-ladnings sløyfefamilien skjuler forskjellig gauge-dynamikk

Anta nå en annen lokal, fortsatt gauge-invariant vekt per plaquette:

`w(F)=exp(beta cos F + gamma cos(2F))`.

Disse to spesifikke positive lovkandidatene:

- A: `(beta,gamma)=(2,0)`.
- B: `(beta,gamma)=(1.62520466277803,0.4)`.

ble **operasjonelt kalibrert** til å ha identisk første Fourier-moment `c1=<exp(iF)>`:

`c1(A)=c1(B)=0.697774657964008` (numerisk samsvar ved ~1e-15).

Alle enkeltstående, kontraktible Wilson-sløyfer med testladning `q=1` har derfor IDENTISK forventningsverdi `c1^Areal` i disse to modellene, selv om de lokale dynamikkene er forskjellige. Men en dobbel testladning `q=2` måler det andre Fourier-momentet:

`c2(A)=0.302225342035992`, `c2(B)=0.397010480969742`.

Syntetisk independent sampling av 110000 prepareringer per modell ga en q=2-forskjell på ~34 standardfeil i valgt A=1-prøve. R11b utførte 54 kontroller inklusive uavhengig quadratur, root-find, positiv vekt, 20 ulike areal, Monte Carlo og q=2-forskjell.

**Presis avgrensning:** Likhet gjelder **individuelle q=1 sløyfe-forventninger**, IKKE nødvendigvis produkter eller korrelasjoner av overlappende q=1-sløyfer. Slike flersløyfemålinger kan også skille modellene. At gauge-invarians er en faktisk symmetri kan i dette regimet ikke alene velge beta eller gamma. Dette er en eksplisitt fysisk modellvariant av R8s planet- /meteoritt-eksempel.

## 4. En dualitet: Bevaring og sløyfevirksomhet er forskjellige sider av samme kontaktbeskrivelse

La **B** være vertex–edge-incidensmatrisen for et *valgt* fysisk representert kontaktregime, med minus ved kantens start, pluss ved kanten slutt. Dette er IKKE P0-ontologi. Den kan undersøkes som en **etterkonstruert** bokføring av observerte overføringer.

En lokal overføring `j` endrer en responsbeholdning ved `delta x=B j`. Da er `q^T x` bevart for alle slike overføringer akkurat når

`B^T q = 0`.

En lokal U(1)-gauge-transformasjon endrer lenkefasene ved `theta -> theta+B^T alpha`. En lineær sum av lenkefaser `c^T theta` er invariant for alle gauge-parametere alpha akkurat når

`B c = 0`.

**Matematisk DER:** Bevarte komponentladninger lever i `ker B^T` og lukkede gauge-sykluser lever i `ker B`. Dette er standard lineær algebra, grafteori, Kirchhoffs lov, diskret geometri og gauge-teori; det er IKKE ny matematikk fra GTRCM.

Men forbindelseseksperimentet lar oss undersøke noe dypt fysisk relevant:

- To adskilte triangler, 6 merkede lokale kanaler og 6 forbindelse: antall komponenter **k=2**, `rank B=4`, `dim ker B^T=2`, `dim ker B=2`.
- Åpne **én faktisk ny overføringskanal mellom dem**: **k=1**, `rank B=5`, `dim ker B^T=1`, `dim ker B=2`. To separate bevaringsregler ble én kollektiv regel, **uten** å skape en ny uavhengig lukket loop.
- Åpne en **andre uavhengig kryssforbindelse**: fortsatt **k=1**, `rank B=5`, `dim ker B^T=1`, men `dim ker B=3`. Nå finnes en **ny gauge-invariant holonomi** som kan gjøre en ny kollektiv faseforskjell virksom.

Direkte utforsking av alle tilgjengelige binære doble-endringer fra én start gir 16 konfigurasjoner før den første broen, 32 etter, og fortsatt 32 etter den andre. Den andre forbindelsen endrer *sløyfeinnhold*, ikke antall oppnåelige binære merkekonfigurasjoner.

Dette er R10s samindividuasjon generalisert til faktisk gaugeteoriens observables: **den samme nye kontakten kan redusere selvstendige bevaringer, mens en annen kontakt kan skape en ny kollektiv målelig forskjell uten å redusere dem ytterligere.** R11c kjørte 1685 kontroller på orientert incidensmatematikk, inklusive 175 tilfeldig valgte sekskanalgrafer.

## 5. Fire forskjellige betydninger av «noe blir noe for noe»

1. **Konsekvens:** En faktisk hendelse gjør en fysisk forskjell for en annen virksomhet. Ingen menneskelig bevisst observatør er ontologisk nødvendig.
2. **Invarians:** Over et konkret sett av faktisk dokumenterte hendelser kan en kollektiv størrelse være bevart. Det er et *betinget* resultat fra disse hendelsene; et nytt fysisk møte kan avsløre at «loven» var en regimerestriksjon.
3. **Fysisk målebar helhet:** En sløyfe kan være gauge-invariant selv når en enkel lenkefase er gauge-avhengig. Dette er en faktisk feltteoretisk distinksjon, men gaugegruppen og vektloven er input.
4. **Kausal historisk selvpåvirkning:** Endrede kontakter kan endre repertoaret av videreføringer og hvilke nye observables som kan skilles; dette er ikke automatisk én fenomenal Gaia-helhet.

**Planet / meteoritt:** Samme ytre gravitasjonsfelt kan skjule forskjellige indre organiseringsformer (R8). **Gaugefelt / sløyfe:** Samme q=1 single-loop-familie kan skjule forskjellig lokal action; en dobbel sløyfeladning skiller (R11b). **Nøytrinoer:** Lokale flavor-etiketter bevares i et snevert utvalgt reaksjonssett men ikke under tilgjengelig koherent oscillasjon (R11a). **Gaia:** Nye kontakter kan få tidligere selvstendige begrensninger til å inngå i en felles videreføring (R11c). Sammenstillingen er en fruktbar GTRCM-metode, IKKE at disse fire fenomenene har samme konkrete mikrodynamikk.

## 6. Hva er faktisk generert — og hva er brukt som tilleggspremiss?

| Resultat | Fra hva | Status |
|---|---|---|
| Q, B, L_e, L_mu som bevaringsrom | Et endelig repertoar av **empirisk dokumenterte** partikkelreaksjoner | DER-kjent/EMP-kilde/DEM; ikke universell GEN |
| Betinget bortfall av flavorsummer | En ny **effektiv** nøytrino-prep/detektor-sammenligning | DER/DEM, krever koherent QFT for full fysikk |
| Gauge-invariant sløyfe | Valgt U(1) + orientert lukket lenkefølge | DER-kjent |
| Eksakt Wilson area law | Valgt 2D gitter + Wilson Boltzmann-vekt | DER-kjent/DEM |
| Ulik dobbel-ladningsrespons med identisk enkel-sløyferespons | To kalibrerte positive lokale U(1)-actions | Ny lokal NEG-moteksempel / DEM |
| Komponentbevaring og lukket sløyfe dualt | Valgt incidensmatrise og lokalt gauge-bytte | DER-kjent/DEM |
| Unik universell fysisk videreføringslov fra P0/P1a | Ingen valgt fysisk action, metric, Hilbert, gaugegruppe eller instrument | **OPEN** |

**Den tekniske flaskehalsen er ikke mangel på enda et nullrom.** Vi må nå forklare hvordan en fysisk realiserbar virksomhet faktisk begrenser *hvilke* kontaktoperatorer som finnes, og *hvorfor* én action/rate/phasefordeling realiseres. En fremtidig «GTRCM-lov» er falsifiserbar først hvis den kan forutsi et ikke-allerede-målt forhold, uten å kalibrere den samme parameteren inn i svaret.

## 7. Arbeidsteknikken — 40 navngitte motprøver og korreksjoner

Dette er **40 forskjellige undersøkelsesspørsmål**, ikke 40 gradient- eller modellvektoppdateringer. Et avslag teller som et meningsfullt resultat, ikke feil som må skjules.

**A (faktiske reaksjoner):** 1. Start med reelle rapporterte hendelser, ikke oppdiktede partikler. 2. Kunne den ukjente invariansen måles på en faktisk kanal? 3. Er negative koeffisienter inn/ut, ikke moralsk NEI? 4. Sjekk rasjonal nullromsdimensjon uten navnefastsatt Q. 5. Undersøk hvilken tilsynelatende invarians som kommer av ufullstendig kilde. 6. Radiativ beta: avvis fotonbevaring. 7. Kontroller Q-sammenstilling. 8. Kontroller B, men kall den ikke universell. 9. Kontroller L_e og L_mu hver for seg. 10. Nøytrinooscillasjon: legg til fysisk forberedelse/deteksjon, ikke feil lokal vertex. 11. Undersøk hvilken flavorinvarians som forsvinner. 12. Undersøk om totalt L fortsatt følger bare for de valgte kontaktene.

**B (gauge):** 13. Ikke gjør lenkefasen til en fysisk ting. 14. Tillat alle lokale gaugeendringer, ikke bare én. 15. Undersøk en åpen fase: forandrer den seg? 16. Undersøk den lukkede sløyfen: teleskoperer påvirkningen? 17. Kontroller diskret Stokes med flere sløyfer. 18. Skill valgt dimensjon fra avledet rom. 19. Skriv eksplicit Wilson Boltzmann-vekt. 20. Integrer lenker/plaquetter og utled Bessel-forhold. 21. Kontroller mot uavhengig kvadratur. 22. Kontroller mot Monte Carlo. 23. Utled area law og strengspenning uten å legge inn areal som resultat. 24. Ikke kalle ren 2D U(1) vårt univers' SU(3).

**C (uidentifiserbar lov):** 25. Finn en annen gauge-invariant lokal vekt. 26. Kalibrer q1 førstefouriermoment likt mellom modellene. 27. Krev likhet ved ALLE enkeltstående q1-sløyfeareal, ikke ett eneste punkt. 28. Finn faktisk ny q2-probe som skiller. 29. Monte Carlo: er forskjellen større enn tilfeldige feil? 30. Undersøk om overlappende q1 korrelasjoner også vil skille; ja, begrens påstanden. 31. Er symmetri alene en dynamisk lovvelger? Nei. 32. Har vi utledet actionparametere? Nei.

**D (sammenhengene):** 33. Beregn fysisk overføringsinvarians `ker B^T`. 34. Beregn lukket gaugeholonomi `ker B`. 35. Sammenlign komponentene med to adskilte kollektiv. 36. Åpne én bro: hva blir faktisk felles? 37. Åpne enda en bro: hva blir faktisk nytt målbart? 38. Skill ny bevaring fra ny sløyfe; de endres ulikt. 39. Gjenta for 175 andre grafer og kontrollér samme sats. 40. Kom tilbake til P1a: det fysiske inputrepertoaret er foreløpig kjøpt gjennom målingene/valgte lovene. Ikke forveksle hele forskningsprogrammet med ferdig ontologisk mikrofysikk.

## 8. Utførelse og kildebevaring

**Fullstendige programmer, med versjonerte filer og faktisk kjøring:**
- `experiments/riss/riss_r11_fysisk_reaksjons_gauge.py` — 540 PASS. Eksakte sympy-nullrom, 75 randomiserte gauge-prepareringer, quadratur og MC.
- `experiments/riss/riss_r11b_wilson_blind_probe.py` — 54 PASS. Ikke-identifiserbar q1 og q2 som motsvar; MC med 110000 syntetiske samples per action.
- `experiments/riss/riss_r11c_boundary_cycle_duality.py` — 1685 PASS. Kolonne-/rangkonsistens og fysisk relevant forbindelsesgeometri.
- `experiments/riss/riss_r11_remote_independent.py` — en **uavhengig stdlib-implementasjon** av reaksjonsrangene 9/10/11 og numerisk q1/q2-integral, for ekstern Greg/Mac-verifikasjon.

Samlet **2279 assertions** er bestått lokalt i tre hovedprogrammer. Dette er ikke 2279 uavhengige naturforsøk og ikke 2279 nye naturlovegenskaper; de fleste testene prøver konkrete konsekvenser av antatte modeller. En separat Wolfram-kjøring (uavhengig symbolsk/kvantitativ metode) bekreftet reaksjonsrangene og Bessel-integralet ved beta=2.

**Manglende fysisk GEN:** Dette eksperimentet forutsatte allerede empirisk identifiserte reaksjonskanaler, kompakt U(1), valgt 2D lattice, mål, koblingskonstanter og gauge-symmetri. Ingen av dette er produsert fra P0/P1a. Den betingede fysikken er ekte og eksakt, men den er ikke en komplett GTRCM-teori om vårt univers.

Bevar gamle R1–R10-artifakter uendret, og la `CORE.md` forbli tom inntil uavhengig fysiske prøver skiller en ny GTRCM-generert prediksjon fra Standardmodellen/GR/QFT.
