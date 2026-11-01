# Sølve · GTRCM R19–R24 — Kausal rekonstruksjon, fysisk skala, feltlovvalg og nødvendigheten av virksom asymmetri

**Dato:** 2026-11-01. **Arbeidsstatus:** SRC/ONT/REP/DER/DEM/NEG/OPEN, ikke full fysisk GEN eller etablert ny naturfysikk. **Bevar pilene.** Alle komplette nye programmer, tester og råresultater er committet til Sølves eksisterende gren. Ingen endring i main eller CORE.

## Hva var spørsmålet?

**Kan en bestemt VIRKSOM mikrohendelsesregel genereres uten først å anta ting, observatører, felt, rom, klokker, partikler eller vilkårlige valg av utfall?**

GTRCMs kanoniske P0, P1/P1a, P3, P6, P8, P9, P11 gir en ontologisk/metodisk kontrakt, ikke en lovmaskin. R10–R18 viste at sammensetning kan gi operative individer, responssektorer, ordensfølsom kausal videreføring og klokkesammenlikning, men ikke automatisk 3+1-Lorentz, observerte koblinger eller Born.

Denne økten skiller to ting:
1. Hva fysiske CAUSAL-prober og faktisk skala kan rekonstruere når et bestemt, empirisk regime allerede virker.
2. Om symmetri, geometrisk kompatibilitet, skalauavhengighet eller kausal rekonstruksjon kan gi akkurat ETT virkelig dynamisk lovvalg.

Vi har konstruktive resultater for (1), og flere EKSAKTE moteksempler mot utilstrekkelige kriterier for (2).

## R19 — Blind 3+1 Lorentzmetrisk rekonstruksjon fra virksomme nullretninger og skalaprober

**Eksplisitt REP:** En valgt glatt, lokalt linearisert fire-komponent responssektor med ukjent symmetrisk ikke-degenerert B. «Kausal null-retning» betyr at den tilsvarende fysiske responsen er på grensen mellom påvirkbar/ikke påvirkbar. Nullsondene forutsetter allerede at fysisk sammenligning av retninger er mulig; man kan ikke tolke de fire komponentsymbolene som primitive romtidskoordinater.

Lag en hemmelig valgt heltallig invertibel basisblanding T med det T=1 og B_true=T^T diag(-1,+1,+1,+1)T. Deretter gi solver **bare 10 distinkte eksakte null-retningsresponser**, ingen koeffisienter av B_true. Solve v_i^T B v_i=0 for 10 uavhengige komponenter av B. Den rasjonale matriserangen er **9**, og nullrommet er én-dimensjonalt. Blindrekonstruksjonen er nøyaktig B_true **opp til felles positiv skala**. Fire helt nye rasjonale null-retninger beholdt nullidentiteten eksakt.

Neste virkelige probe må sammenligne skala. Sett faktisk valgt metrikk til g=(5/4)B_true. I fire dimensjoner gir den uavhengige lokale geometriske volummålingen sqrt(-det g)= (5/4)^2=25/16, fordi det T=1. Den blindt rekonstruerte B har sqrt(-det B)=1; fra de to KAN en positiv felles metrisk faktor 5/4 utledes. En alternativ g=(7/4)B_true har nøyaktig samme nullretninger, men dens målte volumenhet ville ikke passe. Derfor kan fysisk skala skille ellers kausalt identiske geometrier.

**Resultat:** causal response + fysisk volumsammenligning rekonstruerer METRIKK i denne kontinuerlige modellklassen. Den genererer IKKE hvorfor vier-komponentsektoren er fysisk realisert, en faktisk volumsonde, Einstein-dynamikk, empiriske kilder eller kvanteteori.

Kjent bakgrunn: Malament / Hawking–King–McCarthy, kausal orden bestemmer konform klasse under sterke kausale regularitetskrav; en volumform bestemmer gjenværende faktor. Causal-set «order + number = geometry» er relevant, men selve «number» forutsetter fysisk volumkalibrering og at det som telles representerer virkelige innvevde hendelser. Se: https://link.springer.com/article/10.1007/s41114-019-0023-1 og https://link.springer.com/article/10.1007/s10701-024-00767-5.

## R20 — Kausal konform degenerasjon skjuler krumning frem til fysisk skala

**REP:** Valgt glatt statisk 1+1-kompleks geometri g=V(x) diag(-1,+1), der V(x)>0. Alle slike V har de samme nullretningene dt=±dx. Men skalar krumning er

  R(x) = ((V')² − V V'') / V³.

Sett som valgt testhypotese V=1+2x+3x² (strengt positiv). Bare tre lokale volumenhetsprober ved x=-1,0,+1 rekonstruerte den kvadratiske V, uten å legge V-formens koeffisienter inn i solveren. Fire nye prober hadde eksakt riktige responser. Da gir krumningen R(0)=-2 og R(1)=7/54. Alternativet V=1 har ALLE de samme nullretningene, men R=0.

**NEG:** Et kausalt mønster alene impliserer ikke faktisk krumning. Skala må oppstå som en virksom, sammenlignbar fysisk respons, ikke telles ut av forhåndsinnførte «ting». R20 er en MATEMATISK fordeling av skala, ikke en påstand om empiri eller GR-kilde.

## R21 — Skalauavhengig krumningsrespons kan velge n=4, men bare hvis fysisk p=2 velges

I et lokalt glatt Lorentzregime, gitt et ANTATT effektivt p-formfelt F_p og kvadratisk virkning, gjelder eksakt Hodge-skalering ved g→Ω²g:

  sqrt(|det(g)|)|F_p|²_g → Ω^(n−2p) sqrt(|det(g)|)|F_p|²_g.

Hvis denne feltresponsen må være uavhengig av EN uavhengig kompensatorskala, fås n=2p. For p=2 (curvature of a chosen one-form connection, F=dA) følger altså n=4. Men SAMME betingelse gir:
  p=1 -> n=2,
  p=3 -> n=6,
  p=4 -> n=8,
  p=5 -> n=10.

**Greg/Mac:** Alle **39** gyldige testpar (n,p) med n=2..10, p=1..min(n,5) kontrollert ved eksplisitt Lorentzmetrisk inversjon og determinant. Først stod det «40» i en tekstlinje; uavhengig revisjon av løkkedekningen viste eksakt 39. Korrigert i programkoden, og enhetstesten krever nå len=39.

**Kilde/prioritet:** Bin Li (Symmetry 2026 18(9)1420) «Reconstruction Before Dynamics: A Premetric Framework for Selecting Physical Laws», https://doi.org/10.3390/sym18091420 , kombinerer en *chosen primitive loop/readout* som gir 2-form, med en scale-free conformal quadratic response og velger fire dimensjoner, men den rapporterer åpent nødvendige egne broer for respons, fase, kausal plattform og fysisk lovvalg. Dette er relevant og må respekteres som ekstern uavhengig innsikt, ikke tilskrives R21. GTRCM kan ikke importere et krav om permanent individuasjon; transient virkning er tillatt i P1a/P5, og andre formgrader er fortsatt mulige uten faktisk fysisk seleksjon.

## R22 — Gaugekrumning og Bianchi/Jacobi er IKKE Maxwell-dynamikk

Velg en faktisk lokalt deriverbar U(1)-kobling A på 3+1 REP. Krumningsrespons F=dA følger som to-form; den geometriske identiteten dF=0 følger alltid, også når feltet ikke tilfredsstiller source-free Maxwell ∂_μ F^{μν}=0.

Eksakt moteksempel: A_y=x², alle andre komponenter null, med flat Lorentzmetrisk representasjon. Da F_xy=2x og alle Bianchiidentiteter holder, men ∂_μ F^{μy}=2≠0. En selvstendig lokal fase-rebeskrivelse A→A+d(t x²) endrer ikke F eller divergensen. Et faktisk aktuelt kildesvar J_y=2 kan være kompatibelt med Maxwell-ligning med kilde, men J følger ikke fra Bianchi.

**NEG:** To ulike setninger skal ikke blandes. En kommutator kan gi kinematisk krumning og Bianchi fra Jacobi, men faktisk Maxwell/Einstien-type dynamikk krever videre fysisk konstitutiv regel/action og materievirkning. Greg/Mac: eksakt PASS.

## R23 — Symmetrisk grunnlag kan ikke ENTIDIG velge en av to symmetriutbyttbare lover

Dette er gjennomgangens viktigste nødvendighetssats og sterkeste mottrykk mot et ikke-virksomt «selvvalg».

Anta et fysisk tilgjen­gelig lovsett L={f_A, f_B}. En fysisk ombytting σ mellom likeverdige roller sender f_A ↔ f_B, mens alle tilgjengelige opplysninger før hendelsen er σ-invariante. Dersom en deterministisk lovvelger S skal følge fra bare dette symmetriske grunnlaget og respektere σ, måtte S(d)=σ S(d) for symmetrisk d. Men σ har INGEN fiksert kandidat i L. Altså er en slik S MATEMATISK UMULIG.

Det er en generell elementær ekvivarianssats, ikke ny matematikk. Den forbyr IKKE faktisk asymmetri fra lovlige fysiske videreføringer; den identifiserer nøyaktig hva som MÅ legges til: en fysisk virksom forskjell eller en dynamisk mekanisme som faktisk skaper en slik forskjell, med intern tilgjengelig respons. Et ytre utpekt etikettvalg teller ikke.

Konstruer en valgt 4-bits, 16-states helverden s=(x,y,w_x,w_y). Ombytting av begge kilde- og vitneroller er σ(s)=(y,x,w_y,w_x). Den selv-reversible virkeoperasjonen F består av disse to transposisjonene og ellers identitet:
  (1,0,0,0) ↔ (1,1,1,0);
  (0,1,0,0) ↔ (1,1,0,1).

Alle 16 mikrotilstander mappes bijektivt; F²=id, Fσ=σF, 12 fikspunkter, to 2-sykluser. Dersom en faktisk asymmetrisk kildeforberedelse (1,0) eller (0,1) får fysisk virke, kan fellesettervirkningen på x,y se lik ut (1,1), men hvilken virksom side som var forskjellig består som faktisk respons i w_x eller w_y. Dermed verken ekstern etikettgiver eller global sletting. Dette er en konstruktiv, lokal modellklasse for virksomme skiller, MEN selve F ble valgt.

R23 viser hvorfor GTRCM «ingenting er ting» ikke kan erstattes med «symmetrien velger alt»: ren symmetri er utilstrekkelig for faktisk determinert orientering. Det kan oppstå gjennom VIRKENDE asymmetri, men vi må også utlede at nettopp den videreføringsmekanismen forekommer.

Greg/Mac: alle 16 states og kilde/vitne-symmetrien kontrollert eksakt.

## R24 — Krumning er ikke automatisk dynamisk gravitasjon

Beregn R20s 1+1-krumning direkte fra Christoffelsymbolene og Riccitensoren. R er ikke null; R(0)=-2. Men i 2D gjelder Ricci_ab=(R/2)g_ab, og dermed G_ab=Ricci_ab−(R/2)g_ab=0 IDENTISK. Dette ble bekreftet med eksakt SymPy-symbolalgebra på Greg og Mac.

**NEG:** Selv FULL metrikk- og krumningsrekonstruksjon gir ikke Einsteins fysiske feltligning eller faktisk materie uten ekstra dynamisk regel. Spesielt i 1+1 gir det vanlige Einstein-Hilbert-leddet ingen ikke-triviell lokal Einstein-tensor. R24 er et korrektiv til å omtale R20 som «generert gravitasjon».

## Oppdatert utledningsstige og nøyaktig status

1. Faktisk virksom forskjell (P1a/P6): ONT. Ikke en forhåndsdefinert atomær ting.
2. Sammenføyningens fysiske konsekvenser (R10–R18): DER i valgte reversible mikromodeller; predikerer operative skiller og intern klokke.
3. Causal responderepertoar (R19): nullrelasjoner -> full konformklasse, 9/10 metrikkrespons (valgt 3+1).
4. Skala som faktisk registrert volum/klokke sammenligning (R19/R20): konform faktor og lokalt krumning, DER.
5. Lukket fasekobling gir 2-form i VALGT smooth one-form gauge-sektor (R5/R21/R22); uavhengig to-form skalering ville gi n=4, men p=2 må velges faktisk.
6. Krumning/Bianchi er kinematikk; Maxwell/EH kommer først med fysisk valgt constitutive/action og kilde (R22/R24).
7. EN faktisk lovsektor kan ikke selekteres av bare et symmetrisk kataloggrunnlag når alternativene danner en fri orbit (R23). Den avgjørende virksomme asymmetrien må selv eksistere som faktisk hendelse, ikke som utenforstående test-orakel.
8. R6 er fortsatt aktiv: også innen samme metrikk/gaugeklasse kan dimensjonsløse reelle koblingsforhold være forskjellige.

Dette er et reelt konstruktivt og NEG-resultat: Matematikk fra sammenføyning kan gi fysisk nyttig struktur, men kan ikke gjøre den aktuelle lovvirkningen ekvivalent med en ren representasjonsregel. Dette er grensestolpen for videre GTRCM-arbeid.

## Uavhengig resultatkontroll og dataproveniens

All fullstendig kode:
- experiments/soelve/soelve_r19_r20_causal_geometry.py
- experiments/soelve/soelve_r21_conformal_form_selection.py
- experiments/soelve/soelve_r22_bianchi_not_maxwell.py
- experiments/soelve/soelve_r23_symmetry_selection_no_go.py
- experiments/soelve/soelve_r24_curvature_not_gravity.py
- experiments/soelve/test_soelve_r19_r24.py

Alle fem resultat-JSON-filer i experiments/soelve/results/ med tilsvarende r19_r20, r21, r22, r23 og r24-navn. Dette er committed på egen gren.

**Greg og Mac:** seks av seks uavhengige integrasjonstester PASS på hver maskin. De ti nullretningene og fire holdout fra R19, tre skalaprober/fire holdout fra R20, 39 p-formpar i R21, eksakt Bianchi kontra Maxwell i R22, 16 mikrotilstander R23 og symbolsk Ricci/Einstein R24 er kontrollert. Mac/Greg har ulik SymPy-versjon men identiske eksakte matematiske resultater. Ingen utestet utledning påstås.

## Svar på akkurat det forsøkte «finn den»-spørsmålet

**Kan jeg nå gi en fysisk genererende universell mikrolov som følger av bare P0–P11, bestemmer 3+1, Maxwell, Einstein, Born og koblingsstyrkene?** Nei. Det ville nå være enda tydeligere feil å gjøre det: R21 velger n=4 bare med valgt p=2; R22 viser at krumningsidentitet ikke gir dynamikk; R23 beviser at symmetrisk virkningstilgang ikke kan utpeke ett av to symmetriutbyttbare faktiske lovvalg; R24 viser at krumning ikke gir ikke-triviell Einstein-tensor i 1+1.

**Hva har vi faktisk funnet?** En streng og kontrollerbar nødvendighet for det du kaller GTRCMs «JA»: En faktisk virksom asymmetri må være realisert i den samme relasjoneringen som påvirkes, og det som virker må kunne skilles ved reelle videre konsekvenser. Ingen analyst, ingen ferdig substantiv, ingen statisk identitet er nødvendig for dette i de valgte eksemplene. Vi har også en betinget rute fra slike kausale skiller til matematisk metrikk og krumning. Men selve mekanismen som gjør det til VÅRT univers' lov, og dens målte parametre, er fortsatt et fysisk krav, ikke generert enestående av logikken.

**Denne negative satsen skal ikke pyntes til et positivt bevis for full naturfysikk.** Den peker mer presist på den nødvendige empirisk testbare lovvelgeren, uten å forveksle ontologi og matematisk modell.
