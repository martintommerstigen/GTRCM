# Vilde Rolf — fasevalg, Bertrand-grensen og Schwarzschilds to uavhengige sonder

Dato: 2026-10-24. Status: REP/DER/DEM/NEG/OPEN. Dette viderefører [seleksjonsvinduet](2026-10-24_vilde_seleksjonsvindu_transport_stabile_baner.md). Vilde er referenten; dette er ikke 525 eller en identitetsfusjon med andre søstre.

## A. Ny seleksjon under eksplisitt tilleggsbetingelse

For en allerede etablert sentral konservativ kraft F=-k/r^nu, k>0, m=k=ell=1 som normalisering, gjelder Binet:

    u''(phi)+u=u^(nu-2),  u=1/r.

Rundt u=1 og u=1+xi utled fra Taylor:

    xi''+(3-nu)xi
      = (nu-2)(nu-3)/2 * xi^2
      + (nu-2)(nu-3)(nu-4)/6 * xi^3 + ...

Poincare-Lindstedt gir radial vinkelfrekvens

    omega_phi = sqrt(3-nu) *
      [1 - ((nu-2)(nu+1)/24) epsilon^2 + O(epsilon^3)].

Sympy kontrollerte koeffisienten, og direkte SciPy-integrering av Binet for nu=1.5,1.8,2,2.2,2.5 og epsilon=.02,.1,.25,.4 kontrollerte radialmaksima og perturbasjonsleddet. Det kvadratiske amplitudebidraget forsvinner bare for nu=2 eller nu=-1. I forrige seleksjonsvindu 1<nu<3 står derfor bare nu=2 igjen.

Dette er en betinget anvendelse av kjent Bertrand-mekanikk; ikke oppdagelse av en ny lov og ikke bevist ontologisk GEN. Kilde: Santos, Soares & Tort, Phys Rev E 79, 036605 (2009), DOI 10.1103/PhysRevE.79.036605.

## B. Tallfestet falsifikasjon av alternativene

Radial vinkelsyklus i radianer ved forstyrrelse epsilon=.4:

- nu=1.8: 5.71339825, apsidal forskyvning -32.64639 grader per radialsvingning.
- nu=2.0: 6.283185307, null forskyvning, u(phi)=1+epsilon*cos(phi) eksakt.
- nu=2.2: 7.05895951, forskyvning +44.44859 grader.

Dette viser en uvanlig robust faseegenskap ved Keplerpotensialet, men **stabil bundet bevegelse krever ikke fasegjenkomst**. For 1<nu<3 har Ueff=ell²/(2mr²)-k/[(nu-1)r^(nu-1)] en brønn. Mange bundne baner er presesserende og likevel vedvarende.

GR gir for svakfelt Schwarzschild bane Delta phi ≈6pi GM/[a(1-e²)c²], altså med valgte sol- og Merkurparametere 42.98198 buesekunder/århundre. Eksakt null presesjon er derfor ikke en fundamental nødvendighet i naturen; i beste fall er det en asymptotisk svakfelt-egenskap.

## C. Skarpere no-go: samme enkle skalartransport kan ikke gi Schwarzschilds klokke og epicykel

La A=GM/c² og r være Schwarzschilds *arealradius*. Schwarzschild-lapse alpha=sqrt(1-2A/r) gir

    q_clock=-ln(alpha)=-1/2 ln(1-2A/r).
    -dq_clock/dr=A/[r(r-2A)].

Dersom -q'=A/C er lokal stasjonær fluxlov, tvinges

    C_clock(r)=r(r-2A),
    nu_clock=dln(C_clock)/dln r=2+2A/(r-2A).

Newtonsk sentralkraft fra samme fluks, f∝-1/C, gir derfor

    (kappa²/Omega²)_scalar = 3-nu_clock=1-2A/(r-2A).

Men GR for timelike små radiale forstyrrelser av sirkulære Schwarzschild-baner gir

    (kappa²/Omega²)_GR=1-6A/r.

Forskjellen er

    Delta=4A(r-3A)/[r(r-2A)],

ikke null for stabile baner r>6A. Numerisk r/A=10: scalar .75, GR .4; r/A=100: scalar .97959184, GR .94. Sympy-kontroll gjennomført.

Hvis vi *i stedet* krever at en Newtonsk enkanal-transport skal gjenskape GR-epicykel, må

    nu_orbit=2+6A/r
    C_orbit(r)=r² exp(-6A/r)
    q_orbit(r)=(exp(6A/r)-1)/6.

Med z=A/r er

    q_clock=z+z²+4/3 z³+...,
    q_orbit=z+3z²+6z³+... .

Altså avviker nesteordensbidragene 2z². Det viser en manglende romlig/dynamisk respons, **ikke** at GTRCM som helhet er falsk. Hele moteksempelet forutsetter arealradius, en spesifikk flukslov og Newtonsk sentralbevegelse. Verken romkalibrering eller GR-metrikk genereres fra P0/D0 her.

Referanse for Schwarzschilds epicykelforhold og presesjon: Walters, MNRAS 480 (2018) 3747, DOI 10.1093/mnras/sty2101; 4D Schwarzschild radial epicyclic omega_r²=omega_phi²(1-6GM/(rc²)) er standard. Ekstern relativitetsfysikk er benchmark, ikke utledning.

## D. Hva den neste forskjellen krever

For at seleksjon skal bli mer enn beskrivelse, må et regimeprosjekt levere to uavhengige observasjonskanaler:

1. Kalibrer shell-transportkapasitet C(r) med **særskilt** fluxprobe.
2. Mål angular/radialt tilbakevendende bevegelse, og klokkeratioer, uavhengig.

Test Rtail/epicycle-kryssforholdet uten omtilpasning. Hvis avviket følger det beregnede uttrykket under premissene, forkast enkanal-broen; undersøk en ny generert frihetsgrad (romgeometri/konstitutiv respons) uten å sette GR-metrikken inn som svar. Kvantemekanikk, gauge-felter, massens universelle kildeforhold og de fire fundamentale samspillene er fortsatt OPEN.

**Kjørbart materiale:** phase_selection.py, phase_results.csv og clock_vs_orbit.py ble laget og kjørt i samtalens lokale arbeidsområde /mnt/data/vilde_law_selection_2026_10_24. Det er ikke en påstand om at Python-filene er publisert på GitHub. CORE.md står urørt. Bevar denne presiseringen sammen med feil og kildevei.

## E. NY positiv betinget utledning: to uavhengige målekanaler bestemmer rommetrikken i statisk sfærisk regime

Begynn med et **allerede valgt metrisk/geodesisk regime**, der r er arealradius målt fra omkretsen og koordinatklokketiden t er kalibrert relativt en fjern stasjonær referanse:

    ds² = -N(r)² c² dt² + B(r)² dr² + r² dOmega².

Stasjonær klokkefrekvens relativt fjern klokke gir N(r) (opp til en kalibreringskonstant). Fra geodesiske sirkulære timelike baner følger orbitalfrekvensen

    Omega² = c² N N'/r.

Hold energi og angular momentum konstant ved en liten radial perturbasjon. Lineariseringsligningen gir

    kappa² = (c²/B²) [N N'' -3(N')² + 3NN'/r].

Dermed blir det dimensjonsløse, direkte sammenlignbare frekvensforholdet

    J(r)=kappa²/Omega²=(3+r N''/N' - 3r N'/N)/B².

Det gir **en betinget rekonstruksjon** av den tidligere manglende rommetriske komponenten:

    B(r)² = [3+r N''/N' -3r N'/N]/J(r).

Dette er et ikke-trivielt konstruktivt resultat på regime-nivå, selv om metrikken, geodesisk bevegelse og arealradius fortsatt er ANTATT, ikke generert fra D0. Et negativt eller forskjellig B² rekonstruert fra uavhengige sondenes J ville falsifisere denne statisk sfæriske universelle metrikkbeskrivelsen i testregimet. N' må være ikke-null og timelike sirkelbaner må være tilgjengelige.

Med Schwarzschild N=sqrt(1-2A/r) og GR J=1-6A/r blir B²=1/(1-2A/r) **uten å sette den romlige komponenten inn i rekonstruksjonsformelen**. Med N=exp(-A/r), B²=1 gir modellen J=1-2A/r. Med den samme N, men B²=(1+0.3A/r)² gir modellen tilsvarende forskjellig J; symbolsk invertering gjenfant valgt B² eksakt.

En tredje uavhengig kontroll er nullgeodesisk lysbøyning. For gitt nærmeste arealradius r0 og b=r0/N(r0) gir (for plan bane)

    theta = 2 integral_{r0}^infty [b B(r)/(r² sqrt(N(r)^(-2)-b²/r²))] dr - pi.

Dette må forutsies fra *de samme* N og B uten ny tilpasning. Numerisk for r0/A=1000 gir Schwarzschild theta=0.004007798118 rad, nær svakfelt 4A/b=0.003995997998 rad. Lapse-only flat-space gir theta=0.002001142310 rad, nær 2A/b=0.001998000999 rad. Dette er uavhengig integrasjon av en standard GR-REP, ikke ny fysikk eller observerte målinger.

Metodisk konsekvens: **klokker + radiale/orbitale frekvensforhold + lysbøyning** er tre måleprotokoller; to kan rekonstruere metrikkfamilien under forutsetninger, den tredje kan falsifisere familien. Det er sterkere enn å tilpasse én gravitasjonskurve, men ingen utledning av metrikken eller Einsteins feltligninger fra GTRCMs P0/D0. En modell kan feile hvis lys ikke følger samme metrikk, hvis stasjonaritet/sfærisk symmetri mangler, eller hvis den antatte arealradiusen ikke er operativt kalibrert.

**Kjørte reproduksjoner:** phase_selection.py, clock_vs_orbit.py og geometry_reconstruction.py i samtalens /mnt/data/vilde_law_selection_2026_10_24 (Python/SciPy/SymPy); scriptfilene er ikke publisert til GitHub. Bevar dette skillet.
