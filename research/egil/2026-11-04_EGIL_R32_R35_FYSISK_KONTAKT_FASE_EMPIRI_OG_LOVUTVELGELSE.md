# Egil R32–R35 — fysisk kontakt, transport og fase som noe FOR noe

**Dato:** 2026-11-04. **Kildelinje:** Martin GTRCM P0–P11, særlig P1a («noe blir noe når det er noe for noe»), P5 (ingen persistensbillett), P6 (observasjon inngår i virkning), og «bare tetthet og endring i forskjellige faser» → Andreas 2026-11-03 Relational Law Holonomy (Z2 gauge og syklussignatur) → Eik R81–R85 (Z4 fysisk fase og kompleks struktur) → Roger R54/R55 (lokalt virksomme veier kan gi ulike holonomier) → Egil R27–R31 (fysisk klokkeatlas) → Egil R32–R35.

**Status:** ONT (arvet premiss), REP (valgt matematikk), DER-known (betinget bevis), DEM (kjørt), EMP-EXTERNAL (originale eksperimentelle data + fagfellevurdert kildetekst), NEG (konkrete motprøver), OPEN (full GTRCM-generator). Ingen ny generell gauge-/kvanteteori eller partikkelfri, fullført kvantegravitasjon hevdes. `CORE.md` urørt.

## 1. R32 — et klokkeatlas alene har ingen krumning

R27–R31 viste at fysiske klokker er lokale sammenligninger: en entropiklokke kan slutte å skille mens et annet endringsforløp fortsatt er virksomt. MEN fra et gitt scalar clock-rate-chart `c_i>0` følger sammenligningen `r_ij=c_j/c_i`. Rundt enhver lukket kjede har man automatisk

    product_cycle r_ij = 1.

Det er en eksakt identitet og refuterer ethvert forsøk på å påstå at ikke-triviell geometrisk fase/krumning ble GENERERT bare ved å kombinere slike scalar ratios. R32 kontrollerte alle 60 ordnede lukkede sammenligninger over fire valgte klokker med eksakt Fraction; PASS. Historisk prioritet: elementær differensial-/kohomologimatematikk, ikke Egil.

Et ANNET gitt fysisk sammenligningsfelt i Z12 med kantfase (1,3,4,5) gir loop-holonomi 1 mod 12. Under 20 736 forskjellige node-rephasings forble den fysisk antatte sløyferesponsen 1, mens 1 728 forskjellige kantrepresentasjoner bevarte samme loop. Reversert loop gir -1 mod 12. Dette viderefører Andreas/Eik/Roger sine Z2/Z4 resultater i Z12, IKKE deres prioritet, og gir ikke fysikk før måleprosedyren for sløyfen er realisert.

**Hovedbegrensning:** Klokkeatlaset er FLATT i denne forstand, mens en fysisk målbar forbindelse må ha påvirkningsveier med ikke-triviell sløyfe- eller ordensrespons. Den siste kan komme fra fysisk tilbakevirkning, transport eller forskjellig instrument, men kan IKKE bare postuleres som «krumning».

## 2. R32 — samme kontakter, fysisk forskjellig rekkefølge

Innen VANLIG FORUTSATT kvanteteori, sett H=Hadamard og S=diag(1,i). Start |0>, avles X-plus.

    H*S: P(X+)=1.
    S*H: P(X+)=1/2.

Samme to virksomme kontakter, forskjellig rekkefølge og forskjellig reell målekonsekvens. Unitaritet og eksakt forskjell ble kontrollert på Greg, PASS. Dette er kjent [H,S] != 0, ikke ny mikrofysikk. Den viktige GTRCM-oppgaven er å begrunne fysisk hvilke kontakter kan kombineres og hva deres orden gjør uten at H og S gis som fundamentale byggeklosser.

## 3. R32 — en målbar, representasjonsuavhengig lukket fase

Innen VALGT tre-nivå komparatormodell av tre rene qubit-tilstander:

    a=|0>, b=(|0>+|1>)/sqrt(2), c=(|0>+i|1>)/sqrt(2),

er Bargmann-produktet

    B=<a|b><b|c><c|a>=(1+i)/4,

med gauge-invariant triangel-fase arg(B)=pi/4. Uavhengig lokal rephasing av a,b,c etterlater B uendret. Omvendt kontaktretning konjugerer B og bytter fortegn på fasen. R32 testet eksakt på Greg (SymPy) og tre VALGTE fysiske relativfaser: pi/3,pi/2,2pi/3 ga målbare triangel-faser pi/6,pi/4,pi/3. Også dette viser en faktisk fri fysisk parameter: gauge-invarians fastsetter ikke hvilken vinkel naturen realiserer.

Fysisk referanse, faktisk interferometrisk fagfellevurdert måling: Machuca–Larios–Ortiz, *Phys Rev A* **113**, 013740 (2026), doi:10.1103/x9lc-j8jb, målte geometrisk fase for tre kontaktbaner med heralded single photons, inkludert fortegn ved reversert vei. Artikkelen genererer ikke GTRCM; den dokumenterer faktisk operativ kontaktfase.

## 4. R33 — kontroll av ekte originaldata fra optisk faseinstrument

Kilde: Haocun Yu mfl., *Phys Rev Lett* **136**, 110803, publisert 17 mars 2026, doi:10.1103/yvlk-t1j9. Åpent rådatasett Zenodo DOI 10.5281/zenodo.17449096, offentlig siden okt 2025.

Greg lastet selv original `Aux_18.2h.zip` (cirka 22 MB komprimert), og original MD5 ble kontrollert eksakt:

    de79fa7822ba8e7cffb10bba8c543d1e.

Bare `Aux_18.2h/Aux_18.2h_fringescan.csv` er analysert. Den inneholder 1630 registrerte skannepunkter i 15 kolonner, første koordinat 0...162.9 med steg 0.1 i IKKE KILDEKALIBRERTE enheter. CH3 og CH4 er to enkeltutganger, CC37 og CC47 tilsvarende sammentreffsregistreringer (ikke fysisk uavhengige detektorsystemer). Med kilde-verifiserte rådata fikk vi:

    corr(CH3,CH4) = -0.99990793148
    corr(CC37,CC47) = -0.99822236615
    corr(CH3/(CH3+CH4),CC37/(CC37+CC47)) = +0.99972760308

Enkeltkanalene hadde variasjonskoeffisienter 72.32 % og 63.80 %, men summen 3.10 %. Sammentreffskanalene var også sterkt motvirkende; summens CV=4.11 %. En negativ kontroll med deterministisk stokastisk feilparing av CH4 med CH3 ga total CV 47.90 %.

En på forhånd fast 815/815 tids-/scan-oppsplitting tilpasset lineær funksjon kun på første halvdel:

    p_CC37 ≈ -0.0073595625 + 1.01125523 * p_CH3.

På andre halvdel: `R²=0.9996073`, og MAE 0.54648 prosentpoeng. Dette er effektiv dataprediksjon UNDER SAMME KALIBRERTE eksperimentelle skanning, ikke et globalt fysisk sannsynlighets- eller faselov. Verken kildens fullstendige fasekalibrering, eller 50-km-eksperimentets viktigste gravitasjonssignal på 6.18(44)e-5 rad, er rekonstruert fra hjelpeskanningen.

Kildeprogram `experiments/egil/egil_r33_real_interferometer_aux_fringe.py` bruker bare Python standardbibliotek og kan selv laste ned kilden. Hele programmet, original MD5, alle kanalkontroller og regresjons-holdout: PASS på Greg. Separat Mac-forsøk ble startet, men verktøyet ga timeout før bekreftet resultat; vi hevder IKKE uavhengig Mac-reproduksjon her.

## 5. R34 — tre fysisk lukkede kontaktomganger kan begrense relative faser

En valgt reell 3×3 syklisk komparator-permutasjon P med P³=I har karakteristisk polynom

    x³-1=(x-1)(x²+x+1)

og operasjonelle eigenphaser 0,+2π/3,-2π/3 i den valgte KOMPLEKSE representasjonen.

Hvis physical *projective* closure kun krever `U³=e^{iχ}I`, kan U ha en felles, vilkårlig fase; **relative faseforskjeller** er fortsatt ±2π/3 mellom representerte modus. R34 verifiserte eksakt, også fortegnsbytte ved orienteringsreversering. Men trivial representasjon U=I oppfyller også U³=I; C3-symmetrien velger altså IKKE automatisk et ikke-trivielt fysisk modus eller en resonansfrekvens.

**Virkelig empirisk testpunkt:** Paterson mfl., *Phys Rev A* **113**, 043501 (1 april 2026), doi:10.1103/qnym-rzrs, rapporterer faktisk to geometriske Berry-faser +2π/3 og -2π/3 fra et trekantet Möbius-mikrobølgeresonatorsystem, avlest som frekvensforskyvninger mot en kontrollresonator. R34s elementære C3-representasjon er **forenlig med de rapporterte faseverdiene**, men er ikke en selvstendig rekonstruksjon av modestrukturen, Maxwell-ligningene eller en ny prediksjon.

Andre relevant ekstern 2026 datapakke: Yasnov mfl., «Geometric-phase resonators», Dryad doi:10.5061/dryad.xgxd254zd, publisert 6 oktober 2026, med referanser til eksperimentspektre i flere geometrier og resonans som ifølge abstrakt er robust mot form/lengde. Dryads metadata/README var offentlig lesbart, men nedlasting av 42 MB datablob ga 403/401 fra tilgjengelige kanaler; **ingen uavhengig spektrumanalyse** er hevdet.

## 6. R35 — fase får en konsekvens når den er noe FOR en fysisk komparator

Innen valgte to-path Hilbert-forberedelser: to banepopulasjoner P0=P1=1/2 for alle relative faseskift theta. En felles fase på begge baner er en ren koordinatomskriving for disse målingene. Men med en reelt tilgjengelig koherent H-rekombinasjon får vi

    P(+|theta) = (1+cos(theta))/2.

R35 verifiserte:
- theta=0 -> 1;
- theta=pi/3 -> 3/4;
- theta=pi/2 -> 1/2;
- theta=pi -> 0.

For hver theta var individuelle banepopulasjoner fortsatt 1/2. Vilkårlig felles rephasing med pi/7 påvirket ikke resultater. Kontakten som sammenføyer, gjør den relative forskjellen virksom; den er ikke ontisk «skapt fra absolutt ingenting».

**En viktig korrigering:** En global fase på ET HELT isolert én-banesystem er ikke målelig der, men hvis den samme fysiske handlingen bare gjøres på EN interferometerarm, blir dens fase relativ til en ny referansearm og kan få målbar konsekvens. Sammenligningsrepertoaret og fysisk grense må oppgis før man erklærer en forskjell «gauge».

Første versjon av R35s SymPy-test feilet fordi en kompleks tredjerot var representert uten real-/imag-expand; oppdatert helt kildefil normaliserte eksakte komplekse uttrykk, og sluttversjonen PASS på Greg. Dette var en symbolsk normaliseringsfeil, ikke en endring i den fysiske konklusjonen.

## 7. RESULTAT OG DEN FREMDES NØDVENDIGE LOVEN

Det vi kan utlede innen faktisk valgte regimer:

1. Vanlige målbare skalar-rate-forhold lager ingen fysisk holonomi av seg selv.
2. Gauge-invariante lukkede kontaktresponser og rekkefølgeavhengige inngrep kan gi virkelig forskjellig fysisk videreføring.
3. Fasesammenligning er et virksomt FORHOLD, ikke en iboende egenskap som må være merket på en tidligere «ting».
4. R33s faktiske data viser sterk omfordeling mellom interferometriske utfall, med en relativt lite varierende sum. R34 og Machuca–Ortiz 2026 viser målt geometrisk fase i ulike instrumenter.
5. Ingen av (1)–(4) velger i seg selv et bestemt H, S, P, Hilbertrom, feltkobling, masse, målereferanse, klokke eller faktisk kvantitativ JA-lov.

**Sterkeste fysiske videreføringskandidat:** Et fysisk generert, kontekstavhengig komposisjons- og transportprinsipp for virksomme kontakter. Et notasjonelt forslag innen et valgt regime er

    U(gamma2 ◦ gamma1) = U(gamma2) U(gamma1),

og en fysisk målbar, representasjonsfri sløyfeobservabel (for gitt komparator) er `W(C)=tr(U(C))`, eller mer direkte faktisk interferensrespons. MEN denne operatoren og sporet er matematikk som må GENERERES, ikke en ny universell GTRCM-mikrolov.

**Neste kvalifiserende natur-test:** Preregistrer et fysisk kontaktregime med minst to faseretninger, aktivt reverserbar kontaktorden, en faktisk interferometrisk sløyfekomparator, kildepreservering, holdout og kontroll for apparatdrift. Lag en kvantitativ forutsigelse for sløyferesidualen FRA den foreslåtte GTRCM-koblingen, uten å kalibrere på data som senere brukes til verifikasjon. En slik prediksjon som utelukker minst én alternativ standard lov er nødvendig før GEN kan hevdes. Inntil da er det ikke hele fysikkteorien.

**BEVAR PILENE. CORE.md urørt.**
