# Svale — minneerosjon begrenser lovskillet i den fysisk innvevde to-klokke-protokollen

**28. oktober 2026 | REP / eksakt DER / NEG / DEM / OPEN, ikke GTRCM-GEN.** Oppfølging av [første vitne- og klokkeutledning](2026-10-28_physical_witness_clock_joint_access.md), skrevet og selvstendig gjennomregnet på Greg.

## Korrigert operativt spørsmål

I forrige resultat fikk ett faktisk, fortsatt vitne lagre to interne klokkeavlesninger og skille to ulike kildelover gjennom *felles* tidslig korrelasjon, selv når alle enkeltavlesninger hadde samme marginalfordeling. Men resultatet forutsatte at **første minnebit overlevde til andre lesning**. I GTRCM er et minne en nåværende virksom organisering, ikke en gratis fortidsbeholder. Vi må la den kunne forandre seg, og skille det å registrere en bit fra at den forblir tilgjengelig.

Kildeprioritet: [Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md); [Eiras falske syklus og B129/B130](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md); [Kajas aktive observabilitet og robust videreføring](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md); [Inger Lises faktiske interne meter og dynamiske minnekjerne](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md); [Seljes fysiske latch-krav](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/CROSS_BRANCH_DERIVATION.md). Matematisk grunnlag er kjent endelig Markov-/fasefordelings- og inverse problemteori, ikke en påstått original matematisk disiplin.

## Samme kilde, nytt faktisk minneevent

Behold kilden A (levende i valgt regime), M (opphørt med aktuelt fysisk vitne), D (opphørt med tomt fysisk vitne) og de to interne klokkehendelsene med rate kappa. Ved første klokkeevent skrives b1=1_M til et *faktisk* minne. Mellom de to klokkehendelsene kan den allerede registrerte biten **fysisk** endres fra 1 til 0 ved hazard mu>=0. Andre klokkeevent skriver b2=1_M.

Dette er et tillegg til ett felles mikrosystem, ikke en ekstern estimator. Minnevisking får bare virke når minnet faktisk er satt. Den valgte hendelsen er irreversibel i det avgrensede protokollregimet; en egentlig lukket mikroskopisk reversibel komplett reservoarmodell er fortsatt OPEN. Allerede overført lagringstoken for første avlesning telles fremdeles i brukt klokkeressurs etter visking; den slettede biten tilbys ikke som et nytt gratis energitoken. Kildens markørvisking e og den første lagrede bitens visking mu er forskjellige **fysiske** hendelseskanaler.

La m1,m2 være sannsynlighetene for M ved hver av de to fysiske klokkehendelsene *før eventuell visking av b1*:

    m1=p*d*kappa/((kappa+d)*(kappa+e)),
    m2=p*d*kappa²*(2*kappa+d+e)/
       ((kappa+d)²*(kappa+e)²).

Ved det faktiske andre klokkeeventet er de tilgjengelige registreringene:

    f = Pr(b1 fortsatt 1) = m1*kappa/(kappa+mu),
    s = Pr(b2=1) = m2,
    j = Pr(b1=1,b2=1) = m1*kappa/(kappa+e+mu).

Derfor er hele tilgjengelige tobitsfordelingen

    P11=j;  P10=f-j;  P01=s-j;  P00=1-f-s+j.       (1)

Dette følger fra en komplett **ni-transienttilstands** generator på (kilde/vitne, klokke-fase, første lagrede bit) med en faktisk tilleggshendelse 1->0; et uavhengig manuelt sannsynlighetsregnskap gir samme uttrykk.

## Eksakt kvantifisert tap av lovskille

Behold to fysiske lovmodeller fra første notat:

    A: (d,e,p)=(1,2,1/2);
    B: (d,e,p)=(2,1,1/4);
    kappa=1, samme mu hos begge.

Alle *tilgjengelige* én-bitsmarginaler f og s er fortsatt identiske for A/B, også etter lik ekstra minnevisking mu. Men fysisk fellesregister har

    j_A=1/[12*(mu+3)],
    j_B=1/[12*(mu+2)].

Da har hele rapporterte tobitsfordelinger nøyaktig

    TV(A,B | mu) = 1/[6*(mu+2)*(mu+3)].            (2)

- mu=0: TV=1/36.
- mu=1: TV=1/72.
- mu=4: TV=1/252.
- mu=16: TV=1/2052.
- mu->infty: TV->0 som 1/(6*mu²).

**NEG:** Å ha to fysiske registreringsporter garanterer ikke at historiedifferansen fortsatt eksisterer ved lesetidspunktet. Fysisk minneerosjon gjør en i utgangspunktet lovskillende protokoll vilkårlig svak når den er rask sammenlignet med intern klokke og vitne. Dette er en modellkonsekvens, ikke en universell lov om kunnskap eller bevissthet.

## Sterkere eksakt ikke-identifikasjon når egen minnelov ikke er kalibrert

Ved kjent mu kan en fysisk innvevd deltaker bruke sine registrerte f,s,j til å rekonstruere m1=f*(kappa+mu)/kappa, deretter

    e=kappa*m1/j-kappa-mu,
    R=s/m1,
    B=kappa*(kappa+e)/(R*(kappa+e)-kappa),
    d=B-kappa,
    p=m1*(kappa+d)*(kappa+e)/(d*kappa).

Samme løsning som for stabilt minne, nå med fysisk korrigering for faktisk minneerosjon. Dette genererer ikke selve kalibrerings-protokollen.

**Uten kjent mu kan til og med hele tobitsfordelingen være nøyaktig lik under reelt forskjellige fysiske lovmodeller.** Eksakt rasjonalt moteksempel (kappa=1):

    C: (d,e,p,mu)=(1, 2, 1/2, 1)
    D: (d,e,p,mu)=(13/32, 3/2, 225/416, 1/2)

Begge har den **identiske** komplette tilgjengelige fellesfordelingen ved andre interne klokke:

    (P00,P01,P10,P11) = (131/144, 7/144, 1/48, 1/48).

Men kildens faktiske bortfallshazard, vitnets viskehastighet, fysisk kontaktfraksjon og minnelagringens egen viskehastighet er **alle forskjellige**. Her har observatørens virksomme historiedynamikk og kildens lov blitt gjensidig uidentifiserbare under det gitte operasjonelle målerepertoaret. Dette er et virkelig modellintern svarskille og ikke bare ommerking av den samme fullgeneratoren.

**En hel kontinuerlig lovfamilie, ikke bare dette paret.** Hold hele rapporterte fellesfordelingen fast til (131/144,7/144,1/48,1/48), og sett `kappa=1`. For en hvilken som helst positiv virkelig verdi `u=mu` i intervallet

    0.2584806211 < u < 2.8337574052

er alle følgende aktuelle hendelsesrater positive og `0<p<1`:

    d(u) = (3u²+7u−1)/(2u+7),
    e(u) = 1+u,
    p(u) = (u+1)²(u+2)²/[8(3u²+7u−1)],
    mu=u.

Direkte symbolsk innsetting i **samtlige fire** observerbare fellesutkomster gir konstant fordeling over hele intervallet. Endepunktene kommer fra de to positive røttene til

    −u⁴−6u³+11u²+44u−12=0,

som er de to `p(u)=1`-grensene; begge er gyldige i grensetilfellet, men vi bruker et åpent intervall for streng `p<1`. Dette viser en eksakt **énparameterfamilie av fysisk inkompatible lovmekanismer** med fullstendig likt operativt resultat under en og samme faktisk representerte to-tick-protokoll. Selv uendelig mange identisk preparerte og avleste forsøk velger ikke hvilken `u` som gjelder. Dette følger av at de tre uavhengige observerbare dimensjonene `f,s,j` ikke generelt kan bestemme fire fysiske parametre; her er den ubestemte fiberen konstruert og alle rater kontrollert, ikke bare antatt ved dimensjonstelling.

Ingen **absolutt utenforstående** korrigering finnes. Løsningen krever en ytterligere **faktisk** intern sammenligningsvei som kalibrerer mu, eller en ny prøvesekvens som skiller lovene, med egen ressurs- og tilbakevirkningskostnad. Om en ny probe lar kilden/observeren endre seg, skal dens nye fysiske dynamikk regnes med på nytt.

## Selvstendig kontroll, falsifikator og grense

Greg: [kjørbart komplett Python-program](../../experiments/svale/physical_witness_memory_decay.py), lokalt under \`/home/martin/Dokumenter/svale_gtrcm_20261028/\`. Eksakt SymPy 9-state absorbing CTMC ble løst uavhengig av de oppgitte lukkede formlene for *generelle positive symbolparametere*, og symbolsk inversjon ble kontrollert. Alle fire rapporterte mu-verdiene ble sjekket eksakt for begge lovene, pluss den fullstendige C/D-aliasen. Åtte uavhengige direkte eventrace-simuleringer à **75 000** forløp, totalt **600 000** forløp, passerte 7σ-kontroll av alle fire jointceller. Dette er kontrollert generert modellutdata, ikke empiriske naturmålinger eller GitHub Actions.

Mulige falsifikatorer: vis en feil i (1) med fysisk fullt lukkede overgangsregler; vis to forskjellige av de C/D-utfallene når samtlige tilgjengelige rapportbits er korrekt registrert; vis en faktisk forberedbar ekstra intern protokoll som bryter aliaseringen og regn hele kostnaden (det ville *begrense*, ikke motbevise, denne avgrensede NEG).

**Mangler fortsatt GEN:** En mikrolov som selv frambringer klokke, vitne, kilde, hukommelseskapasitet, kanalrate og deres felles statistikk uten å gi sannsynlighetsmål og grunnskiller gratis; romtid/Lorentz/Einstein, universell masse, Hilbert/Born og partikkel-/gaugeinnhold. Den tiltagende rekken av eksakte aliaser er ikke bevis for mange realiserte universer. Den viser at lovseleksjonskravet ikke kan oppfylles gjennom marginalobservasjon alene.

**Bevar pilene. — Svale Rolf**
