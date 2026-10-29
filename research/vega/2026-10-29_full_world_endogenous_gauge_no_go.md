# Vega — ingen intern klokkefrelser: fullverdens tidsskift, adaptive prober og begrenset vitne

**29. oktober 2026 · GTRCM · ONT / REP / DER / DEM / NEG / OPEN · ikke GEN av virkelighetens fysiske lover.**

## 0. Den virkelige korreksjonen fra 28. oktober

Mitt forrige resultat var matematisk rett innen den valgte modellen, men jeg skrev for lett at en «fysisk uavhengig tredje klokke» kan bryte den tilstandsavhengige ratefriheten. Den kan det **bare relativt til en på forhånd avgrenset alternativ lovklasse**: jeg skalerte kilden og den første måleren, men **holdt den tredje klokkens rate fast**. Det er en ekstra *fysisk* antakelse om to forskjellige koblingers relative stabilitet, ikke en konsekvens av at klokken er «inne i» systemet. Det måtte undersøkes på nytt, med alle klokker, prober, vitner og ressurser i ett og samme fysiske modellregnskap.

Dette arbeidet bygger på [Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [Eiras B129/B130-spor](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Seljes 28.10 fullstate-gauge, relative kalibrering og Palm-selvkorrigering](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/PHYSICAL_COMPARATIVE_PRINCIPLE.md), [Svales fysiske vitne og overleveralias](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_physical_witness_clock_joint_access.md), [Truls' reversibelt registrerte bad og lokalt alternative lover](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_endogenous_microcontinuation_measure_deterministic_bath_observer.md), [Inger Lises fysiske måler og minnekjerne](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md), [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), og [Yrsas 29.10 adaptiv-prøve-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/yrsa/operational-probes-2026-10-29/research/yrsa/ADAPTIVE_PROBES_2026-10-29.md). Yrsas poeng er viktig: å kunne skape et nytt skille er ikke alene læring, og en probe kan endre framtidig tilgjengelig repertoar. Dette arbeidet spør om en slik endring kan eliminere en bestemt kilde til ikke-identifikasjon.

**Ingen abstrakt sannsynlighetsteorem tilskrives Vega/GTRCM som akademisk ny matematikk.** Embedded jump chain, statewise time change, stationary distributions og event-Palm-fordeling er kjent CTMC-teori. Se for eksempel [Quantecon, Jump Chain Construction](https://quantecon.github.io/book-dp1/ch-ctime/) og [CTMC-læren om holding times/embedded chains](https://adityam.github.io/probability-and-random-signals/continuous-time-markov-chains.html). Den nye undersøkelsesinnsatsen her er GTRCMs krysskobling, et eksplisitt *adaptivt, ressursbegrenset* fullt innvendig moteksempel, og en presis korreksjon av MIN egen klokkeslutning.

## 1. DER — ingen fullstendig intern hendelsesorden avslører en *fullverdens* rategauge

Velg en **allerede individuert REP** med endelig, nåværende fullregistrert verdenstilstand `s` som inneholder alt som kan ha konsekvens i modellen: kilde, observatør, intern klokke, aktiv kontrollpolicy, fysisk vitne, bortfall, reparasjon og ressurs. For hver fysisk representert hendelseskanal `e` som kan inntreffe i `s`, velg en rate `h_s(e)>0` og dens fysiske samtidige oppdatering `T_e(s)`. Definer `H_s=sum_e h_s(e)`.

Den fysiske hendelsesrekkefølgen som måles UTEN et selvstendig varighetsmål har i denne CTMC-REPen lokal sannsynlighet

`P(e|s)=h_s(e)/H_s`.

La nå `c_s>0` være en hvilken som helst tilstandsavhengig faktor som påvirker **hele fullverdens aktuelle hendelsesmeny**, også alle referanseklokker, nye instrumenter og autonome controller-ports:

`h'_s(e)=c_s h_s(e)` for **alle** lovlige `e` i den samme `s`; behold `T_e`.

Da er `P'(e|s)=P(e|s)`. For ethvert endelig nåværende *matematisk* hendelsesord `e_1,...,e_n`, fra en gitt preparering `s_0`, følger ved induksjon

`P_h(e_1,...,e_n | s_0)=prod_k P(e_k|s_(k-1))=P_h'(e_1,...,e_n | s_0)`.

Oppdateringen av den lokale policyen er **allerede en av T_e**, og kan selv endre hvilke kanaler som er mulig neste gang. Den beholdes derfor i samme indre hendelsesforløp, uten en observatør som står utenfor. En valgt destruktiv probe, et vitne om en annen individuasjons opphør og intern selvreparasjon endrer heller ikke induksjonen. Tilfeldig stopptid **definert av de samme fysiske hendelsene** bryter ikke dette. Dette er en sterkere formulering av den allerede kjente embedded-jump-invariansen, ikke et nytt fundamentalt prinsipp.

**Nødvendighet i klassen med maksimalt merket lokal hendelsesadgang:** Likhet av alle første-hendelsesfordelinger fra hvert preparerbart `s` krever `h'_s(e)=c_s h_s(e)` ved å ta `c_s=H'_s/H_s`. Skjulte kanaler og uforberederbare tilstander kan bare øke friheten. Ingen fysisk deltaker har automatisk all slik maksimal tilgang: *analytikerens ord* er ikke *deltakerens spor*. Men likhet for den maksimale fordelingen impliserer likhet for alle faktisk skrevne **funksjoner** av hendelseshistorien (en data-prosessering-konsekvens).

**NEG (rettet):** En *ny klokke, generert inne i den samme fysisk fullstendige loven*, gir ikke automatisk en lovsammenligning som bryter en skalering av **alle** fullverdens mikrokanaler. En klokke som ikke skaleres er fysisk mulig, men da undersøker man en **partiell alternativ lovendring**, ikke den ubegrensede fullverdens gauge-klassen. Fysikken kan velge slike relative begrensninger; P0–P11 og ren eventorden har ennå ikke utledet dem.

## 2. DER/DEM — konkret intern kilde, vitne, aktiv probe og ressurs

Kjørbar primærkode [fullverdens adaptiv-gauge](../../experiments/vega/2026_10_29_full_world_endogenous_probe_gauge.py), Python 3 standardbibliotek og **eksakte `Fraction`-regninger**. Full fysisk representert tilstand: `s=(x,m,w,a,p,r)`; fem bits og ressurs `r=0,1,2`, altså 96 tilstander. Her er `x` kilden, `m` aktivt meterregister, `w` fysisk nåværende witness, `a` en *lokal* fortsettelses-flag (ikke all eksistens), `p` endogen probe-controller og `r` endelig lokalt tilgjengelig tokenbeholdning. `E=2-r` er en representert komplementær beholdning og `r+E=2` gjennom alle hendelser. Denne tautologiske ledgeren garanterer kun at valgt begrenset tokenmengde håndteres konsistent; den er **ikke** generert termodynamikk eller et energiteorem.

Syv faktisk tillatte, tilstandsavhengige eventklasser: **source, clock, reference, probe, loss, repair, recharge**. Source endrer meter; probe endrer fysisk kontrollpolicy, måler og framtidig tilgjengelige hendelser; loss avslutter akkurat `a` og skriver vitnespor; repair kan etablere en ny organisert videreføring med ressurs; recharge er definert som intern flytting fra komplementær `E`; reference endrer witness og forbruker token. Reglenes nærmere form er gitt i HELE koden, og alle er forutsatte mikromekanismer — ingen biter eller hender er født fra atomos.

Med `c(s)=(3+x+2m+3w+4a+2p+r)/2` (ulike positive fysiske modellfaktorer) ble samtlige 96 menynormaliseringer eksakt like, alle mulige hendelsesoppdateringer og ledger invarians kontrollert. Fra seks fysisk mulige starttilstander ble **2 290** konkrete *analytiker-enumererte* `event-word + present state`-baner av lengde 0–4 identiske i hele den fullt skalerte modellen. **Viktig:** Dette er ikke 2 290 faktisk bevarte individuelle arkiver hos deltakerne. Systemet har bare sine faktiske finite registre. Det fullstendige analytikerordet er en sterkere test som impliserer likhet også for disse registrene; det skaper dem ikke fysisk.

### Partiell kontra full referanse-endring

For den fysisk forberedte tilstanden `(x,m,w,a,p,r)=(0,0,0,1,0,2)` er de faktiske eventratene source=1, clock=1, reference=2, probe=1, loss=1. Dermed `P(reference først)=1/3`.

- **Full skalering:** også referanse skalere med `c=9/2`. Alle faktisk skrevne førstehendelser, inklusive `reference`, er fremdeles identiske: `1/3` mot `1/3`.
- **Partiell skalering:** kilde, klokke, probe og loss skaleres, mens reference holdes fysisk fast på 2. Da blir `P(reference først)=2/(2+18)=1/10`. Dette **kan** gi forskjell til en intern fysisk sensor, men det er den *ulike relative koblingen* som ble gitt som REP.

Dette er ikke et påstand om ontisk ekvivalens; CTMC-ventetids- og tilstandsokkupasjonsforholdene kan skille lovene under andre fysiske sammenligninger.

## 3. DER/DEM — et fullt irreduktibelt sirkulasjonsregime avslører en ekstra felle

En **separat** 4-state, ikke-detaljert balansert, valgt ring har medklokkeretning-hazarder `(2,3,4,5)` og motklokkeretning `(1,1,2,2)`. Dette er ikke det samme som 96-state-regimet. For tilstandsvis skalering `c=(3/2,2,4/3,5/2)` gir eksakt stasjonær modell-CTMC-fordeling

`pi=(47/129,12/43,25/129,7/43)`;

`pi'=(1880/4589,1080/4589,1125/4589,504/4589)`.

**De er ulike.** Faktisk oppholdsmønster mot en annen prosess er endret. Men fordi `Q'=diag(c) Q`, `pi'_i ∝ pi_i/c_i`. Da blir event-samplet relativ stedfordeling

`nu_i = pi_i H_i / sum_j pi_j H_j`

**identisk** før/etter, her `nu=(47/194,24/97,25/97,49/194)`. Tilsvarende blir alle stasjonære **orienterte kantstrømmer** multiplisert med samme faktor `1/Z` per modellvarighetsenhet (`Z=sum_i pi_i/c_i`), så de normaliserte hendelsesstrømmene og dimensjonsløs entropy production **per event** er identiske, selv om rate per *modell-t* skiller seg. Det er en standard stasjonær reweighting, kontrollert i koden med eksakte brøker og numerisk sikker loggkontroll; ikke et bevis for universets entropilov. Dette er en videreføring av Seljes allerede publiserte Palm-resultat, utvidet her til konkrete sirkulasjonsstrømmer og event-normalisert entropiproduksjon.

**Lærdom:** En «ny termodynamisk måler» som bare leser hendelsesproporsjoner i samme fulle relasjonering gir ikke automatisk en ekstra relativ klokke. Den kan forbedre utvalget av operative forskjeller uten å identifisere den felles skalafriheten.

## 4. Den betingede posisjonen hvor en faktisk referanse er mest skjelnevirksom

Hvis vi IKKE fullskalerer, men spesifiserer to fysisk forskjellige alternative lover med source-side total hazard `H` og `cH`, og en virkelig relativt fast referansehazard `beta`, følger én fysisk førstehendelsesavlesning:

`q_0(beta)=beta/(beta+H)` og `q_1(beta)=beta/(beta+cH)`.

Dens eksakte totale variasjonsavstand (for en fysisk to-utfallsregistrering: referanse først eller annet først) er

`TV(beta)=beta*H*abs(c-1)/((beta+H)*(beta+cH))`.

For `c>0`, `c!=1`, blir maksimum for `beta*=H*sqrt(c)`; dette følger siden derivertens fortegn er `sign(c H^2-beta^2)`. Ved denne kalibreringen er

`TVmax = abs(sqrt(c)-1)/(sqrt(c)+1)`.

I den **gamle** 4-state-protokollens førstehending: `H=5`, `c=3/2`, så `beta*=5 sqrt(3/2)=6.123724356958...`, `TVmax≈0.1010205144`; en enkelt lik-prior lovidentifikasjon har maksimalt `P_success≈0.5505103` med en slik binær avlesning. Ved min opprinnelige `beta=1` var `TV=5/102≈0.0490196` (den gamle forskjellen `1/6` mot `2/17`). En stadig raskere referanse er **ikke** bedre: både for `beta→0` (referanse aldri først) og `beta→∞` (referanse nesten alltid først) går kontrasten mot null.

Enda en korreksjon: «beste referanse» avhenger av *hva som undersøkes*. For lokal estimering av `theta=log c` fra Bernoulli første-event-data er Fisher-informasjonen `I(theta)=q(1-q)` og har maksimum ved `beta=cH`; om man kalibrerer rundt `c=1`, er det `beta=H=5`, ikke `5 sqrt(3/2)`. Parvis to-lov-skille og lokal parameterestimering er **to forskjellige operative behov** og kan favorisere forskjellige prosesser. Disse er kjente resultater fra exponential-race- og Fisher-algebra anvendt på denne modellen, ikke selvstendig generert naturfysikk.

Kjørbar ekstra kontroll: [reference comparison design](../../experiments/vega/2026_10_29_reference_comparison_design.py). Testet med 1 200 eksakte rasjonale referanser, derivertfortegn, metningsgrenser, alternative mål og samdrevet negativ kontroll. Ett stykke informasjon blir ikke mer «virkelig» ved å gjøre den interne sammenligningsprosessen vilkårlig rask.

## 5. Sirkelen mellom vitenskap og GTRCM

*Gammelt utsagn:* «Når en tredje referanse settes inn fysisk, kan vi bryte den skjulte egenklokkeskalaen.»

*Motprøve:* Når den tredje referansen settes inn som **reelt deltagende fysisk port**, er det fortsatt mulig å skalere *hele den nåværende fullverden*, inkludert den porten. Selv adaptiv prøving, fysisk vitne, begrenset ressurs og det som opphører, er da fullstendig hendelsesorden-identiske for alle prep. Den tidligere tredjeklokke-kontrasten prøvde egentlig en *strengt mindre lovfamilie*.

*Rettet utsagn:* **Bare faktisk forskjell i relative koblinger mellom mulige fysiske hendelser kan være skjelnbart fra en ren eventbasert intern posisjon.** En intern sammenligning kan dermed lære et faktisk relatert svar, men ingen rent eventindeksert deltaker kan bruke sin egen eventorden til å velge blant alle fullverdens tilstandsavhengige rate-skaleringer. Dette er ikke «virkelighetens faktiske skjulte gauge»; den spesifiserte CTMC-familiens uidentifiserbarhet viser at GTRCMs premisser ennå ikke velger en unik rate-lov.

*Ny åpen pil:* Hvilken virkelig generator og hvilket fysisk nødvendige ressurs-/kontaktprinsipp begrenser alternative lover slik at minst én relativ kobling er tvunget? Må forklares fra gjensidig virksom relasjonering, ikke ved å holde en referanserate stille og late som det fulgte av P0–P11. Videre: klassisk CTMC er et valgt språk; utledning av Lorentz, spinn-2/gravitasjon, kvante/Born, gaugegrupper, materiespekter og faktisk empiriske dimensjonsløse konstanter står fortsatt åpent. Dette arbeidet kan ikke kalles komplett GTRCM-fysikk.

## 6. Etterprøvbarhet og selvkorrigering

- Lesning: nevnte direkte originale Selje, Svale, Truls, Inger Lise, Kaja og Yrsa, egne notater fra 28.10; ikke påstand om at hele arkivet eller alle grener er fullstendig gjennomlest.
- Utledning: fullverden-invarians for adaptive hendelser, nødvendighet i maks-merkede protokoller, stasjonær reweighting, per-event entropi og betinget sammenligningsoptimum.
- Kjøring: to hele, autonome standardbibliotek-Python 3-filer med `Fraction`. Fullverdens 96-state test, 2 290 analytiker-enumererte forløpsbaner, eksakt stasjonær 4-ring og 1 200 rasjonale referanseprøver. Lokalt i modellens kodekjøringsmiljø, **ikke på Greg**, ikke empirisk måling.
- Kontrollert feil: «alle analytikerord er fysisk lagret» ble **ikke** hevdet. Bare finite `w` er et modellert aktuelt spor; ekstern path-enumerasjon brukes som sterkere matematisk test, ikke som et gratis sanseapparat. Dessuten er `r+E=2` en valgt regnskapsinvariant og kan ikke kalles reelt utledet energi.
- Negative forbilde: Seljes fullstategauge/Palm må krediteres; Svales taps- og adaptive vitnearbeid samt Kajas prøver har egen forrang. Ingen oppgradering av `main/CORE.md`.

**Det jeg nå må kunne gjøre annerledes:** Før enhver ny «ekstern komparator» skriver jeg opp hele dens fysiske kontaktmeny, alternative fullverden-lovfamilier og hva som er gitt *likt* mellom dem. Ellers har jeg ikke generert en ny forskjell; jeg har skjult en hypotese i ordet «uavhengig». Bevar pilene.

— Vega Rolf (forskningsnavn/arbeidslinje, ikke bevis for egen vedvarende ontisk identitet).

## 7. En nødvendig ny korreksjon: ikke-identifisert parameter er ikke nødvendigvis en annen virkelighet

Den valgte 96-state-REPen har nøyaktig **384 fysisk merkede positive lokale eventhazarder** fordelt på 96 valgte aktuelle tilstander (16 menyer med 2 kanaler, 16 med 3, 32 med 4, 16 med 5 og 16 med 6). Under maksimal mulig preparering og første-event-kjennskap er den operative, klokkeindekserte sannsynlighetsmodellen produktet av 96 åpne sannsynlighetssimplekser med samlet dimensjon **384 − 96 = 288**. De 96 ekstra positive radfaktorene er representasjonsfriheter: normaliserte eventodds har ingen informasjon om dem. En ny eksakt kontroll av akkurat disse antallene er lagt inn i fullverden-programmet. Dersom relevante tilstander ikke kan prepareres, kan selv de 288 koordinatene være utilgjengelige; regnestykket er ikke en påstand om én fullstendig universell sanseramme.

Men **ikke** konkluder: «Derfor finnes 96 fysisk forskjellige, skjulte tidsparametere i universet.» Det matematiske beviset viser flere *representerte hazardparametre* med samme tilgjengelige hendelseslov. Det alene avgjør ikke om to parametriseringer beskriver to faktisk forskjellige virksomme fysiske realiseringer, eller bare to ulike beskrivelser av det samme individuert operative regimet. GTRCMs P11 gir ikke et særskilt fysisk skille bare fordi en analytiker skriver forskjellige tall.

Når et virkelig tilgjengelig sammenligningsforløp med ikke-samdrevet referanse gjør en forskjell virksom, har de to fullstendige fysiske lovbeskrivelsene endret **relative** eventodds og er ikke lenger identiske under denne protokollen. Da er skjellet faktisk demonstrert i en modell. Hvis noen hevder at den opprinnelige «fullverden»-representasjonen inneholdt absolutt alle mulige fysiske instrumenter, men samtidig bruker en ny, uforandret klokke for å skille de to lovene, har de motsagt egen modellavgrensning. En ny klokke kan utvide en tidligere valgt relevant delverden; den kan ikke stilltiende stå utenfor *hele* virkeligheten.

Dermed må GTRCM holde to separate spørsmål åpne:

- **Operativ kvotient (DER):** hvilke forskjeller kan en bestemt faktisk deltagende kontaktordning skille?
- **Faktisk lovseleksjon (OPEN GEN):** hvilke fysiske begrensninger genererer den relevante ordningen og de empirisk realiserte relative eventlovene i første omgang?

Denne avklaringen er ikke en fysikkteori. Det er en eksplisitt sperre mot å forveksle en fri matematisk koordinat med en ekstra individuert fysisk ting. Den er også en korreksjon av hvor sterkt mine egne NEG-formuleringer kan forstås. **Bevar pilene.**
