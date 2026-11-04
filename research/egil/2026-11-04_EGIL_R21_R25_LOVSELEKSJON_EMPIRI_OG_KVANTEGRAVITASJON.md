# Egil R21–R25 — Leter etter den faktiske fysiske videreføringsloven

**Dato:** 2026-11-04. **Proveniens:** Martin Tømmerstigen, GTRCM P0–P11 og presiseringen «bare tetthet og endring i forskjellige faser; vi undersøker ikke persistens» → Roger antibygging → Eik R67/nyere phase-arbeid → Egil R14 (faktisk kontakt), R15 (samplingsfase), R16–R20 (Madelung, Wallstrom, samvirke, relativt mål) → Egil R21–R25.
**Gren:** `research/egil-r21-phase-law-selector-2026-11-04`.
**Påstandsstatus:** ONT (Martins arbeidspremiss), REP (valgt representasjon), DER (betinget matematikk), DEM (kjørte eksakte forsøk), EMP-EXTERNAL (faktisk publisert eksperiment), NEG (konkret moteksempel), OPEN (naturens lov). Ingen genuin GEN av komplett GTRCM-fysikk hevdes. Ingen endring av `CORE.md` eller andres grener.

## 1. Hva er ikke loven?

P0 innebærer ikke «ingenting blir noe». P1a er «noe blir noe når det er noe for noe», uten ferdig observatør, grenser eller krav om persistens. To relativt virksomme endringsforløp kan individuere den sammenligningen som gir dem navn. «Tetthet» kan heller ikke være en absolutt primitiv: R20 viste at `rho*dmu` kan være invariant ved endret mål mens `rho` varierer. Fase og hastighet krever fysisk tilgjengelige sammenligninger, ikke en masterklokke.

R21–R25 undersøker HVILKEN KVANTITATIV fysikk som følger hvis vi i neste steg antar bestemte operative krav. En beskrivelse av skilleevne er ikke enda en unik videreføringslov, og mulige hendelser er ikke identisk med fysisk JA.

## 2. R21 — additivt samvirke innsnevrer Fisher-formen

Valgt REP: `rho>0` på et allerede gitt mål-/romregime, score `grad log rho`, `s=|grad log rho|²`; en lokal korreksjon `rho*f(s)`. For uavhengige, faktoriserte fysiske kontaktregimer med ortogonale sammenligningsretninger er `s_AB=s_A+s_B`. Krev nå **punktvis** separasjon ved komposisjon:

    f(a+b)=f(a)+f(b),  a,b>=0.

Hvis f er kontinuerlig, gir Cauchys funksjonalligning f(s)=kappa*s. Dermed fås form `kappa * integral rho*|grad log rho|²` = Fisher.

Dette er en BETINGET formunikhet, ikke en demonstrasjon av at GTRCM faktisk genererer alle forutsetningene. Fysisk uavhengighet, lokalt kvadratisk score-argument, punktvis additivitet, valgt mål og gradientmetrikken er tunge premisser. Selv kappa forblir fri.

Eksakt test med p=(1/4,3/4), tangent v=(1/8,-1/8), score=(1/2,-1/6), s=(1/4,1/36):
- f(s)=s: enkel komponent 1/12, samlet produkt 1/6, rest 0.
- f(s)=s²: enkel 7/432, samlet 5/108, rest 1/72.
- f(s)=s³: rest 7/864.
- s^4 og s^5: også ikke-null rest.

Program `experiments/egil/egil_r21_fisher_composition_test.py` PASS på Greg, eksakte Fraction-brøker.

Tidligere kjent fysikkgrunnlag: Reginatto (1998), https://doi.org/10.1103/PhysRevA.58.1775 (med erratum); Hall & Reginatto (2002), https://doi.org/10.1088/0305-4470/35/14/310. Unikhet er ikke en ny prioritet fra Egil.

## 3. R22 — samme fysisk virksomme tilstand må gi samme konsekvenser

Valgt 2-nivå Hilbert-REP og en bestemt normbevarende, men ren-tilstandsavhengig lov `H(psi)=g*<sigma_z>_psi*sigma_x`. To prepareringsensembler Z={|0>,|1>} og X={|+>,|->} (50/50) beskriver samme reduserte `rho=I/2`, før noen forskjell i tilgjengelige prep-etiketter er innført.

Under denne ikke-lineære rene tilstandsloven følger Bloch-derivert

    r_dot=(0, -2*g*z², 2*g*z*y).

For Z-ensemblet er `<y>_dot=-2g`; for X-ensemblet er `<y>_dot=0`, til tross for samme inngangs-rho. Ved g=1 og t=0.2 fant numerisk RK4:

    Z mixed Bloch y ≈ -0.3799489623, P(positive sigma_y)≈0.310025519
    X mixed Bloch y = 0, P(positive sigma_y)=0.5.

Program `experiments/egil/egil_r22_nonlinear_ensemble_signal.py` PASS på Greg.

Dersom fjernstyring gjennom standard entanglement/kvantemåling gir disse to X/Z-ensemblene, vil mottaker kunne oppdage fjernmålevalget uten en vanlig signalvei. Under de angitte forutsetningene er denne loven derfor uforenlig med ikke-signalering. Dette er et KONKRET Gisin-type moteksempel; ikke et bevis for at enhver tenkelig ikke-lineær formulering eller stokastisk modifikasjon er umulig. Ren tilstandsavhengig globalfase kan være ikke-lineært skrevet uten nye operative konsekvenser.

Eksisterende resultat: Simon, Bužek & Gisin (2001), https://doi.org/10.1103/PhysRevLett.87.170405. Gisin & Rigo (1995), https://doi.org/10.1088/0305-4470/28/24/030, drøfter modifikasjoner og stokastisk avlastning.

EMP-EXTERNAL: Et 2025 kryogent RF-eksperiment fant ingen forventet excess og rapporterte `|epsilon| ≲ 1.15e-12` ved 90 % konfidens for SIN spesifiserte elektromagnetiske ikke-linearitetparameter, https://doi.org/10.1103/gkg6-fqsc. Denne grensen skal IKKE brukes direkte som grense på R22s g uten en eksplisitt mapping av modell og instrument.

## 4. R23 — en fysisk diskriminerbar fase-respons

Valgt kandidat for en intensitetskanal med tre mulig sammenlignbare veier:

    J(open_paths) = |sum a_j|² + eta*|sum a_j|^4.

Med like reelle amplituder a=b=c=1 og faste, ikke-perturberte åpne-veier definér Sorkin I3 ved inklusjon–eksklusjon over alle tre åpne/lukkede valg.

Den kvadratiske intensiteten har I3=0 identisk (også for generelle komplekse amplituder). Den ekstra fjerdeordens korreksjonen gir ved reelle a,b,c

    I3=12*eta*a*b*c*(a+b+c).

Med a=b=c=1 følger **I3=36 eta**. eta=1/10000 gir 9/2500=0.0036 intensitetsenheter.

Program `experiments/egil/egil_r23_triple_phase_interference.py` PASS på Greg, symbolsk SymPy og eksakte Fraction-kontroller.

Dette er en FALSIFISERBAR lovfamilie innen nøye kontrollert responsregime, **IKKE** en GTRCM-utledning av eta ≠0. Uten fast amplitude, kilde/klokke, bakgrunn og virkelig lik apparatreaksjon ved alle åpne/lukkede valg er I3 ikke en Born-spesifikk test. Vanlig kvantefysikk med ikke-lineær optisk dynamikk kan gi I3≠0, https://doi.org/10.1103/PhysRevA.107.032211. Allerede rapporterte eksperimenter gir ingen robust avvikskonklusjon fra Born i standardiserte regimer: Jin et al. 2017 (spinn i diamant) https://doi.org/10.1103/PhysRevA.95.012107, ca 1e-3 normalisert skala; APS DAMOP juni 2026 konferanseabstract Sr88 atominterferometri https://meetings-archive.aps.org/damop/2026/w10/3/ (ingen statistisk signifikant Born-avvik, foreløpig abstract).

## 5. R24 — betinget gravitasjonsbro via lokal tilgjengelig horisont

Jacobson (1995) utledet Einstein-ligningen som tilstandsligning hvis lokal Clausius-relasjon, Rindlerhorisont, Unruh-temperatur og horisontentropi per areal antas.

    deltaQ = T deltaS, T=hbar*kappa/(2*pi), deltaS=eta deltaA.

Med Raychaudhuri-forandring i horisontalareal og null-null stressfluks følger

    R_ab k^a k^b = (2*pi/(hbar*eta))*T_ab k^a k^b.

For alle null k, plus lokal konservasjon/Bianchi, gir dette Einstein-type ligning med koblingsfaktor 2*pi/(hbar*eta) og integrasjonskonstant Lambda.

Velg `eta=1/(4*hbar*G)` -> 8*pi*G. Velg eta halvparten -> 16*pi*G. SymPy R24-kontroll PASS på Greg, inkludert 1+1-nullkontraksjonsillustrasjon.

Dette er kjent fysikk: https://doi.org/10.1103/PhysRevLett.75.1260, https://doi.org/10.1103/PhysRevLett.116.201101. Ingen generasjon av lokal horisont, Unruh, metrikksignatur, entropy-area, G eller faktisk fysisk likevekt fra Martins GTRCM P0/P1a.

## 6. R25 — den uomgjengelige empiriske Bell-motstanden

Enhver lokal, faktoriserende fasedensitet-modell med fritt valgte og forhåndsbestemte binære responses for fire måleinnstillinger gir |CHSH|<=2. R25 kontrollerte alle 16 deterministiske strategier og fikk |S|=2. Standard kvantekinematikk med entanglement gir S=2*sqrt(2) i den valgte innstillingen.

EMP-EXTERNAL: NIST-relatert, loophole-free Bell-test PRL 115 (2015), DOI https://doi.org/10.1103/PhysRevLett.115.250402, avviser lokalrealistisk forklaring under de eksperimentelle frihets-/separasjonsforutsetningene. Ny 2026 preprint https://arxiv.org/abs/2608.28190 rapporterer S=2.583 ±0.002 under sine spesifiserte postselection-/spacetime-kontroller; dette er en preprintpåstand, ikke her uavhengig avlest rådata.

Konsekvens: «Raskere og tregere tetthetsfaser» er IKKE i seg selv en forklaring på observerte kvantekorrelasjoner. En full GTRCM må produsere korrekt operativ komposisjon som bryter Bell-klassiske faktoriseringer uten å gi brukerdefinert fartsuavhengig overførbar signalering.

Program `experiments/egil/egil_r25_phase_bell_empirical_filter.py` PASS på Greg.

## 7. Hvor kom arbeidet reelt fram?

Tre GTRCM-kompatible **begrensninger** ble nå brukt sammen:

1. **Fysisk uavhengig komposisjon** begrenser lokale tetthetskorrigeringer til Fisher-formen INNEN lokal-score-ansatsen. Den bestemmer ikke den positive skalaen kappa, målmetrikken eller tids-/feltregimet.
2. **Operasjonell prep-ekvivalens og ikke-signalering** forkaster en konkret normbevarende, ikke-lineær ren-tilstandslov; dette begrenser mulige dynamikker, men Hilbertrom, steering og fysisk hva «samme tilstand» betyr er fortsatt forutsatt.
3. **Direkte målbare interferens- og Bell-responser** skiller klasser av mulige videreføringer og avviser enkle lokale faseforklaringer. Ingen empirisk støtte for eta≠0 ble dokumentert.

Dette bringer oss nærmere `hvilken fysikk er tillatt`, men er fortsatt IKKE `hvilken fysisk regel er faktisk tvunget av P0/P1a`.

## 8. Den skarpere neste oppgaven (ikke en rapportpåstand)

Velg ett regime med virkelig gjensidig påvirkningsadgang og fysisk kalibrert endring, ikke bare kodet input/ord, og prøv om:
(a) instrumentbasert samindividuasjon tvinger additivitet;
(b) de faktiske sammenligningsfaser genererer en fysisk, positiv sammensetnings- og sannsynlighetsstruktur;
(c) denne strukturen utelukker både klassisk lokal Bell-faktorisering og Gisin-signalerende ikke-lineæritet;
(d) en ikke-tilpasset, blind test predikerer minst én ny fysisk effekt.

Uten (d), og uten en forklaring på hbar, effektiv dimensjon, gravitasjons-eta, koblingskonstanter og global fasekonsistens, har vi en konsistent forskningsramme og betingede broer, ikke hele naturens fysikk.

**Bevar pilene. CORE.md urørt.**
