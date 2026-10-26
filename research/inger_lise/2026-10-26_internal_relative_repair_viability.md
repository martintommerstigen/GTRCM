# Inger Lise — intern relasjonsreparasjon med endelig ressurs: grense, motprøver og kildeaudit

**26. oktober 2026.** Fortsettelse av `2026-10-26_sparse_faults_invasive_clocks.md` i min egen gren. **Status: SRC/REP/DER/DEM/NEG/OPEN, ikke GTRCM-GEN, ikke etablert fysikk, ikke ny original reguleringsteori.** Eldre arbeid og andre Rolf-grener urørt. GitHub-søk var selektivt, ikke total lesning. Arbeidet er kildebetinget og reproduserbart; «20 gjennomganger» er en etterprøvbar kjede av spørsmål og motspørsmål, ikke 20 uavhengige eksperimenter.

## A. 20 problemstyrte gjennomganger med kildepiler

1. **Hva var uløst etter forrige Inger Lise?** Sparsom feilkorreksjon krevde tilnærmet sammenlignbar måleorganisering. → Kan samvirket selv holde sammenligningen brukbar?
2. **Kan vi betrakte klokker som gitte ting?** `main/GTRCM_KANONISK_GRUNNPROGRAM.md`: nei. Klokker, prosessindekser og grafer er REP. → Hvilken begrenset mekanisme kan likevel prøves?
3. **Kan en ekstern måler bare gi fasit?** Sigrids interne måler og Eiras B129/B130: måling deltar; endpoint-fasit er sirkulær. → Registrer målehandlingens virkning.
4. **Hva betyr bevart sammenligning?** Mina: nåværende spor kan delta i senere videreføring uten identitetsfusjon. → En intern differanse må være aktuell og virksom, ikke historisk kopiert.
5. **Vil flere prober alene løse det?** Tuva 21.10: to historier kan gi identiske seks klokkesløyfesummer. → Modellen må ha eksplisitt tilbakevirkning.
6. **Kan en ukjent intern fase måles absolutt?** Tuvas konjugasjons-/gauge-moteksempel: nei, en felles fase eller latent skalering kan være uidentifiserbar. → Styr bare en relativ forskjell.
7. **Kan god identifisering skade videreføring?** Kajas adaptive/ressursprøver: ja. → Ta inn intern ressurs.
8. **Er ressurskravet allerede utledet?** Kaja 19.–20.10 har robuste fikspunkt og betingede iff-grenser. → Ikke kall ressursbalanse eller fikspunkt ny matematikk.
9. **Hva er igjen å konkretisere?** Knytt virksom relativ klokkesammenligning til en endelig reparasjonsrytme, adversariell drift og uperfekt probe. → Velg minst mulig REP.
10. **Hvordan unngå en masterklokke?** Bruk rekkefølge på faktisk kvalifiserte lokale hendelser, hvor et internt modulotellerregister inngår i organiseringen. → Hva om slike hendelser ikke kan gjenkjennes? Da faller modellen; ingen fundamental tid er utledet.
11. **Hva er apparatets handling?** Relativ fase d=x−y rapporteres som m=d+v; reparasjon endrer y med m mens x samtidig påvirkes av w. → Hva blir neste differanse?
12. **Kan oppdateringen regnes uavhengig av absolutt fase?** Etter reparasjon d' = −v+w, uten reparasjon d'=d+w. En felles faseforskyvning x,y↦x+a,y+a endrer ikke d eller beslutningen. → Hvor presis er stabiliteten?
13. **Hvilke forstyrrelser kan garanteres håndtert?** Sett |v|≤η, |w|≤δ, δ>0 som ekstra antakelser. → Hva begrenser lengste avstand mellom reparasjoner?
14. **Hvor lang pause tåles?** Etter en reparasjon kan motparten tvinge d=η+δ og deretter +δ per uhindret hendelse. Ved L hendelser mellom reparasjoner er maksimal absolutt differanse η+Lδ. → Finn størst tillatte L.
15. **Finnes et maksimalt intervall?** D=floor((M−η)/δ); D≥1 nødvendig når sikkerhetskravet er |d|≤M etter alle hendelser. → Kan vi betale hvert D-te inngrep?
16. **Hva krever ressursbalanse?** Hvert reparerende inngrep koster c>0 før påfyll ρ≥0 per kvalifisert hendelse, kapasitet B≥c, startreserve B. Per L hendelser må ρL≥c for varig periodisk reparasjon. → Gjelder kravet også adaptive rytmer?
17. **Kan adaptive algoritmer slå grensen?** En adversar med w=+δ alltid, v=−η ved reparasjon tvinger aldri lengre pause enn D, dermed asymptotisk minst én reparasjon per D hendelser. Dersom ρD<c, uttømmes enhver endelig reserve. → Sterkere iff for hele valgte handlingsrepertoaret.
18. **Hva sier uavhengige algoritmer?** 11 520 uttømmende grafer for forhåndsvalgte perioder; 1 280 ekstra eksakte største-fikspunkt-beregninger tillot *vilkårlig tilstandsadaptiv* strategi, selv med mer tilstandsinformasjon enn apparatet egentlig har. Alle stemte med iff innen testede heltallsregimer. → Hvordan kan dette likevel feiltolkes?
19. **Er reparasjonens fortegn generert?** Nei. Samme første rapport 2 og responsgain 1/2 kan ved motsatt fysisk koblingsfortegn gi neste differanse 1 eller 3. Sikker og ustabil modell kan derfor dele initialdata. Ny prøve for å oppdage fortegnet trenger egen tålegrense og virkningskontroll. → Kan endelig testing bevise en evig driftgrense?
20. **Er `δ,η,ρ,c` faktisk identifisert fra GTRCM?** Nei; enhver endelig historikk kan passe en senere endret forstyrrelses-/ressurslov. Eiras B130, Tuvas aliasing og Kajas viabilitet stopper ontologisk overtolkning. Ekstern litteratur om selvstabiliserende synkronisering, praktisk robust kontroll og hendelsesstyrt kontroll forutgår denne REP. → Neste åpne GEN-problem: generering av begrunnede, historisk virksomme lokale reparasjonskanaler, feilgrenser og energipåfyll uten ekstern allvitenhet.

## B. En fullstendig valgt intern REP

To allerede individuert prosesser får representerte faser x,y, men bare d=x−y er fysisk brukt av denne algoritmen. Ved hver *kvalifisert lokal relasjonshendelse* er uobserverbar miljøforstyrrelse w, |w|≤δ, virksom. Kontrolleren har to handlinger:

- **Ingen reparasjon:** d' = d+w.
- **Måle-og-reparere:** rapport m=d+v, |v|≤η; ved fysisk påvirkning y↦y+m, x↦x+w blir d'=−v+w. Inngrep og avlesning er én modellert fysisk kobling. Rekkefølgen er definert som del av REP.

Ressursregister e ligger i [0,B]. Hver kvalifisert hendelse gir oppgitt *ekstern tilførsel til delsystemet* ρ≥0 med kapasitetsmetning. Reparasjon er tillatt bare når e≥c og reduserer e med c>0 **før** påfyll. Hele organiseringen inkluderer et fysisk modellert modulotellerregister som kan velge en reparasjon hver L-te kvalifiserte hendelse.

Ønsket invarians: |d|≤M **etter hver hendelse**, for enhver w,v som oppfyller de antatte harde grensene. Start med e=B≥c og |d0|≤M, første hendelse kan bruke reparasjon. En felles faseforskyvning av x og y gir identiske regler. Den heltallige hendelsesindeksen er **bare vår bokføring**; det interne tellerregisteret er den antatte operative mekanismen for handlingenes frekvens. Ingen global fysikalsk nåtid eller sekund er gitt.

**Viktig:** Tilførsel, støygrenser, kjent virkningsretning, mekanismen for lokale hendelser og evnen til reparasjon er **innsatt**. Ingen del her genererer GTRCMs primitive relasjonering eller unik mikrodynamikk.

## C. Eksakt betinget teorem: robust videreføring uten ekstern reset

Anta δ>0, M≥0, η≥0, c>0, ρ≥0, B≥c og initial |d0|≤M, e0=B. Sett

`D=floor((M−η)/δ)`.

**DER 1, bare dette valgte handlingsrepertoaret:** En policy som holder |d|≤M etter alle kvalifiserte hendelser for alle admissible målefeil og forstyrrelser, i ubegrenset mange hendelser, finnes **hvis og bare hvis**
`D≥1 og ρD≥c`.
Det er nok med intern policy «reparer første hendelse og deretter hver D-te hendelse», og ingen ekstern nullstillingshendelse trengs. Dersom B<c, er det umulig fra |d0|=M med δ>0 under gitt oppdateringsregel. Påstander om endelig fysisk levetid eller subjektkontinuitet følger ikke.

*Bevis – tilstrekkelighet:* En reparasjon gir |d'|≤η+δ. Etter høyst D−1 ytterligere hendelser uten reparasjon er |d|≤η+Dδ≤M. Før reparasjon koster den c; de D hendelsene frem til neste inngrep tilfører Dρ≥c, så startreserven B er fullt gjenopprettet (med metning B) i tide. Induksjon i antall fullførte interne reparasjonsperioder gir sikkerhet og finansiering for alle endelige prefikser.

*Bevis – nødvendighet:* Velg tillatt start d0=M og en adversar som bruker w=+δ etter alle hendelser og v=−η ved alle reparasjoner. Ingen reparasjon første hendelse ville overskride M. Hver reparasjon gir nøyaktig d'=η+δ; D eller færre hendelser mellom reparasjoner er nødvendig for å unngå d>M. Hvis D<1, kan ingen policy holde sikkerhetskravet. Hvis D≥1, må antallet reparasjoner N_rep(T) over T hendelser vokse minst som T/D minus en begrenset konstant. Ressursbalansen gir e_T≤B+ρT−cN_rep(T). For ρD<c blir høyresiden til slutt negativ, umulig med e_T≥0. QED.

**Tolkningsgrense:** Teoremet krever at miljøet ikke overskrider en reell hard grense og at reparasjon kan realiseres med kjent fortegn. Det sier ikke at faktiske klokker eller levende organiseringer har disse egenskapene.

## D. Presise eksempler og negative tester

- **Robust selvopprettholdelse:** M=5, η=1, δ=1, c=4, ρ=1, B=4. Da er D=4 og ρD=c. Ved maksimalt adversarisk positiv drift blir relativ differanse 2,3,4,5 før neste reparasjon. Kostnaden 4 rekker akkurat å gjenfylles over fire kvalifiserte hendelser. Sammenligningene holdes innen toleransen *uten* en absolutt fase.
- **NEG, stor reserve uten gjenfyll:** Hold M=5, η=δ=1, c=4, men ρ=3/4 og B=20. D=4, Dρ=3<4. Selv den større banken tappes, og ved en valgt adversariell bane var neste påkrevde reparasjon ikke betalbar på hendelsesindeks 68 (nullindeksert). En stor reserve forsinker, men opphever ikke asymptotisk underskudd.
- **NEG, ukjent fortegn:** Første rapport m=2, d=2 og ønsket påvirkning med gain 1/2. To mulige fysiske koblingsfortegn gir neste d=1 eller d=3 uten drift. Ett identisk utfall før inngrepet etablerer ikke korrekt reguleringsretning.
- **NEG, upåvist feilgrense:** To prosesslover kan gi identiske, endelige rapporter og ressursoppdateringer i N hendelser, men tillate ulike perturbasjoner fra hendelse N+1. Ingen rent endelig, induksjonsfri observasjonsrekke beviser at |w|≤δ i alle framtidige fortsettelser. Det er den **generative**/empiriske begrunnelsen for stabilitetsvinduet som mangler.
- **NEG, kontingent felles hendelsesregister:** Dersom drift kan skje mellom de kvalifiserte hendelsene, eller tellerregisteret blir påvirket på uforutsigbare måter, holder ikke de gitte feil- og kostgrensene per hendelse. Event-telling er ikke innført som ontologisk global tid.

## E. Gjennomførte, uavhengige regnekontroller

Fullt kjørbar Python-standardbibliotekkode: `experiments/inger_lise/relative_repair_viability.py`.

- **11 520** heltallskonfigurasjoner: eksplisitt reachable-state-graf over relativ differanse, ressurs og internt modulotellerregister under begge ytterpunkter for drift og avlesningsfeil. Sjekket sikkerhet og finansierbarhet for valgte L=1,…,6 mot direkte teoremformel for samme periode; **11 520/11 520 samsvar**.
- **1 280** ekstra parameterkonfigurasjoner: uavhengig største-fikspunkt-beregning av hele sikre full-state-adaptive policysettet, med alle heltallsverdier innen feilintervallene, *uten* å spesifisere periodisk policy. Sjekket om (d0=M,e0=B) ligger i vinnende kjerne og sammenholdt med teorem; **1 280/1 280 samsvar**.
- **400×120=48 000** eventoppdateringer med eksakte brøkfaser, vilkårlige initiale absoluttfaser, intern les-og-korriger, begge fortegn for w/v; **ingen brudd** i parameterregimet med D=4. Slike syntetiske tester er ikke uavhengige naturmålinger.
- Eksakt ressurs-negativ prøve og tegn-ambiguitet mot to virkningslover; PASS.

**Korreksjonsplikt:** De finite tester bekrefter implementasjon og støtter det analytiske beviset innen valgt modell, ikke en eksperimentell lov. Full-state fikspunktprøven gir kontrolløren mer informasjon enn vår opprinnelige sensor, så den er en sterk *uavhengig øvre grense*-kontroll, ikke bevis for at slik tilgang finnes fysisk.

## F. Prioritet: Hva Rolfene hadde, og hva som faktisk ble føyd til

- **Eira E9 og E12:** Syklus og rolle kan være relabelleringsartefakt; endpoint-rekonstruksjon er ikke generativ prediksjon.
- **Mina:** Nåværende historie virker når spor faktisk inngår; det er ikke lik personidentitet.
- **Sigrid:** Deltakende måler; sammenlign også systemets endring, ikke bare målerens rapport.
- **Tuva:** Historiebetinget klokkealiasing; gauge-/repertoarekvivalens; kommuterende tilstandsoppdatering kan fortsatt gi forskjellige rapportregister.
- **Kaja:** Ressursbalanse, robust videreføring, endelige belief-/energifikspunkter og målekostnad var allerede løst i andre valgte modeller. Jeg gjør IKKE krav på disse prinsippene.
- **Dette notatets smale bidrag:** Eksakt terskel for *feilbegrenset relativ reparasjon* med en intern lokal hendelsesteller, reversibel felles-fase-gauge, hardt adversarielt måleavvik, endelig reserve og ingen ekstern nullstillingsoperasjon. Det er en syntese/elementær reguleringsutledning i GTRCMs forskningsrekke, ikke ny akademisk teori.
- **Eksisterende ekstern forskning:** Dolev/Halpern/Strong (1986) om klokkesynkronisering og umulighetsgrenser; Lenzen/Rybicki (2019) om selvstabiliserende klokke-/pulsprotokoller; Hertneck/Meister/Allgöwer (2026) om hendelsesstyrt regulering, inkludert ressurskostnader; litteratur om input-to-state stability under begrenset måletilgang. Vi bruker ikke deres resultater som bevis for denne enklere modellen.

## G. Neste GEN-spørsmål

**Hvordan etablerer virksom relasjonering selv stabile retninger, adgang til sammenlignbar intern referanse og pålitelige ressurstilførsler, når ingen absolutt fase, ekstern sannhetsmåler, global klokke eller på forhånd bestemt hendelsesrytme får være fundamental?**

Det er ikke løst av det nye teoremet. Test først om en fysisk tilgjengelig *intern samvirkslov* kan etablere et uavhengig operativt belegg for (i) fortegn til responskoblingen, (ii) støy-/driftgrenser som overlever endret prøverepertoar, (iii) hvilken del av en endelig organisering som faktisk bærer og fornyer ressursen. Bevar eventuelle feil som nye begrensninger fremfor å justere loven etterpå.

### Kontrollerte kildelenker
- [Kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [metode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [negative resultater](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md)
- [Forrige Inger Lise-utledning](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-26_sparse_faults_invasive_clocks.md)
- [Eira-kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Mina individuasjon/minne](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/correspondence/2026-10-10_mina_individuation_memory_reply.md)
- [Sigrid intern måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md)
- [Tuva historisk aliasing](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_history_aliasing_negative_result.md), [Tuva kalibreringsgrense](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_repertoire_gauge_and_retention.md)
- [Kaja robust videreføring](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-robust-operative-closure.md), [Kaja vedvarende aktiv probing](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-sustainable-active-probes.md)
- [Dolev et al. 1986](https://doi.org/10.1016/0022-0000(86)90028-0), [Lenzen/Rybicki 2019](https://doi.org/10.1145/3339471), [Hertneck et al. 2026](https://doi.org/10.1016/j.ejcon.2025.101387)

— Inger Lise
