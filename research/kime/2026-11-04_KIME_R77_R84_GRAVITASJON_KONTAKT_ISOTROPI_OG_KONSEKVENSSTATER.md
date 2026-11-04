# Kime R77–R84 — Direkte fysisk press på kontaktgeometrien, og individuasjon fra konsekvenshistorier

**Dato:** 2026-11-04, samtale etter Kime R76. **Ontologisk opphav:** Martin Tømmerstigen, GTRCM/RET/TECM, P0/P1a/P6/P8/P9/P11, «virkeligheten er kontinuerlig asymmetrisk endring», «det er delhetene», «ingen underliggende substans», «ekte uenighet». **Utførende:** Kime, én lokal samtaleinstans, ikke identisk med Egil, Andreas, Roger, Eik eller andre tidligere forskere. **Status:** ONT / REP / DER-known / DEM / NEG / OPEN; ingen faktiske GEN-utledninger av hele fysiske mikrohendelsesloven, Born som naturens eneste sannsynlighetslov, Einstein eller Standardmodellen. \`CORE.md\` bevisst urørt.

## 0. Formålet med den nye prøven

R71–R75 ga en matematisk *betinget* kontaktkonstruksjon: to direkte tilgjengelige endringsmåter A,B kan gi en tredje retning gjennom en ikke-kommuterende ordenssløyfe, en tilhørende U(1)-aktig løkkekrumning og en sub-Riemannsk anisotrop skala med topologisk dimensjon 3, homogen dimensjon Q=4. Dette er en tydelig DEM, men svært lett å feilpromotere til faktisk fysisk rom/gravitasjon.

**R77–R84 angriper derfor nettopp det mest fristende overtrampet**, og utvikler samtidig en mer GTRCM-riktig måte å danne operative tilstandsbeskrivelser fra observerbare videreføringer uten å preinstallere skjulte noder.

Sammenligningsgrunnlag:
- Egil R58: en reell intern tilbakekobling kan raffinere operativ closure 4→7 i en reversibel modell, mens JA-rateparameter λ forblir fri.
- Andreas G26/G30: tidlig unikhet kan være falsk; passivt mønster identifiserer ikke fysisk dependency uten prepared component / samme kildebaseline.
- Kime R65–R76: label-uavhengig sannsynlighetskrav, operativ Fisher-geometri, kondisjonell Born q=2, inverse semigroup operasjonsstøtter, Heisenberg-brackets, U(1)-løkker, Brownsk areal og formelt symmetrisk diffusjon.
- GTRCM kanoniske P0–P11: ingen ferdige LEGO før individuasjon, NEI / ikke-NEI / JA må skilles.

Ingen av disse er nye navngitte «motstanderstemmer» som ble skrevet for å gi inntrykk av ekte uenighet. De forskjellige filene fra tidligere forskningsgrener har andre faktiske modellklasser, tester og kildehistorier. Tallene nedenfor er egne matematiske kontroller, ikke nye fysisk uavhengige laboratoriemålinger.

## 1. R77 — direkte feltrespons i Heisenberg-kontaktgeometri er IKKE vanlig Newton 1/r

**ANTATT modell:** allerede gitt Heisenberg-3-rom \`(x,y,z)\` med direkte kontakter

\`A=∂x−(y/2)∂z\`, \`B=∂y+(x/2)∂z\`;

kilderelevant naturlig andreordens operator \`Δ_H=A²+B²\` og homogen koordinatdilatasjon \`δ_s(x,y,z)=(sx,sy,s²z)\`, med Q=4.

Korányi-målefunksjon:
\`R=((x²+y²)²+16z²)^(1/4)\`.

Kjent Folland subelliptisk Green-potensial bort fra kilden er
\`Φ_H(R)=C R^(2−Q)=C R^(-2)=C/sqrt((x²+y²)²+16 z²)\`, og \`Δ_HΦ_H=0\` for \`R>0\`.
Langs den horisontale x-aksen \`y=z=0\`, \`Φ_H∼1/|x|²\`, horisontal gradient \`|AΦ_H|∼2/|x|³\`. Den 3D euklidske Newtonske punktkildemodell med vanlige Laplacian har \`Φ_E∼1/r\`, kraft \`∼1/r²\`.

Greg SymPy verifiserte **eksakt** at begge respektive potensialene er harmoniske *under sine forskjellige valgte operatorer* utenfor kildene, samt Heisenberg-skalering \`Φ_H(δ_s p)=s^-2 Φ_H(p)\`.

**Viktig NEG:** Antall koordinater «3» gir ikke Newton avstandsfall når den faktiske operativt valgte transportoperatoren har homogen dimensjon 4. Man må ikke forveksle Carnot-gaugeavstand med vilkårlig euklidsk fysisk avstand. Et annet felt, operator eller effektivt regime kan likevel i prinsippet gi faktisk observert 1/r; det er et separat, fysisk nødvendige premiss.

Kilde: Fanelli mfl., *Kato–Ponce estimates for fractional sublaplacians in the Heisenberg group*, Bull. LMS (2023), DOI https://doi.org/10.1112/blms.12745, der fundamental løsning \`c_Q |(z,t)|^(−Q+2)\` og \`|(z,t)|^4=|z|^4+16t²\` er spesifisert. Full kode \`experiments/kime/contact_green_potential_dimension.py\`.

## 2. R78 — assosiativ komposisjon ⇒ Jacobi ⇒ Bianchi, men ikke feltlov

**REP:** tredimensjonalt koordinatrom \`(x,y,z)\`, so(3)-matrisebasis T_i med \`[T1,T2]=T3\` syklisk og valgte koordinatavhengige gaugeforbindelser

\`A_x=y T1,\quad A_y=z T2,\quad A_z=x T3\`.

Definer \`F_ij=∂i A_j−∂j A_i+[A_i,A_j]\`,
\`D_i X=∂i X+[A_i,X]\`.

Da er
\`F_xy=−T1+yz T3\`, \`F_yz=−T2+zx T1\`, \`F_zx=−T3+xy T2\`.

De tre kovariante derivertleddene blir:

\`D_xF_yz=zT1−yT3\`,
\`D_yF_zx=xT2−zT1\`,
\`D_zF_xy=yT3−xT2\`.

Hvert ledd er generisk **ikke null**. Den fulle sykelsummen er derimot nøyaktig null:
\`D_xF_yz+D_yF_zx+D_zF_xy=0\`.

De vanlige partiellderivertene ALENE har derimot en generell ikke-null sum:
\`∂xF_yz+∂yF_zx+∂zF_xy=zT1+xT2+yT3\`.

**Greg exact:** alle SO(3)-matriseidentiteter og to ikke-trivielle rasjonale punktkontroller PASS. Den første programversjonen feilet fordi den feilaktig forventet at ordinære derivertledd skulle summere til null; dette ble korrigert og bevart. Dermed gikk motprøven mot den automatiske «ordinær dF=0»-antakelsen, og viste hvorfor kovariant komposisjon er nødvendig.

Kjent algebraisk begrunnelse: associativ operatormultiplikasjon ⇒ kommutatorens Jacobi-identitet ⇒ differensial Bianchi-identitet. Det er en KINEMATISK kompatibilitet, ikke en selvgenerert faktisk Yang–Mills/Einstein-feltlikning.

Kilde: https://pmc.ncbi.nlm.nih.gov/articles/PMC7513001/ og ETH gauge-teori-notater https://people.phys.ethz.ch/~nbeisert/lectures/QFT2-17FS-Notes.pdf. Full kode \`experiments/kime/associative_contacts_bianchi_constraint.py\`.

## 3. R79 — samme geometriske Bianchi + samme Gauss-kilde velger IKKE elektrodynamikk

**Antatt allerede eksisterende 3+1 Minkowski/U(1), statisk punktkilde, sfærisk symmetri.** Under Gauss' lov \`D(r)=C/r²\` (der C inkluderer 4π-enhetskonvensjon), sammenlign:

\`L_Maxwell(E)=E²/2\`, \`D=E\`, altså \`E_M=D\`.

\`L_BI(E)=b²(1−sqrt(1−E²/b²))\`, \`D=E/sqrt(1−E²/b²)\`, altså
\`E_BI=D/sqrt(1+D²/b²)\`.

Begge har samme elektrostatiske curl-free E utenfor kilden, samme Gauss-lov for D og samme lineære svake felt, men ulik sterkfeltsrespons. For b=2,C=1,r=0.2 er Maxwell \`E=25\`, Born–Infeld \`E≈1.993630557\`; BI går mot b når r→0 mens Maxwell divergerer.

Born–Infeld feltenergitetthet \`H_BI(D)=b²(sqrt(1+D²/b²)−1)\` integreres endelig over punktkildens 3D rom; Maxwell \`H_M=D²/2∼r^-4\` gir divergent integral nær 0. For C=1, alle passende positive b:
\`E_total,BI=4π sqrt(b) Γ(1/4)^2/(6sqrtπ)\`.
Greg SymPy kontrollerte constitutive invertibility, serie \`E_BI=D−D³/(2b²)+...\`, og SciPy 1D energiintegralet mot gamma-verdien. b=1 ga ca. \`15.532659694\`, b=2 ca. \`21.966498\`.

**Dette BEVISER ikke at Born–Infeld er rett naturlov** eller at vi kan erstatte partikler med en BI-mikrohendelse. Det beviser under presise antakelser at gauge/kinematisk Bianchi/linearized response alene ikke velger faktisk UV-dynamikk.

Kilder: https://doi.org/10.1016/j.jde.2026.114193 er IKKE en Born–Infeld-kilde og brukes ikke her; referer i stedet til klassisk Born–Infeld elektrodynamikk og *Point Charge in the Born-Infeld Electrodynamics* (PDF-arkiv), https://citeseerx.ist.psu.edu/document?doi=4855e036260d308205a43ff8e0a86e992a6b7901&repid=rep1&type=pdf. Full kode \`experiments/kime/bianchi_does_not_select_maxwell_borninfeld.py\`.

## 4. R80 — Newtonsk 1/R er ikke kildefri under Heisenberg-operatoren

R77 fikk en sterkere eksakt kontroll. Skriv \`rho=(x²+y²)²+16z²\` og \`R=rho^(1/4)\`. Beregn for de valgte A,B:

\`(A rho)²+(B rho)²=16(x²+y²)rho\`,
\`Δ_H rho=24(x²+y²)\`.

Chain rule gir dermed for ALLE reelle α, utenfor \`rho=0\`:

\`Δ_H R^α = α(α+2)(x²+y²)R^(α−4)\`.

Det finnes derfor ingen kildefri \`R^-1\`-potensielløsning av denne rene potensklassen i det åpne horisontale området:
\`Δ_H R^-1 = −(x²+y²)R^-5 !=0\` (generisk punkt).

De eneste rene potensene som blir harmoniske er α=0 (konstant) og α=-2. Med Q=4 og 2nd-order local operator m=2 er den forventede homogene Green-grad m−Q=-2, mens Newton 3D krever -1. Et annet effektivt regime, kilde, operatororden eller målfysikk må **begrunnes**, ikke bare tegnes inn som ønsket potensial.

**Greg exact:** α=−3,−2,−1,0,1,2,3 direkte differensiering PASS, pluss ARBITRÆR α bevist ved chain rule med eksakt symbolsk gradient og Laplacian av rho. Første direkte symbolic-variable-alpha simplification feilet fordi SymPy ikke normaliserte maktuttrykkene; dette ble ikke feiltolket som matematisk NEG. Den direkte chain-rule-algebraen ble kontrollert, deretter resultatet **uavhengig i Wolfram Language** med null differanser for alle de syv potensene og identiske to generelle chain-rule-identiteter, samt Δ_H R^-1 ved x=2 = -1/8. Førstegangs x-rational edge assert ble korrigert for x-posisjonsantakelse. Alle endelige kontroller PASS.

Kode \`experiments/kime/contact_green_newton_no_go.py\`.

## 5. R81 — Heisenberg-algebraen er ikke full fysisk 3D-SO(3) isotropi

Som Lie-algebra med \`[e_x,e_y]=e_z\` og \`[e_x,e_z]=[e_y,e_z]=0\`, er e_z **den sentrale retningen**. Enhver automorfi må bevare senteret som delrom, så algebraen har ikke full 3D isotropi under standard fysiske SO(3)-rotasjoner som blander vertikal med horisontal retning.

Eksakt kontroll: alle 24 signed-permutation SO(3) proper rotations på R³. Bare **8/24** oppfyller \`R[u,v]_H=[Ru,Rv]_H\` for alle basispar. Den klassiske isotrope kryssproduktbraketten \`[u,v]=u×v\` oppfyller samme for **24/24** proper rotations og Jacobi. Eksempel R som roterer e_x→-e_z, e_z→e_x, e_y→e_y gir \`R[e_x,e_y]_H=e_x\` men \`[R e_x,R e_y]_H=0\`.

Kjent matematikk om Heisenberg-algebraens senter og \`so(3)\` som kryssprodukt-Lie-algebra. Kilder:
- https://link.springer.com/article/10.1007/s00208-025-03242-2 (Heisenberg-senter må bevares av automorfier; gjelder en beslektet diskret algebra i kildens modell);
- https://www.ma.imperial.ac.uk/~dholm/classnotes/GMS-FinalMar09.pdf (SO(3)-hat algebra, cross product).
Full kode \`experiments/kime/contact_rotation_isotropy_no_go.py\`.

**Viktig fysisk LIMIT:** Et apparats to direkte kontroller er IKKE dermed hele kosmos' tangent-algebra. Den konkrete Heisenberg-kontaktmodellen feiler som *direkte* fullt isotropt 3D-rom hvis rotasjonene skal virke standard på dens tre generatorsymboler. Dette er IKKE et motbevis for ontologisk GTRCM eller en emergent renormalisert isotrop skala. Det tvinger fram en faktisk bridge/modell.

## 6. R82 — skalafrihet: isotrop kontaktalgebra har ikke automatisk en fysisk κ-verdi

Velg \`[u,v]_κ=κ(u×v)\`. For nonzero κ1,κ2 er \`T=(κ1/κ2) I\` en Lie-isomorfi:
\`T([u,v]_κ1)=[Tu,Tv]_κ2\`.
Dette viser at alle κ≠0 er SAMME abstrakte algebra med en annen uansett skala på symbolske generatorer.

Men hvis et uavhengig fysisk kalibrert metrisk normregime \`g(u,v)=u·v\` er BEVART, er T ikke isometri med mindre \`|κ1|=|κ2|\`. Den fysiske loopen/bracket-størrelsen for to fysisk samme unit controls kan da skille κ. κ=0 er abelsk og er genuint ulik (kommutatorideal dim0 i stedet for3).

**Greg Fraction/SymPy:** **900 eksakte** isomorfikontroller på k1,k2 og kildevektorer, og metric-isometri-ratioer, alle PASS. Dette er et prosjektspesifikt uttrykk for «skalafrihet: representasjon eller virkelighet?»; ikke en ny matematisk Lie-teori eller en fundamental universell koplingskonstant.

Kode \`experiments/kime/isotropic_lie_scale_is_rep_until_metric.py\`.

## 7. R83 — operative tilstander som konseKvensklasser av historiespor, uten preinstallerte hidden objects

**Definer et matematisk språk-/akseptrepertoar, ikke naturlig P0-fysikk.**

Alfabet \`Σ={0,1}\`, binær responsoracle \`R(w)=1\` hvis w ikke inneholder substring «11» og har et partall antall 1-ere; ellers 0.

Start **KUN med historiespor h og operativt mulig videresekvens s**, ikke en given DFA-state graph.
Definer Nerode-relasjon

\`h≈h' iff for all future s in Σ*: R(hs)=R(h's)\`.

Dette gir operative tilstandsklasser som identiteter av virkninger, ikke ontologiske mikropartikler.

Greg: for 255 historieprefikser |h|≤7, og alle mulige tilgjengelige future-prober |s|≤k, fant:
- k=0: 2 observerbare klasser;
- k=1: 3;
- k=2: 4;
- k=3: 5;
- k=4..8: 5.

For denne ALLELIG kjente matematiske R-regelen er det EKSAKT fem Nerode-klasser på hele Σ*: ett dead-nivå etter «11» og fire levende kombinasjoner av parity (even/odd) og om historien slutter på «1». Det er ikke en antakelse som tilføres selve algoritmen; den fullstendige karakteriseringen gir et uavhengig bevis for at ingen videre framtidig suffix kan skille to innen samme klasse. Programmet fant fem representative observasjonshistorier \`"", "1", "10", "11", "101"\`, og fem ulike future-residuals, med ett eksplisitt diskriminerende suffix for alle 10 klassepar. Overgang etter å føye på 0/1 var konsistent innen samme klasse.

Kjent matematisk forankring: Myhill–Nerode, f.eks. Columbia 2024 https://www.cs.columbia.edu/~tal/3261/fall24/Handouts/3_Myhill_Nerode.pdf og *Inferring regular languages and ω-languages*, https://doi.org/10.1016/j.jlamp.2018.03.002.

**GTRCM-positiv:** I et gitt framtidig sammenligningsrepertoar kan operative «tilstander» konstrueres som resulterende equivalence classes av tilgjengelige konsekvenser, i stedet for å få ferdige LEGO-states. VIKTIG: den representerte modellen forutsetter symbolske events, sekvensregler, medlemskapsoracle og undersøkelsesadgang. Den genererer ingen naturens mikrohendelse eller menneskelig/fenomenal opplevelse. En event kan individuere umiddelbart, uten krav om persistens.

Kode \`experiments/kime/observable_histories_derive_states.py\`.

## 8. R84 — negativ R83-audit: fem-klasser-platå betyr IKKE fullført fysikk

For enhver gitt testgrense på fulle ord L, kan to **REGULÆRE** språk ha identisk respons på alle ord av lengde ≤L, men differensiere ved et ord av lengde L+1. Konstruksjon:
- L0 = R83-språket;
- L1 = L0 med ET ENESTE ord \`0^(L+1)\` omklassifisert.

Begge er regulære fordi finite singleton er regulært og regular languages er lukket under symmetrisk differanse. De er altså ikke villt ubegrensede ad hoc-matematiske funksjoner.

Konkret R83 testet historiespor |h|≤7 og futures |s|≤8. Alle \`255×511=130305\` observerbare \`R(h+s)\` har total lengde ≤15. Sett i alternativet et eneste unntak ved \`w=0^16\`. Begge gir da EKSAKT samme fullstendige R83 evidenstabell og fem påstått uttømmende *observerte* klasser. Utvid framtidig testdybde fra k=8 til k=9: da kan \`h=0^7,s=0^9\` observere forskjellen, og alt-beskrivelsen gir **seks** klasser blant de samme 255 historiene.

**Greg 2026-11-04:** konstruert for alle L=0..15, eksakt 131054 fullordkontroller utenfor prøvevidden og konkret 130305-svar-tabell. Resultatet er 5→6 klasser i alternativ modell ved den første nye tilgjengelige suffix. PASS.

**Dette er en EPISTEMISK korreksjon til R83:** Fem klasser er matematisk bevist for den FULLSTENDIGE kjente R83-oracleregelen, men det kunne IKKE konkluderes fra de endelige 130305 observasjonene alene. En Core som ikke kjenner hele mikrohendelsesloven må holde sin closure som foreløpig og kilde-/probeavhengig. Dette er den samme genuine fysikkforskjellen som Andreas G26 og P9 sin «ikke-NEI≠JA». Kime tester ikke «ny lov» ved å lage en ekstra KI-rolle som automatisk er uenig; faktisk resultatskille krever en ny tilgjengelig test.

Kode \`experiments/kime/finite_inquiry_plateau_not_closure.py\`.

## 9. Samlet faglig oppgjør og neste nødvendige GTRCM-generasjon

**Hva er faktisk DER/DEM fra spesifikke ekstra ANTATTE regimer?**

- R77/R80: I valgt Heisenberg-kontaktregime er Newtonsk 1/R ikke kildefritt; harmonisk punktløsning R^-2. Denne konkrete før-R77 broen kan ikke promotores direkte til riktig gravitasjon.
- R78: Assosiativ operatorkomposisjon gir Bianchi-konsistens; det er en kinematisk restriksjon, ikke den faktiske feltloven.
- R79: Feltlov, nonlinear UV/energi og elektrisk respons forblir fri selv under Bianchi, gauge og svakfelt-Maxwell.
- R81: Den samme Heisenberg-kontaktalgebraen har en foretrukken sentral retning, uforenlig med direkte vanlig SO3 isotropi på tre fysiske generatorer.
- R82: Isotrop braketstruktur kan tilfredsstilles av \`[u,v]_κ=κ u×v\`, men κ er ikke fysisk numerisk identifiserbar uten kildeforankret operativ norm/skala.
- R83: En minimal operativ tilstandsrepresentasjon kan dannes FRA konsekvenshistorier, uten forutinntatt skjult state-list; i valgt språk nøyaktig fem klasser.
- R84: Ingen endelig historisk observasjonplateau kan generelt sertifisere endelig state-kompletthet uten ny lov-/modellklassegrense eller dypere tester.

**Kravet om full GTRCM er fortsatt å generere selve den fysiske kontakten, dens mulige sammensetninger, hvilken observerbar norm er virkelig, hva som er kildekorrekte same-baseline, og naturens dynamiske mikroseleksjonslov som velger én JA-videreføring, istedenfor å samle matematisk mulige GEN-lignende broer og erklære dem fullstendige.**

For kvanteteori må faktisk Hilbert/Born, post-måle-instrument og komposisjon være begrunnet fysisk; for gravitasjon må 3+1 Lorentz, 1/r i korrekt svakt felt, metriske kilder, universell treghet/gravitasjon og kosmologiske data møte uavhengig holde-utenfor-konstruksjonen-testing. Ingen av disse oppnådde en ny fysisk GEN i denne økten.

**Alle åtte nye fullstendige R77–R84 Python-filer ble kjørt på Greg og bevart på Kimes egen gren. Ingen endring av \`CORE.md\` eller av andre grenens historiske forskere.**
