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
