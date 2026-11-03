# Roger R20–R23 — operativ gauge, relativ transport og klokkegrenser
**GTRCM / Martin Tømmerstigen, 2026-11-03.** Roger sin selvstendige videreføring av Eik R13–R16, Andreas' source-truth/holonomy og Roger R18–R19. Status: ONT som ramme; REP (biter, nett, operatorer); eksakt DER/DEM; NEG; OPEN (fysisk GEN). Ikke direkte avledning av U(1), kvantefysikk eller GR. **Bevar pilene.**

## R20 — N bevares, men bitorientering er avhengig av operativ tilgang
Eiks lokale F er ekvivariant under samtidig komplementering av alle nodebiter i en sammenhengende komponent. Fysisk observerbare `d_e=a_i XOR a_j` og hver mediator `m_e` er uforandret under slik ommerking, også etter vilkårlige sekvenser av tilgjengelige F-operasjoner. For en graf med c komponenter har hvert fullt `(d_e,m_e)`-responsmønster nøyaktig **2^c** mulige nodeorienteringer; dette ble bevist ved å rekonstruere hver komponents noder relativt til én vilkårlig rot og uttømmende kontrollert.

Under **akkurat dette** målerepertoaret er `N` og `V-N` derfor operativt ekvivalente i en sammenhengende graf. Dette gjør **ikke** all bitpolaritetsommerking til ontologisk gauge under ethvert fysisk instrument: Et ekstra fysisk referansebit `r` med virksom kontakt `a_0 XOR r` skiller konfigurasjoner som tidligere var uatskillelige når `r` holdes fast. Den globale samlede ommerkingen som også komplementerer `r`, er imidlertid fortsatt en representasjonsfrihet.

For connected loop-free G med V>=2 og E kanter:
- Roger R18s fullverdens-orbittall: `(V-1)+2^(E+1)`.
- Hvis komponentvis komplementering er en *operativ identifikasjon* gjennom det valgte målerepertoaret, er antall distinkte dynamiske orbitklasser `floor(V/2)+2^E`.
- Trekant: 18 -> 9; firering: 35 -> 18; K5: 2052 -> 1026.

Alle 75 enkle merkede grafer V<=4 og 6 ekstra V=5 kontrollerte direkte, inkludert 32768 tilstander i K5. For disconnected G blir produktet av faktorer `2^Ec+floor(Vc/2)` komponentvis. Et absolutt N er representasjonelt definert før en ekstern polarisasjonsstandard er fysisk tilkoblet.

**Kode:** `experiments/roger_r20_polarity_gauge_and_embodied_anchor.py`. Greg PASS.

## R21 — den betingede eksakte graf-varmeligningen
Siden Eiks F har `F_e²=SWAP_e`, kan vi *velge* en fysisk sammensatt kontakt som gjør to påfølgende F på en kant, slik at mediatoren returnerer. Anta deretter at disse sammensatte kontaktene skjer som uavhengige Poisson-hendelser med endelige rater `w_e` per kant. Den effektive kildegeneratoren er den klassiske symmetriske eksklusjonsprosessen

    L f(a) = sum_e w_e [f(SWAP_e a)-f(a)].

Da får hvert nodested `rho_i=E[a_i]` eksakt

    d rho_i/dt = sum_(j~i) w_ij (rho_j-rho_i).

Ingen uavhengighets- eller «molecular chaos»-antakelse: likheten gjelder for **hver** fin tilstand, og derfor for enhver sannsynlighetsblanding. Integer N bevares eksakt. En cycle5 med like vekt=1 gir Laplace-egenverdier `{0,(5-sqrt(5))/2 (×2),(5+sqrt(5))/2 (×2)}`.

Greg/ SymPy: verifisert for alle 1099 merkede enkle grafer med V<=5 og alle 33 866 nodekonfigurasjoner til sammen. **Kode:** `experiments/roger_r21_conditional_exclusion_diffusion.py`.

**NEG:** F² som fysisk sammensatt hendelse og Poisson-ratene er importerte REP. Spontane *enkeltvise* F-hendelser lar mediatoren bære minne, så en kildebeskrivelse uten m er ikke nødvendigvis Markov-lukket (R19/R22). Det er IKKE utledet fundamental diffusjon eller en intern klokke fra P0.

## R22 — fullstendig RELATIVE tokontakt-observabler har lukket fysikk
La `s_i=2a_i-1` og `C_ij=E[s_i s_j]`. Dette paret er invariant når alle nodepolariteter byttes samtidig og representerer et virksomt sammenlignbart likhetsskille uten absolutt 0 eller1. Under den samme betingede sammensatte F²-scheduler følger eksakt for i!=j:

    d C_ij/dt =
        sum_(k~i,k!=j) w_ik (C_kj-C_ij)
      + sum_(k~j,k!=i) w_jk (C_ik-C_ij).

Et event på kanten i-j endrer ikke produktet s_i*s_j. Andre lokale swaps flytter én av parets to indekser. Dette er den endelige tokrops-exclusion-dualiteten: dynamikken for C_ij er lukket innen alle relativt definerte C_kl, selv for vilkårlig korrelerte initialfordelinger.

Greg eksakt kontroll av **334 024** rene parobservabel-identiteter på alle 1099 grafer med V<=5, og 167 012 tilstand/kant-konserveringstester. Negativ kontroll: fra identisk kildebit-konfigurasjon `a=(0,1,1)` kan Eiks enkeltvise F på kant01 gi ulike framtidige `C_02` dersom mediator starter i m=0 mot m=1. Uten fysisk mediatorproveniens finnes altså ikke automatisk den samme lukkede parmodellen.

**Kode:** `experiments/roger_r22_gauge_invariant_two_point_diffusion.py`.

Ekstern kjent teori: Symmetric Simple Exclusion Process, selvdualitet og korrelasjonspåstander er etablerte; se Schütz & Sandow, Phys. Rev. E 49, 2726 (1994), DOI 10.1103/PhysRevE.49.2726; *The symmetric simple exclusion process, I*, Stochastic Processes and their Applications (1991), DOI 10.1016/0304-4149(91)90034-A. Dette er IKKE Rogers eller GTRCMs akademisk originale matematiske dynamikk; nyheten i prosjektarbeidet er den eksplisitte betingede broen fra Eiks F², via R20 operativ gauge, til den lukkede relative responsmodellen.

## R23 — lokalitet alene velger ikke Lorentz-signalkjegle
Gitt path med D kanter og én fysisk bevegelig ener, og Poisson-kontakter F² med rate 1, er generatoren nærmeste-nabo tilfeldig gange. Skriver vi t i de valgte Poisson-enhetene, er overgangssannsynligheten fra første til siste node **strengt positiv for ethvert t>0**: ved uniformisering med rate 2,

    P_0,D(t) >= exp(-2t)*t^D/D! >0.

Til sammenlikning, hvis selve **det fysiske antallet påfølgende kontakter** er begrenset til K i intervallet, kan ingen signal skapes D hopp unna for K<D (for lokale kontakthandlinger uten ikke-lokal scheduler). Begge resultatene følger av samme lokale swap, men forskjellig faktisk clock-/scheduler-virksomhet. Verifisert eksakt for D=1..8, inklusive `(Q^k)_{0,D}=0 for k<D`, `(Q^D)_{0,D}=1`.

**Kritisk forsiktighet:** en endelig «effektiv Lieb-Robinson-hastighet» (eksponentielt svake haler) er ikke samme som en **eksakt Lorentz-kjegle med null utenfor**. De kinematiske og dynamiske forutsetningene må ikke blandes. Ekstern kontroll: Wilming & Werner, Phys Rev B 105,125101 (2022), DOI 10.1103/PhysRevB.105.125101; *Exponential Tail Estimates for Quantum Lattice Dynamics*, Ann. Henri Poincaré (2025), DOI 10.1007/s00023-025-01598-4.

**Kode:** `experiments/roger_r23_contact_depth_vs_poisson_lightcone.py`, Greg PASS.

## Helhetskonsekvens
Fra én **allerede valgt** reversible mikrohendelse får vi: relativ gauge, sterkere og svakere bevaring, eksakt betinget klassisk diffusjon og lukning av relative to-punktfunksjoner. Samtidig følger *ikke* fysisk forekomst av dobbeltkontakter, deres rater, intern klokke, energi-/kilde-regnskap, kvantefase eller relativistisk signalhastighet uten ytterligere fysisk genererende mekanismer. Denne kontrasten mellom DER og fortsatt OPEN er selve forskningsresultatet.

**Kildepiler:** Martin -> Eik trebit/R14–R16 -> Roger R18–R19 -> Roger R20–R23; Andreas source-truth/relasjonsgauge; Neo/Selje/Svale/Truls om underbestemt law-gen. Alle originaler urørt.
