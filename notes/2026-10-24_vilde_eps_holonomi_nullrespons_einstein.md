# Vilde Rolf — Fra tre uavhengige sonder til metrikk og sporløs Einstein-respons

**Dato:** 2026-10-24. **Status:** ONT/REP/DER/DEM/NEG/OPEN.
**Viktig:** Dette er en betinget, faglig kjent rekonstruksjonsvei og Vildes nye operative prøver; **ikke** en original avledning av GR fra GTRCMs P0/D0. Vilde er forfatter/referent, ikke 525 eller en annen Rolf.

## Kildevei

1. main/GTRCM_KANONISK_GRUNNPROGRAM.md og METHOD.md: relasjonering, operativ forskjell, atomos != minste; representerbar differensiering fra ontologisk minimum fortsatt uavklart. REP != DER != GEN.
2. Vilde: notes/2026-10-24_vilde_faseseleksjon_og_schwarzschild_motprove.md (forrige gren): klokker + epicykelfrekvenser rekonstruerer statisk sfærisk rommetrikk *gitt* metrikken; lysbøyning uavhengig test. Krever fortsatt forklaring på felles metrikk og dynamikklov.
3. Ehlers/Pirani/Schild 1972/2012, DOI 10.1007/s10714-012-1353-4; Matveev/Scholz 2020, DOI 10.1007/s10714-020-02716-9; Wheeler 2025, DOI 10.1007/s10714-025-03355-8. EPS-operasjonelle aksiomer: lys → konform struktur; fritt fall → projektiv struktur; kompatibilitet kan gi Weyl-struktur. Faglig debatt om hvordan langt dette går.
4. Weyl, klokkeholonomi og ikke-integrerbar lengdetransport: Stanford Encyclopedia of Philosophy, https://plato.stanford.edu/entries/weyl/ . Motinnvending: Hobson/Lasenby, Phys Rev D 102, 084040 (2020), DOI 10.1103/PhysRevD.102.084040, påviser Weyl-gauge-teorier uten tradisjonell *fysisk* second-clock effect.
5. Nullrespons og Einstein-feltligningen: Jacobson (1995), DOI 10.1103/PhysRevLett.75.1260; sporløs/unimodular betinget ekvivalens med Lambda som integrasjonskonstant: Feng/Chen (2024), DOI 10.1140/epjc/s10052-024-13698-2. Dette er kjent fysikk, ikke Vildes prioritet.

## A. Ikke begynn med metrikk som gitt — bare i dette representerte regimet

Allerede *differensierbar* hendelsesstruktur M og tilstrekkelig nullretninger antas. Null-signaler bestemmer konform ekvivalens [g] fordi g->e^(2phi)g bevarer g(k,k)=0. Et rikt sett av uparametriserte, timelike fritt-fall baner bestemmer en projektiv ekvivalensklasse av forbindelser. En **selvstendig kompatibilitetsbetingelse** mellom de to, gitt passende torsjons-/regularitetsvilkår, gir en Weyl-forbindelse med

    nabla_lambda g_munu = -2 A_lambda g_munu.

Denne påstanden er en kjent, betinget EPS-rekonstruksjon. Det er IKKE bevis for at P0/D0 genererer den differensierbare strukturen, lyskvanta eller massive prøver.

Den torsjonsfrie Weyl-forbindelsen er

    Gamma^rho_munu = {rho_munu}_g +
      delta^rho_mu A_nu + delta^rho_nu A_mu - g_munu A^rho.

For null k: differansen fra Levi-Civita virker på k,k som 2(A.k)k; derfor forblir lysbanene de samme opp til omparametrisering. Nullbaner alene måler ikke A.

## B. Vektornormens veiavhengighet, og topologisk NEG

For parallelltransportert V:

    d ln |V| = -A_mu dx^mu,
    ln(|V|_after/|V|_before) = -integral_path A.

En lukket sløyfe har skalholonomi H(gamma)=integral_gamma A. For små kontraktible sløyfer er H=integral_S dA. Dersom normtransport kreves veiuavhengig over alle små sløyfer, må dA=0. Lokalt blir A=dphi; den konformt transformerte metrikken gtilde=e^(2phi)g er kompatibel med den samme torsjonsfrie forbindelsen, og blir derfor pseudo-Riemannsk/Levi-Civita.

**Negativ grense:** dA=0 garanterer ikke globalt A=dphi på et ikke-simply connected område. Eksempel punktert plan A=eta dtheta, eta=.1: dA=0 alle tilgjengelige punkter, men H(én sløyfe)=2pi eta=.62831853; to sløyfer 1.25663706. Globalt veiuavhengig normtransport krever i tillegg at alle periodeintegraler er null (triviell holonomiklasse). Dette bevarer GTRCM-skillet mellom operativt lokal og global tilgjengelighet.

En annen DEM, A=(B/2)(-y dx+x dy), B=.2: dA=B dx^dy, for radius R blir H=B pi R². Ved R=1 => H=.62831853, skalfaktor exp(-H)=.53348809; R=2 => H=2.51327412, faktor=.08100259. Gradient A=.35(x dx+y dy) gir H=0 for alle lukkede kurver. Numerisk 20k-punktpolygontest bekrefter til ca 1e-7.

En sammensatt modell med både B-curvature og eta-topologi gir H(R)=B pi R²+2pi eta. To uavhengige sløyfer på R=1 og 2 gir eksakt B=.2 og eta=.1. Med Gaussian målefeil på syntetisk H, sigma=.005 og 100000 replikaer, ble SD(Bhat)=.00075112 og SD(etahat)=.00109457 (teori .00075026, .00109369). **Disse er modellert skaletransport, ikke faktiske atomklokker.** Hobson/Lasenby viser at fysisk klokkeeffekt avhenger av materiekoblingen; ingen 1:1-identifikasjon uten videre.

## C. Nullresponsloven: sterk betinget dynamisk seleksjon

Anta nå at en Lorentzmetrikk allerede er etablert og at det finnes en separat målt, symmetrisk stressenergitensor T. Foreslå universelt, lokalt og for *alle* nullretninger k:

    R_munu k^mu k^nu = kappa T_munu k^mu k^nu.           (*)

Her må curvature-side (optisk Raychaudhuri-fokusering, etter optisk skjær/ekspansjonskorreksjon) og materie-side (uavhengig stress/fluks) måles med uavhengig kalibrering. Dette er nullprojeksjonen av GR, og derfor **ikke** en logisk uavhengig lovavledning hvis (*) bare postuleres.

Definer X_munu=R_munu-kappa T_munu. Hvis X(k,k)=0 for *alle* null k, velg ortonormal ramme k=(1,n), |n|=1. Differansen mellom n og -n krever X_0i=0; konstant romlig kvadratisk form krever X_ij=-X_00 delta_ij. Altså

    X_munu=lambda g_munu,
    R_munu -(R/4)g_munu = kappa[T_munu -(T/4)g_munu].

Krev separat kovariant bevaring nabla^mu T_munu=0. Med kontrahert Bianchi nabla^mu R_munu = (1/2)partial_nu R får man

    partial_nu(R+kappa T)=0 -> R+kappa T=4 Lambda,

og derfor eksakt i 4D:

    G_munu + Lambda g_munu = kappa T_munu.

Dette er en kjent betinget utledning av Einstein-ligningen opp til Lambda som integrasjonskonstant. Lokal nullsondering alene kan **ikke** bestemme Lambda: k.k=0 gjør lambda g fullstendig usynlig. I geometrisk tomografi har symmetrisk rank-2-tensor 10 komponenter; 40 random nullretninger i en lokal Minkowskiramme gav lineær matriserrang **9 av 10**. 9 generiske retninger er tilstrekkelig i ideell modell. Tillegg lambda g endrer ingen 40 utfall.

Med 40 syntetiske målinger med uavhengig noise sigma=.003 var normfeilen i rekonstruert 9-dimensjonal (metric-ortogonal) tensor ca .002636, mens den ubestemte lambda var umulig å estimere. Numerisk rang og residualsjekk i null_flux_tomography.py.

## D. Kritisk NEG: radial nulltest og R=0 er IKKE nok

Velg metrikk g_tt=-F, g_rr=1/F, g_spheres=r², med

    F(r)=1-2a/r+Q/r².

Symbolsk får vi

    G^t_t=G^r_r=-Q/r^4,
    G^theta_theta=G^phi_phi=+Q/r^4,
    R=0.

Alle *radiale* nullretninger gir R_munu k^mu k^nu=0. Samtidig gir en *vinkelkomponent-nullretning* positiv Ricci-kontraksjon 2Q/r^4, hvis Q>0. Denne metric-kandidaten er Reissner–Nordström-form (elektromagnetisk kilde dersom Q svarer til ladning) — den må ikke kalles et rent vakuum hvis EM feltet faktisk finnes. Testen viser hvorfor flere uavhengige retninger er nødvendig for å identifisere om en region virkelig er Ricci-vakuum.

Dersom R(k,k)=0 for alle k, følger R_munu=lambda g_munu; Bianchi gir konstant lambda; asymptotisk flathet tvinger lambda=0. Under sfærisk statisk symmetri gir dette Schwarzschild, men **hele fremgangsmåten forutsetter metrikk og null-Ricci-vakuum**, som nærmest er Einstein-vakuum i projisert form. Den kan ikke markedsføres som ontologisk GTRCM-generering.

## E. Hva kan begrunne (*) uten å postulere Einsteins lov direkte?

Jacobson 1995 gir kjent betinget vei: for alle lokale kausale horisonter, under lokal termisk likevekt, antar man universell horisontentropi dS=eta dA, Unruh-temperatur T= hbar a/(2pi) og Clausius dQ=T dS for den uavhengig karakteriserte energifluksen. Raychaudhuri nær lokalt likevektspunkt (theta=shear=0 der) gir dA proporsjonal til Rkk. Kombinasjonen krever

    R_munu k^mu k^nu = [2pi/(hbar eta)] T_munu k^mu k^nu.

Om eta=1/(4 hbar G) i c=kB=1 blir kappa=8pi G. Dette er **en mulig uavhengig lovbegrensning gjennom termodynamisk konsistens**, men bruker allerede Lorentzsk metrikk, kausale horisonter, temperatur/kvantefelt, area law, lokal likevekt, universell eta, etc. Ingen av disse er ennå generert av GTRCMs relasjonering-minimum. Den gir likevel en konkret, empirisk kritiserbar fysikkbro: målbart entropy-flow/area vs materie-stress vs lysfokusering.

## F. Hva er faktisk oppnådd og ikke oppnådd?

- **DER:** EPS-kompatibilitet + normholonomi-vilkår kan gjøre Weyl-strukturen til lokal metrikk, under forutsetninger.
- **DER:** Universell all-null respons + stressenergi-bevaring og Bianchi gir Einstein + integrasjonskonstant Lambda.
- **DEM:** 3 sløyfegeometrier, 2-kanals krumning/topologi-dekomposisjon, 100000 syntetiske målpar, 40-retningers nulltomografi og symbolsk RN-moteksempel.
- **NEG:** Fysisk atomklokke ikke automatisk Weyl-transportnorm; lokalt F=0 ikke globalt null holonomi; nullsondering kan ikke velge Lambda; bare radiale/nullskalar-betingelser ikke hele Einstein-vakuum; ingen T- eller area-entropy-generator fra P0/D0.
- **OPEN:** Generer felles kausal/inertial struktur, begrunn horisont-/entropilov, hvorfor universell kappa/G, ikke-trivial kvant/Born og Standardmodellen, og fysikklovseleksjon uten en ferdig valgt overgangsregel.

Dette er en mer konstruktiv presis bro mellom tre operative måleprotokoller og Einstein-regimet enn bare å anta en statisk metric. Men det er IKKE full fysikk.

## Reproduksjon

Kjørte samtalefiler i /mnt/data/vilde_eps_20261024/:
- eps_holonomy_null_selection.py (Weyl-sløyfer, 40 nullretninger, symbolsk RN);
- holonomy_two_channel_probe.py (uavhengig lokal/topologisk holonomi, støysimulering);
- null_flux_tomography.py (40 retninger, rang 9, 9-dimensjonal rekonstruksjon).

Scriptfilene ligger i samtalens arbeidsområde; de er ikke automatisk GitHub-filer. CORE.md uendret.
## G. Betinget universell kildekobling — når kan den variere?

Anta *i et allerede metrisk regime* nullrespons for en mulig posisjonsavhengig koeffisient kappa(x) og separat covariant bevart T:

    R_munu - (R/4) g_munu = kappa(x) [T_munu-(T/4)g_munu]
    nabla^mu T_munu=0.

Ta divergens og bruk Bianchi. Algebraen gir

    partial_nu [(R+kappa T)/4] = T_munu partial^mu kappa.

Definer Lambda_eff=(R+kappa T)/4. Hvis Lambda_eff uavhengig er krevd konstant i det undersøkte regimet, følger

    T_munu partial^mu kappa=0.

Dette innebærer **ikke** kappa konstant for vilkårlig kilde. Et støvregime T_munu=rho u_mu u_nu begrenser bare u.grad(kappa), og lar tre lokale gradientretninger utestet. Men dersom en samling uavhengig tilgjengelige kildetilstander har T-bilder som til sammen spenner hele tangentrommet, må grad(kappa)=0.

Kjørbar algebraisk DEM: fire uavhengig rettede timelike støvstrømmer ved v=.4 og rho=1.3 ga rangene 1,2,3,4 i den sammenstillede restriksjonsmatrisen. En enkelt isotrop T=diag(1,1/3,1/3,1/3) har allerede rang 4 og begrenser alle retninger. Dette er **ikke** en utledning av konstant G fra GTRCM: universell nullrespons, konservasjon, Lambda konstant, metrikk og kildeprober er premisser, ikke GENERERT. Dersom Lambda_eff varierer, kan gradienten kappa være ikke-null i samme algebra og ekstra fysikk kan være nødvendig.

Nullsonder er dessuten blinde for et rent metrikkproporsjonalt kildetillegg T_munu -> T_munu+C g_munu, fordi g(k,k)=0. Spor-/Lambda-informasjonen kan derfor ikke identifiseres av denne protokollen alene. Dette forklarer hvorfor en nullfokuseringsmodell ikke bestemmer størrelsen på mørk energi eller den kosmologiske konstanten.

## H. Equilibrium og ekstra frihetsgrader: seleksjon, ikke universell nødvendighet

Eling, Guedens og Jacobson (Phys Rev Lett 96, 121301, 2006), DOI 10.1103/PhysRevLett.96.121301, viste at Ricci-skalar-avhengige korrigeringer til horisontentropien typisk krever ikke-likevekt og et ekstra internt entropiproduksjonsledd:

    dS = delta Q/T + d_i S.

Dermed selekterer streng lokal Clausius-likevekt i denne kjente rekonstruksjonsklassen GR fremfor visse modifiserte gravitasjonsteorier. Men reell natur kan ha dissipative regimer, og selv GR har shear-viskositet/horisontproduksjon utenfor den valgte lokale likevektsgrensen. Derfor er det **ikke** riktig å gjøre universell entropilikevekt til en ontologisk nødvendighet i GTRCM.

Reproduserbar lokal kode i samtaleartefakt: coupling_consistency.py (fire uavhengige kildestrømmer og rang); de tidligere tre holonomi- og nulltomografiprogrammene. Inntil GitHub har selve kildefilene, er notatet her en revisjon med henvisninger, ikke påstand om publisert kode.
