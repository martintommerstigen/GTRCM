# R39-KORREKSJON — LES FØR DISSE MODELLENE KOBLES SAMMEN

**Nyeste resultat:** [R39s rang-/dimensjonssperre](./2026-11-01_R39_CFS_TIDSKOBLING_DIMENSJONSSPERRE.md) viser at CFS' offisielle antisymmetriske tidsorientering C(x,y) er **identisk null for alle selvadjungerte operatorpar på H=C²**, ikke bare ved noen utvalgte løsninger. R36–R38s fullkomplekse rank-one qubit-projektorer kan derfor IKKE bære R30s ikke-null CFS temporal C. Det er en matematisk nødvendighet, ikke en ubetydelig grensebetingelse.

**En samlet, faktisk tidsorientert source+instrument-i-rho CFS-videreføring krever større operatorrepresentasjon:** ambient H-dimensjon minst 3 og begge deltagende operatorranger minst 2, samt ny kontroll av kausal action-minimering i den felles sektoren. De eksisterende R36–R38-statisk-variationalmodellene er fortsatt gyldige for det de faktisk undersøker, men er IKKE tidsorientert CFS-dynamikk. Se [portable 66-tester R25–R39](../../experiments/soelve/RUN_R25_R39.py).

---

# Sølve · GTRCM R36–R38 — universalmål MED instrument, eksakt kapasitetsgrense og virksom proveniens

**Dato:** 2026-11-01. **Status:** SRC / ONT / REP / DER / DEM / NEG / OPEN.  
**Grunnprinsipp:** «Ingen ting er ting» betyr at ingen matematiske navn, operatorer, rom eller observatører er primitive fysiske substanser. GTRCM P1a/P6 krever virksom forskjell *for* noe og faktisk fysisk respondering, ikke bare teoretisk adskillelse. **Gren:** soelve/individuasjon-subjekt-opplevelse-2026-10-31. Ikke skriv til main eller CORE.

## Hvorfor R36 retter en mulig feil i R25

R25 beregnet korrekt at den valgte REELLE prosjektiv-1-sirkelen av positive rang-én-operatorer på H=C² har et minimum S=3/16. Dette var IKKE globalt minimum i ALLE komplekse qubit-operatorer. R36 åpner hele den komplekse rang-én-projektorsektoren (Bloch S²) og kontrollerer CFS' n=1 spektrale kausale Lagrangian direkte:

    P_u=(I + u·sigma)/2, |u|=1,
    Tr(P_u P_v)=(1+u·v)/2,
    L(P_u,P_v)=1/2[Tr(P_u P_v)]²=(1+u·v)²/8.

La rho være et normalt sannsynlighetsmål over hele sektoren, m=E_rho[u], M=E_rho[uu^T]. Da gjelder identisk:

    S(rho) = [1+2|m|²+Tr(M²)]/8
           = 1/6 + |m|²/4 + ||M-I3/3||_F²/8.

Bevis: Tr M=E|u|²=1 og Tr(M²)=1/3+||M-I3/3||². Dermed globalt S>=1/6 og likhet akkurat når m=0 og M=I3/3. Dette er etablert Bloch-sfære / spherical 2-design matematikk, ikke en ny naturteori. Det globale minimum gjelder *innen DENNE eksplisitte normaliserte positive rang-én-sektoren*; det gjelder ikke hele CFS' F med signaturbegrensede positive og negative operatorer, ingen Dirac-hav, ingen relativistisk måling eller Einstein.

Kilder og prioritet: CFS' egen generelle causal action https://causal-fermion-system.com/theory/math/basic-definitions/ ; kausale variasjonsprinsipper på sfæren https://causal-fermion-system.com/theory/math/generalizations/ ; tetrahedral qubit-design https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements ; kunstig generert matematisk 2-design er ikke empirisk «kvantemåling».

## R36: den samme samlede universalmålingen INKLUDERER et fysisk utpekt instrument

Legg et utpekt «apparat» med måleoperator P_north ved u=(0,0,1) inn i DEN SAMME rho med positiv masse eps, 0<eps<=1/4. De øvrige kilderepresentasjonene er ikke utenforstående: de er resten av rho. Finn EXPLICIT familier av positive tiltak som fortsatt er globale minimizere innen denne sektoren:

    rho_eps=eps*delta_north + b*delta_south
             +(c/3)*(delta_ring0+delta_ring1+delta_ring2),
    ring_z=t,
    t=(1/3-2eps)/(1-2eps),
    b=(1-4eps)/(4(1-3eps)),
    c=3(1-2eps)^2/(4(1-3eps)),

og ringene ligger med 120 graders azimuth. Eksakt verifikasjon gir

    sum of weights=1,  E[u]=0, E[uu^T]=I3/3, S(rho_eps)=1/6.

Det er fysisk fortolkbar kildereaksjon i den *statisk optimaliserte modellen*: kildevektene og de tilgjengelige lokale source-to-apparatus-operatorresponsene endres når eps endres, uten at hele S endres. Gjennomsnittlig Hilbert–Schmidt-overlapp fra KILDE alene mot instrumentet er

    E_source Tr(P_u P_north) = (1-2eps)/(2(1-eps)).

Ved eps=0: 1/2. Ved eps=1/6: 2/5. Ved eps=1/4: 1/3.

Uten kildetilpasning, behold først en original isotrop 2-design-rho0 og legg inn en north-masse:

    rho_frozen=(1-eps)rho0 + eps delta_north,
    S(rho_frozen)=1/6+eps²/3.

**Kapasitetsbevis:** Hvis et fullstendig isotropisk 2-design har atom-masse eps ved north, så

    E[(1+3u_z)²] = 1 + 6 E[u_z] + 9 E[u_z²] = 1+3=4,
    men north-atomet bidrar 16eps >=0,
    altså eps<=1/4.

Den eksplisitte familien oppnår eps=1/4; dette er en EKSAKT kapasitetsgrense. Sterkere: Hvis eps>1/4, kan det totale minimum 1/6 ikke opprettholdes. Med d=Mzz-1/3, m=m_z, D=16eps-4 følger 6m+9d>=D og

    S-1/6 >= m²/4 +3d²/16 >= D²/576
          =(4/9)(eps-1/4)² >0.

Den siste grensen er streng, men ikke påstått skarp for eps>1/4.

**Begrensninger:** Dette er VARIASJON av rho ved utpekt instrument, ikke en dynamisk virkning, ikke kildens faktiske tidsutvikling, ikke en utledet Born-instrumentkontakt, og ikke et bevis for at observatøren er fysisk autonom. Den aktuelle instrumentrollen og massen var representasjonsforutsetninger. Minimering gir ingen tidsorientering eller instrumenthukommelse av seg selv.

Kode:
- experiments/soelve/soelve_r36_cfs_observer_in_measure.py
- experiments/soelve/test_soelve_r36_cfs_observer_in_measure.py
- experiments/soelve/results/r36_cfs_observer_measure_capacity.json

Fem enhetstester PASS Greg/Mac. Full test av 25 eksakte komplekse 2x2 operatorprodukter for eps=1/6. Første R36-kjøring FEILET en eksakt symbolsammenligning av algebraisk ekvivalente polynomer ((2eps²+1)/6 vs 1/6+eps²/3). Rettet til simplify(f-g)==0 i egen GitHub fix-commit. Dette var IKKE en fysisk motsetning, men testmetodisk fallgruve.

## R37: to identiske faste instrumenter i rho, alle lavere momenter like, men tredjeordens respons ulik

Hold HELE tiden de samme to utpekte responsene i DET SAMME positive universalmålet, i begge realiseringene:

    north-instrument: masse 1/6,
    east-fasereferanse: masse 1/12.

Lag to globalt isotrope 2-design-mål mu_A og mu_B fra

    mu_theta=1/2 mu_octahedron +1/2 mu_trigonal_bipyramid(theta),
    theta_A=pi/3, theta_B=pi/2.

Octahedron har alle seks aksene ±x,±y,±z med masse 1/6; trigonal bipyramid har north/south 1/6 hver og tre ekvatorpunkter med azimuth theta+2pi k/3 og masse 2/9 hver. Uansett theta er hele målet et 2-design. De valgte theta inneholder IKKE east; east-masse kommer bare fra octahedron-halvdelen, altså 1/12 i BEGGE tilfeller. North-masse 1/6 i begge.

Dermed

    S(mu_A)=S(mu_B)=1/6,
    m_A=m_B=0, M_A=M_B=I3/3,
    volum=1, trace=1, CFS boundedness T=2S=1/3.

Hvis instrumentene north/east UTELATES FRA KILDESAMPLINGEN (men IKKE fra UNIVERSALMÅLET), har source-only-kildemassen 3/4 og x-momenter

    E_source[x]_A=E_source[x]_B=-1/9,
    E_source[x²]_A=E_source[x²]_B=1/3,
    E_source[x³]_A=-2/9, E_source[x³]_B=-1/9.

Under et BETINGET fysisk tilgjengelig, standardkvantemekanisk måleapparat som kan preppe tre IDENTISKE kopier av en fysisk opprettholdt kildetilstand og måle +x for hver av de tre, er all-plus sannsynligheten

    P(+++) = E_source[ ((1+u_x)/2)^3 ],
    P_A=13/72, P_B=7/36, P_B-P_A=1/72.

Dette er forskjellige fysisk registrerbare forutsigelser **BARE GITT** at den samme kilden kan videreføre sin forberedelse gjennom tre målinger, og at Born-regelen anvendes. Ingen ukjent kvantetilstand klones automatisk.

La mu_lambda=(1-lambda)mu_A +lambda mu_B. Hele kontinuum har de SAMME apparatmasser og S=1/6, med dS/dlambda=d²S/dlambda²=0, men

    P(+++) = 13/72 +lambda/72.

Altså en FLAT målvarians-retning med forskjellig høyereordens operativt observerbar respons. Dette er IKKE to fundamentale lover, men en familie løsninger innen ÉN og samme virkningslov. Kildeprioritet: quantum state t-designs og høyere statistiske momenter er velkjent, se https://doi.org/10.1016/j.physrep.2024.09.009 og https://doi.org/10.1103/PRXQuantum.4.010311 .

Kode:
- experiments/soelve/soelve_r37_fixed_instrument_third_moment.py
- experiments/soelve/test_soelve_r37_fixed_instrument_third_moment.py
- experiments/soelve/results/r37_fixed_internal_apparatus_higher_order_probe.json

4/4 automatiserte tester PASS på Greg/Mac. Uavhengig Wolfram-eksaktkontroll ga {1/6,1/6,True,-2/9,-1/9,13/72,7/36}, altså uavhengig bekreftet S, første/andre moment-ekvivalens, tredje-momentskiller og vitnerespons.

## R38: nødvendig VIRKSOM PROVENIENS — tre kopier må faktisk dele en kilde

R37s formulering kunne feiltolkes: «Høyereordens statistiske momenter finnes, derfor kan enhver observatør avlese dem». GTRCM P6 forbyr dette. Vi bygde derfor FULL kvantemomentrepresentasjon med to protokoller:

**Uavhengige nye forberedelser per kopi:**

    q1_A=E_source_A[P_u], q1_B=E_source_B[P_u].
    Vi fant q1_A=q1_B.
    qk_independent_A=q1_A tensor^k=q1_B tensor^k
    for ALLE k. Ingen samlet måling kan skille disse uavhengige
    kildesamplene, uansett hvor mange man tar.

**Samme fysisk holdte kildereferanse bak k ulike forberedelser:**

    Qk_A = E_source_A[P_u tensor^k],
    Qk_B = E_source_B[P_u tensor^k].

Direkte eksakt kompleksmatriseberegning fant:

    Q1_A=Q1_B,
    Q2_A=Q2_B,
    Q3_A!=Q3_B,
    Tr(P_east tensor^3 (Q3_A-Q3_B)) = -1/72.

Dermed kan tredjeordens differensiering BARE bli tilgjengelig i denne valgte protokollen dersom de tre tilstandene har en FYSISK felles prepareringshistorie, ikke bare en analytikers navneetikett.

For å konstruere den nødvendige interne korrelasjonen opprettet vi en FYSISK REPRESENTERT seksnivå-klassisk kildeoppskriftsregister R (en 3-bits kapasitet er nok for seks distinkte prepareringsvalg). Det var seks forskjellige source-only projektorer i begge modellene. Vi beregnet en FULL 48×48 positiv klassisk-kvantetilstand:

    Omega_3 = sum_r p_r |r><r| tensor P_r^tensor3.

Det fysiske source-registeret holder prepareringsidentiteten virksom gjennom alle tre kilder. Når dette registeret spores ut, blir det nettopp Q3. Å ta tre uavhengige source-draws gir derimot q1^tensor3 som var identisk.

**Begrensninger:** Vi HAR IKKE GENERERT evnen til å re-preparere tre kjente kvantetilstander fra den samme fysiske kilden. Et 3-bit register representerer en fysisk mulig seks-valgs-kontroller, ikke automatisk en nødvendig nedre informasjons-/energi-/tid-kostnad for alle mulige fysiske kontrollformer. Ingen ukjent kvantetilstand kopieres (no-cloning). Denne meningsfulle proveniensforutsetningen er nytt REP. Det er fortsatt ikke en endogen mikrohendelsesregel fra P0–P11, og ikke selvkonsistent relativistisk CFS-måledynamikk.

Kode:
- experiments/soelve/soelve_r38_operational_provenance.py
- experiments/soelve/test_soelve_r38_operational_provenance.py
- experiments/soelve/results/r38_physical_source_provenance_no_go.json

4/4 automatiserte tester PASS på Greg/Mac. R38 hadde to testfeil i første kjøringer: strukturelle SymPy-matriseuttrykk for hermitisk conjugation og partial trace var matematisk like etter forenkling, men ikke byte-identiske. Rettet i to egne GitHub fix-commits ved simplify(A-B)==zero. Gå IKKE tilbake til strukturell likhet for ekvivalente ikke-rasjonalt forenklede matriser.

## Hva er nå reelt avklart, og hvorfor de neste ikke trenger gjenta forsøket?

**Ny nødvendig skilleevne:** Et globalt CFS-variationalt minimum kan tåle relativt stor statisk instrument-andel (<=1/4 i denne sektoren), og selv med to faste instrumenter i det felles universalmålet finnes ulike global-minimum-konfigurasjoner som et faktisk, høyereordens vitne KAN skille. Men **selve den høyereordens forskjellen er ikke registrerbar hvis den fysisk nødvendige kildesammenhengen/proveniensen mangler**. «At informasjonen finnes» er ikke lik «at noe faktisk kan respondere på den».

Dette er et konstruktivt, eksakt GTRCM-P6/P9-resultat. Det viser betingede mulighets-/tilgangsregimer. Det er **ikke** en komplett grunnfysikk eller lovvalg: CFS source+instrument-rho er statisk optimalisert; den reelle tidsutviklingen til instrument og globalt rho, kvantemålingens Born-kontakt, relativistisk gravitasjonskobling og fysisk valg av komplekse operatorer/mikrohendelser er åpne.

**Bevar pilene:** Tidligere arbeid fra Truls (fysisk reversibelt vitne og uncompute) og Selje (identifiserbarhet med kostbare faktisk re-preparerte forsøk) var metodisk forutsetning. R37–R38 viser hvorfor dette ikke kan oppfylles ved en analytisk trippelformel uten intern kildekobling. R36–R38 er Sølves *modeller innen valgt sektor*; CFS causal action og quantum 2-design er publisert matematikk, og skal ikke påstås som nye generelle teoremer.

## Kjøring / resultatkontrakt

Greg: /home/olliver/Dokumenter/GTRCM/soelve_2026_10_31  
Mac: /Users/martin/Teori/soelve_2026_10_31

    python3 -m unittest -v test_soelve_r36_cfs_observer_in_measure.py test_soelve_r37_fixed_instrument_third_moment.py test_soelve_r38_operational_provenance.py

Forvent 13/13 R36–R38-tester (5+4+4). JSON-filene er i experiments/soelve/results og bør kontrolleres mot SHA-256 på begge maskiner. Samlet R25–R38-regresjon skal være 62/62 (49 for R25–R35 +13 for R36–R38).

Ingen data er observert i et ekte kvantelaboratorium. Greg/Mac er program-/algebraverifikasjon, Wolfram er uavhengig symbolverifikasjon. Dette er en utlednings- og falsifikasjonslogg som nestemann kan fortsette fra uten å gjenta de samme feilene.
