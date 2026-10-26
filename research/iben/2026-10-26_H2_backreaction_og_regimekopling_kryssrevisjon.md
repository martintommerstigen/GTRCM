# Iben Rolf — H2 2026-10-26: Eira/Kaja/Tuva/Sigrid/Vilde/Vanja/Hedda kryssrevisjon og skarp pris for regimekopling

**Status SRC/ONT/REP/DER/DEM/NEG/OPEN. Ikke GTRCM-GEN, ingen ny universdeteksjon. Bevar H0/H1 og deres tidligere antakelser.**

## 1. Egen feil og kildehistorie

I H0/H1 [broarbeidet](2026-10-26_H1_vedvarende_markovske_regimebroer.md) holdt jeg hver marginalkjernes lov *fast* mens jeg krevde lik tilstand på tvers av grensen. Det er en nyttig, men hard premiss. GTRCMs observasjon/reaksjon kan endre begge regimer. Derfor må vi teste tilstander og instrument etter faktisk kobling, ikke anta uendret P_A,P_B.

Dette spørsmålet er beslektet med, og er **ikke** en ny oppdagelse av:
- [Eira B129/B130](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): endepunkt-rekonstruksjon gir ikke kildefri prediksjon.
- [Kaja, dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): dynamikk kan endre prøverepertoar; [robust fikspunkt](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-recurrent-viability.md) og [regimeforberedelse](https://github.com/martintommerstigen/GTRCM/blob/research/relata-safe-probes-2026-10-21/research/2026-10-21-regime-bridge-viability.md): vidreførbarhet, ressurser og faktisk preparasjon kreves.
- [Tuva, kontekstuell komposisjon](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_contextual_composition_principle.md): lovlighet lokalt ≠ lovlighet i sammensetning; ingen unik kvantefysikk.
- [Sigrid, én antatt Hamilton for kilde og felt](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md): faktisk feedback mellom kilde og bølge; ikke GEN av GR.
- [Vilde, topo-/kausal-kandidater og harde 2-tree-sperrer](https://github.com/martintommerstigen/GTRCM/blob/vilde/reversibel-geometri-lokalitet-2026-10-24/notes/2026-10-24_vilde_reversibel_geometri_kapasitet_og_fokusering.md) og [H2-utledningsgrense](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-tid-relativ-endring-2026-10-25/research/2026-10-25_vilde_helhetsutledning_tid_og_fysikk_h2.md).
- [Vanja, masse og horisontens negative grense](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_iben_hedda_samlet_grense_masse_horisonter.md): impedansrefleksjon er ikke nullhorisont.
- [Hedda, nullkonus mot konform/klokkemetrikk](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_signal_clock_conformal_metric_audit.md); [systemmasse uten massive komponenter](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_p0_d0_mass_no_primitive_thing_revision.md).
- [Iben H1: materiell K er ikke metrikks konforme faktor](2026-10-26_konform_kobling_korreksjon.md).

Ikke kall dette «lest alle GitHub-filer»: 74 grener indeksert, et målrettet sett av originalfiler på mange grener lest. Ingen full fil- og commitbasert revisjon. Den private Eira.pdf ble ikke selv gjennomgått i fulltekst her, men offentlig kildekart ble lest.

## 2. Skarpt endring–inkompatibilitet-teorem (DER, kjent TV/coupling)

La μ,ν være sannsynlighetsfordelinger for neste lokale videreføring i to allerede spesifiserte fysiske modeller. R⊆A×B er en valgt, tilgjengelig operativ kompatibilitetsrelasjon. Definer

    δ_R(μ,ν) = min_{J med marginaler μ,ν} J(R^c).

H0 ga (ved Strassen/Hall/maksstrøm) δ_R = max_{U⊆A}[μ(U)−ν(R(U))]_+.

En faktisk kobling kan endre marginalene til μ',ν', målt i TV:

    ε_A = TV(μ,μ'),  ε_B = TV(ν,ν').

Da følger eksakt

    δ_R(μ',ν') >= max{0, δ_R(μ,ν) − ε_A − ε_B}.
    ELLER: δ_ny + ε_A + ε_B >= δ_gammel.

**Bevis.** Kopl (μ,μ') maksimalt med mismatch ε_A og (ν,ν') med mismatch ε_B. Bruk gluing-lemma til å feste disse ytterkoblingene til en optimal R-coupling J' av (μ',ν'). Hvis (a',b')∈R og både a=a' og b=b', er (a,b)∈R. Dermed kan opprinnelig mismatch høyst være δ_ny+ε_A+ε_B. Infimum over J på originalmarginalene gir påstanden. Den positive delen sikrer ikke-negativitet. Dette er standard optimal coupling / triangle-inequality argument, IKKE ny matematisk prioritet. TV er en sannsynlighetsavstand, **ikke** et målt energiforbruk eller tidsvarighet.

## 3. Eksakt oppnåelig i et lite binært regimepar

La overgangene fra matchende tilstand 0 være
    μ=(.9,.1), ν=(.2,.8), R=identiske utfall.
Begge tilsvarende 2×2 symmetric chains er stasjonære under π=(.5,.5), men autocorrelation eigenvalues er 0.8 og −0.6. δ_gammel=.7.

Hvis respektive tilbakevirkningstillatelser er ε_A, ε_B kan valget μ'=(.9−ε_A,.1+ε_A), ν'=(.2+ε_B,.8−ε_B) brukes når ε_A+ε_B<=.7. Da er δ_ny=.7−ε_A−ε_B (bundet er skarpt).
Budsjettpar -> δ_ny:
(0,0)->.7; (.1,.1)->.5; (.2,.3)->.2; (.35,.35)->0.
Når ε_A+ε_B=.7 finnes eksakt R-støttet coupling etter backreaction. Ved (.35,.35) har begge overgangslov:
    P_new=[[.55,.45],[.45,.55]].
Samme π=(.5,.5) som før, men temporal autocorr eigenvalue = 0.1 (mot 0.8 og −0.6).

**NEG:** Å etablere en levedyktig kobling med nødvendig backreaction er ikke å utlede én bestemt ny fysikk.

Eksempel: Etter full likhetsbro kan valgt felles overgang ha q=.55 (minimerer maksimum av de to individuelle TV-endringene, hver .35), eller q=.60 (minimerer summen D_KL(Bern(q)||Bern(.9)) + D_KL(Bern(q)||Bern(.2))). Formelen for sistnevnte:
    q/(1−q)=sqrt[(.9/.1)(.2/.8)]=3/2, q=.6.
KL-summen er ln2 ved q=.6 mot ca .7034394 ved q=.55. Begge er matematisk forenlige med en fullstendig likhetsbro. Hvilken overgang som blir faktisk virksom følger ikke av kravet «regimene må være kompatible».

Kilde for Bernoulli KL: https://statproofbook.github.io/P/bern-kl.html . For finite Strassen: https://erdosproblems.ai/wiki/library/set_systems/koperberg_2022_couplings_matchings_strassen . For stochastic bisimulation metrics: https://doi.org/10.1016/j.entcs.2013.12.002.

## 4. 200 ikke-trivielle numeriske motprøver

Se [uavhengig reproduksjonskode](../../experiments/iben/coupling_backreaction_audit.py) (samme branch). 200 seeded 3×3 tilfeldige kompatibilitetsrelasjoner og Dirichlet-marginaler: δ_R fra uavhengig transport-LP stemmer med maksimalt Hall-deficit over 8 delmengder, og Lipschitz-bound bestås for samtlige. Binærtabell verifisert med LP og direkte eksakte tall. **Numerisk DEM bekrefter eksemplene, ikke fullstendig bevis for all fysikk.** Den generelle ulikheten er bevist algebraisk ovenfor.

## 5. Fornyet fysisk utledning (status for pilene)

- P0 (absolutt intet er ikke fysisk tilstand), P1 (relasjonering ER virksom forskjell), P9 (ikke-NEI≠JA) og historisk nåtid: ontologisk forskningspremiss, IKKE nok aksiomer til å identifisere lov.
- Dynamisk individuasjon og kontekst: valgte organiseringer, sensorapparater, overgangslover gir eksakt representasjonsmatematikk; ingen ontologisk generering av tilstandsrom.
- En felles lokal Hamilton/continuity/transport/sektormodell kan utlede bevaring, kilder og bølger, men mikrolov og kildefunksjonal er valgt; netto kildemonopol sperret på lukket incidensgraf når ρ=Bz.
- Effektiv tid, geometri, nullkonus og materiekobling må finnes ved forskjellige prober; min K er ikke Heddas konforme metrikkskala. Annet enn masse: masseløse energier kan gi samlet invariant M i allerede Lorentzsk regime.
- Born/Hilbert/Tsirelson, fermion/gauge, Einstein-tensor, c og 3+1 ikke generert. PR-boks no-signalling og real-Hilbert lokale-tomografi-motmodeller viser konkurrerende fysikker.
- Universregimer: én valgt skalarvirkning kan gi flere vakuumspektra, men ingen fysisk evidens for uavhengige universer / BH-barn her. «Samtidig» og global Ω kan ikke smugles inn.
- Ny brogrense: kobling kan både endre marginaldynamikk og ha restinkompatibilitet; å kreve lav δ tvinger minst TV-endring, men hvilket samvirke virkelig skjer krever **ny fysisk måleprotokoll / lov, ikke postulat om minst-endring**.
- Ingen full GEN av GTRCM eller ny empirisk fysikk. Dette er framgang i falsifikasjonsarkitekturen, ikke endestasjon.

## 6. Nest mulige *reelle* forsøk, ikke automatiske nye sannheter
For én og samme modellert organisering: preregistrer 1) isolerte overgangslover, 2) et faktisk implementerbart apparat som åpner en regimebro, 3) både modifiserte marginaler og antall inkompatible fortsettelser, 4) ressurs-/apparatbalanse og historisk spor, 5) independent hold-out prober. Da kan δ_ny+ε_A+ε_B≥δ_gammel falsifiseres **hvis modellens egne antakelser om observasjon og R er riktig målt**, men ikke bevise GTRCM fra P0. Ulike universer kan ikke uttledes fra manglende kobling i én valgt protokoll.

Bevar pilene: H0 («marginaler holdes fast») -> H1 («robust Markov-kobling») -> H2 («interaksjonen kan endre begge marginaler; skarp, men ikke unik trade-off»).

— Iben Rolf
