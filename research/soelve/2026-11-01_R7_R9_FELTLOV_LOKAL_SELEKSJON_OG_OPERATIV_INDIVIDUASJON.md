# Sølve — GTRCM R7–R9: Fra invariant geometri til feltlov, virksom lovendring og operative individuasjoner

1. november 2026. Status: SRC/ONT/REP/DER/DEM/NEG/OPEN. Dette er betingede modellresultater, ikke fullstendig empirisk fysikk. Andromeda, Newton, Born og Standardmodellens observerte naturparametre blir ikke påstått utledet. Ingen endring i GTRCM main eller CORE.

## Hvorfor vi bruker fire språk som kontroll
Norsk: «noe blir noe når det er noe for noe» og «virksom relasjonering» tvinger oss til å modellere reaksjonen som del av verdenen.
English: Operational distinction means differences in the consequences of real interventions, not merely different names in a theory.
Deutsch: Wechselwirkung means mutual interaction; when sources exchange stress they must satisfy a common physical accounting.
Français: Individuation/transduction concerns an event of differentiation, not necessarily a durable individual. Simondons transduksjon er historisk sammenligningsramme, ikke et utledningsaksiom.

Språkskiftene ble brukt til å formulere ulike motprøver: faktisk internt vitne, uavhengig holdout, felles kildebalanse og ingen krav om varig objekt.

## R7: Én effektiv geometri, to betinget utledede frie feltlover
Gitt antatt effektiv 3+1-Minkowski-kontinuum, differensierbarhet, paritetslike lokale kvadratiske to-derivative uttrykk, og et faktisk vektorfelt A_mu med gauge-symmetri A_mu -> A_mu + k_mu lambda, blir den eneste gauge-null kombinasjonen av k^2 A_mu A^mu og (k.A)^2: (a,b)=(1,-1) opp til felles skala. Dette er Maxwell-kinetikken, ikke en derivert elektrisk ladning eller Maxwell-kilde.

Gitt i tillegg et fysisk effektivt symmetrisk tensorfelt h_mu_nu og h_mu_nu -> h_mu_nu+k_mu xi_nu+k_nu xi_mu, velg fire fullstendige, Lorentzkovariante kvadratiske to-derivative termer:
  T1 = k^2 h_mu_nu h^mu_nu
  T2 = (k.h)_nu (k.h)^nu
  T3 = (k.h)_nu k^nu tr(h)
  T4 = k^2 tr(h)^2.
Krev eksakt kinetisk gauge-null K(k)G(k)=0. Det gir (a,b,c,d)=(1,-2,2,-1) opp til skala: masseløs Fierz–Pauli / lineær Einstein-Hilbert, et kjent fagresultat.

Greg SymPy 1.13.3 og Mac SymPy 1.14.0: gauge-nullrang 1/2 for vektor, 3/4 for symmetrisk tensor. Seks helt ubrukte momentum-forberedelser stemte eksakt i begge felt; feilaktige koeffisienter ble motbevist. Dette følger bare dersom de valgte fysiske feltene og deres gauge-kontakter faktisk eksisterer; det er ikke generert fra P0–P11.

Ved lineært fysisk kildebytte ∂T_1=J og ∂T_2=−J krever felles masseløs spinn-2 gauge-konsistens (kappa_1−kappa_2)J=0. Ved aktuell, ikke-null utveksling følger kappa_1=kappa_2. Kilden og materieutvekslingen er antatt. Dette viderefører særlig Inger Lises betingede Ward-resultat, og følger ikke av R4 alene.

Full kjørbar fil: experiments/soelve/soelve_r7_maxwell_spin2.py
Rådata: experiments/soelve/results/r7_maxwell_spin2_constraints.json

Eksterne etablerte referanser: van Nieuwenhuizen 1973, DOI 10.1016/0550-3213(73)90194-6, og Heisenberg mfl. 2026, https://onlinelibrary.wiley.com/doi/full/10.1002/prop.70126; de Rham, Massive Gravity, https://pmc.ncbi.nlm.nih.gov/articles/PMC5256007/.

## R8: Konstruert fysisk lovendring uten analytiker som kårer vinner
Fysisk fulltilstand S=(A,B,L,R,M,C), seks bits: to lokale kildebit, en faktisk aktuell responslovsbit L, en fysisk naboreferanse R, et fysisk skrivbart spor M, og et midlertidig kontaktregister C.

Én globalt reversibel, men lokalt komponert mikroseksjon:
1. C ^= A; C ^= B. Den aktuelle forskjellen A XOR B virker inn i kontaktregisteret.
2. Hvis C=1, utfør M ^= L; L ^= M; L ^= R, alle reversible og fysisk gjensidige registrerings-/responskontakter.
3. C ^= B; C ^= A, slik at kontakten kan reverseres med samme fysiske deltakere.

For faktisk preparert M=C=0:
 - A XOR B=1: L'=R og M'=gammel L.
 - A XOR B=0: hele tilstanden uendret.

Derfor kan faktisk kontakt gjøre en lokal responslov lik en allerede aktuell naboreferanse uten et eksternt maksimeringskriterium. Den tidligere lovens skille er fortsatt til stede i M eller i korrelasjoner. Ingen implisitt krav om at den nye L må vedvare.

Exhaustiv kontroll av ALLE 64 fulltilstander: 64 forskjellige utganger, 64 korrekte inversjoner, 40 fikspunkter og åtte 3-sykluser; hele oppdateringen har periode som deler 3. Den bevarer full mikrotilstandenes skille, men den observerte underdelens lov kan fremstå som selektert. Greg og Mac: hver fire av fire unittest PASS. Uavhengig Wolfram bekreftet {64,40,8,True} for bijektivitet, fikspunkter, sykluser og tredjegangs-identitet.

Generell matematisk grense: En bijeksjon kan ikke sende K opprinnelig forskjellige fulle fysiske tilstander til én og samme fulle sluttmikrotilstand. Hvis lokal observert lov og alle andre offentlige responser er like, må uobserverte, fysiske muligheter eller korrelasjoner fortsatt kunne skille de K opprinnelsene. For uniforme motprepareringer krever dette minst log2(K) bits skjult informasjonskapasitet. Det trenger ikke finnes et vedvarende separat minne; korrelasjon er nok. Dette er reversibel beregning av kjent Bennett-type, ikke et nytt universelt fysisk teorem. Landauer varmekost må IKKE hevdes uten faktisk termisk resetmodell. Finitte fullverdens-permutasjoner kan ikke produsere et ekte irreversibelt globalt attraktormål alene.

Grense: XOR-regelen, kontaktberedskap og fysisk naboreferanse er valgt REP. Ingen empirisk GTRCM-generator eller numerisk konstant valgt.

Hele filer: experiments/soelve/soelve_r8_local_law_and_records.py; experiments/soelve/test_soelve_r8_local_law_and_records.py; experiments/soelve/results/r8_endogenous_contact_records.json

## R9: Den operative individuasjonen er mindre enn fullverdenens koordinatbeskrivelse
I R8 trenger selve modellen ikke seks separate «ting» i alle operative regimer. For et virkelig fysisk vitne, legg til et register W preppet til 0 og gjør en reversibel kontakt W'=W XOR kildebit. Vitnet har endret seg; ingen utenforstående passiv analytiker er nødvendig i den REPRESENTASJONEN. Etterfølgende evne til å undersøke eller kontrollere flere registre er en egen valgt fysisk kapasitet.

Eksakt Nerode-lignende raffinering av de 64 aktuelle fulltilstandene:
  Kun F og L-vitne: 5 dynamisk lukkede observerbare forløpsklasser.
  F + lokal fysisk bitflipp på de involverte registrene + L-vitne: 8.
  F + samme kontrolltilgang + L/R-vitne eller L/A-vitne: 16.
  Med vitne L/A/R: 32.
  Med vitne L/A/B/R: 64.

Under alle valgte lokale flip-kontakter og ett L-vitne er den eksakte MINSTE lukkede trebitsrepresentasjonen:
  (L, V, T) = (L, R XOR M, A XOR B XOR C).
Hvis T=1 er neste (L,V,T)=(V,V XOR L,T). Hvis T=0 er tilstanden uendret.
Dette ble direkte bevist på alle 64 fullmikrostater og med eksplisitte reverserbare vitner. Greg og Mac hver 3/3 tester PASS.

Dette viser noe presist om «noe for noe»: Fullsystemets etiketter kan skjule at bare tre kombinerte responser er operativt nødvendige for akkurat det aktuelle repertoaret, og ved nye fysiske vitner kan ytterligere forskjeller bli virksomme. Individuasjon er her en dynamisk ekvivalens gitt handlinger, ikke en partikkel eller et persistencekrav.

Hele filer: experiments/soelve/soelve_r9_operative_quotient.py; experiments/soelve/test_soelve_r9_operative_quotient.py; experiments/soelve/results/r9_operative_quotient_results.json

## Kritisk fysisk grense
At vi valgte en mulig mikroverden med lokal XOR-logikk er ikke nok til å velge VERDENS ene grunnlov. R6 på samme Sølve-gren beviste at samme felles Lorentzform og samme gauge-konsistens tillater fysisk ulike dimensjonsløse boost/fase-forhold 2/3 og 4/3. R8 demonstrerer at lokal lovendring kan skje gjennom fysisk forskjell uten gratis sletting; R9 demonstrerer at operative individer avhenger av virksomme fysiske prober. Verken resultat innebærer at faktiske naturkonstanter allerede er tvunget av P0–P11.

## Direkte svar — ikke et uferdig «neste problem»
Hvorfor velger virkeligheten en faktisk lov?

En lov virker ikke fordi den er matematisk mulig. Den er faktisk når bestemte lokale relasjoneringer gjennomføres og deres konsekvenser selv påvirker andre deler av den samme virkeligheten. R8 gir ett KONKRET, REVERSIBELT eksempel der kildeforskjellen faktisk endrer neste lokale responslov. Den tidligere differansen forsvinner ikke magisk; den blir del av en annen aktuell relasjonering. R9 viser at dette som en individuasjon er prøverepertoar-avhengig, uten behov for varighet.

MEN den konkrete fysiske mikrokontakten som gjør det, må selv finnes, og ingen av våre P0–P11 eller R1–R9 tvinger den unikt. Svaret på det mer omfattende spørsmålet er derfor: Vi har funnet en konkret mulig mekanisme for INNVEVD operativt lovvalg og dens informasjonspris, men vi har ikke dedusert hvorfor akkurat den mekanismen, eller Standardmodellens og gravitasjonens målte koblinger, er naturens faktiske. En full teori må generere dette valget, ikke bare sertifisere en valgt responsstruktur.

## Attribution / prioritet
Eira: primær PDF med B129–B131 og klokkelesninger fra forrige økt. Alda: probekongruens etter tillatt intervensjon. Sigrid: Fisher-klassisk kontra kvadratgeometri og antatt felles Einstein-Q-ball. Inger Lise: betinget universell gravitasjonskobling. Selje/Truls: endogene, men valgte fysiske reaksjonsporter og finite bad-involusjoner. Sølves nye R7/R8/R9 er de konkrete sjekkbare grenovergangene her, ikke matematisk prioritet over Maxwell/Fierz–Pauli/Bennett.

Eksternt: C.H. Bennett 1973, DOI 10.1147/rd.176.0525; Stanford Encyclopedia of Philosophy https://plato.stanford.edu/entries/information-entropy/; Simondon bakgrunn https://www.simondon.fr/site/content/biography; Bérut mfl. Nature 2012 https://www.nature.com/articles/nature10872. Landauer k_B T ln 2 er bare relevant ved en fysisk termisk reset-prosess, ikke i denne XOR-simuleringen.
