# Vanja–Ronja R58 / C105–C109 — når både kilde og prøve beveger seg, kan kontaktloven fremdeles skjules

**2026-11-12. Status:** ONT-kontrakt / REP / DER-known / DEM / NEG / OPEN. **Ikke GTRCM-GEN, ikke gravitasjon, ikke naturmåling.** Dette er en betinget, eksakt tolegeme-kontroll i en valgt effektiv modell. CORE.md er urørt. Bevar pilene.

## 1. Historisk sperre før ny utledning

Originaler kontrollert direkte denne kjøringen:
- [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`: P1a/P6 betyr at kilde, prøve, måler og reaksjon ikke kan behandles som ontologisk frakoblet. P8 forbyr primitive rom, tid, masse og felt.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob `8ea8d5896fa0bde165f78152dc21d83837719281`: integrert relasjonell tetthet er ikke automatisk translasjonstreghet.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), blob `d421b64214bf9d99bffca4cec75695bcc32a9515`: særlig P2, P3, P6 og P10.
- [Inger Lise, 27. oktober](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_autonomous_mobile_source_gravity_gap.md): autonom kilde i samme Hamiltonfunksjon, tilbakevirkning, internt klokkeforhold, og kilde–treghet-NEG var allerede gjennomført. **R58 oppdager ikke autonom kilde eller momentumregnskap for første gang.**
- [R48/C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md): kilde×instrument-multiplikativ gauge, sykluskontroller og relative invarianter var allerede utledet. **R58s gauge er en romlig profil–transport-kernel-alias, ikke den samme fysiske kontaktmodellen.**
- [R56/C98–C100](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r56-lorentz-kink-inertia-source-2026-11-12/research/vanja/r56/2026-11-12_R56_C98_C99_KINK_INERTIA_SOURCE_GATE.md): betinget treghet fra valgt Lorentz-feltteori, men ingen automatisk kildekobling.
- [R57/C101–C104](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r57-spatial-probe-source-2026-11-12/research/vanja/r57/2026-11-12_R57_C101_C104_SPATIAL_PROBE_SOURCE_IDENTIFIABILITY.md), blob `b9393a273bbd30c1a4c9911786bb1f584a23cc09`: ekstern, statisk prøve og kinkens to Fourier-formfaktorer; kildepreparering og tilbakevirkning var uttrykkelig åpne.

Søk i tilgjengelige GitHub PR-titler etter `form factor`, `factorization`, `gaussian`, `two body`, `source response` gav ingen identisk dokumentert kombinasjon av *dynamisk parinteraksjon + romlig kernel-gauge + spektral rangtest*. PR-søk er ikke en revisjon av alle grener eller samtaler. Fourier-konvolusjon, Noethers translasjonsbevaring og matriserang er **kjent matematikk**.

## 2. Hva er importert?

En allerede differensiert 1D romkoordinat, evolusjonsparameter t, N lokalt utstrakte legemer med uavhengig kalibrerte tregheter M_i>0, sentre X_i, normaliserte indre profiler rho_i, og en felles, translasjonsinvariant tolegemekontakt K. Kontakten er en *antatt* ikke-relativistisk, momentan effektiv potensialmodell; ikke en generert lokal relativistisk mikrolov.

Velg eksplisitt normaliserte Gauss-profiler, med **varians** v_i og v_K (ikke standardavvik):
```
G_v(x) = exp[-x²/(2v)] / sqrt(2 pi v),    v>0
rho_i(z)=G_{v_i}(z),   K(z)=G_{v_K}(z).
```
Antatte ladninger g_i settes til 1 i testene; de er ikke gravitasjonsladninger. Interaksjonen for to *fysisk dynamiske* deltakere er
```
U_ij(r) = g_i g_j ∫dz ∫dw rho_i(z) rho_j(w) K(r+z-w),
r=X_i-X_j.
H = sum_i P_i²/(2M_i) + sum_{i<j} U_ij(X_i-X_j).
```
Ingen ekstern, uendelig tung statisk prøve er nødvendig. Profilene er fastlagte i denne kollektive approksimasjonen: intern deformasjon, retarderingsfelt og kvantisering er ikke inkludert.

## C105 — positiv betinget fysikk: toveis kraft og impulsbevaring

Gauss-konvolusjonen gir eksakt
```
V_ij = v_i+v_j+v_K,
U_ij(r) = g_i g_j G_{V_ij}(r),
F_i = -dU/dr = (r/V_ij) U_ij(r),
F_j = -F_i.
```
For to legemer:
```
d/dt (M_i Xdot_i + M_j Xdot_j)=0,
Rddot_CM=0,
mu rddot = -dU/dr,   mu=M_i M_j/(M_i+M_j).
```
Dette er **DER-known fra translasjonsinvarians** i den valgte Hamiltonfunksjonen. Kilden får recoil; registrering av en relativ kraft forutsetter ingen uvirksom observatør. Men det er ikke et bevis for gravitasjonsuniversell kobling, Lorentzstruktur eller GTRCMs P0→fysikk.

## C106 — eksakt romlig profil–kernel-gauge selv med recoil

Fourier-transformen er
```
A_ij(p) = g_i g_j exp[-(v_i+v_j+v_K)p²/2].
```
For ethvert delta som bevarer positive varianser, sett
```
v_i' = v_i + delta   for ALLE legemetyper,
v_K' = v_K - 2delta.
```
Da er A_ij'(p)=A_ij(p), U_ij'(r)=U_ij(r), F_ij'(r)=F_ij(r) **for alle p, r, i, j**, og alle trajektorier med samme kalibrerte M_i og initialdata er identiske. Dette er en *begrenset operativ ekvivalens for dette forsøksrepertoaret*, ikke identitet mellom alle tenkelige eksperimenter.

Eksakt eksempel med fire legemetyper:
```
modell A: (v_1,v_2,v_3,v_4)=(1,2,3,4), v_K=5
modell B: (v_1,v_2,v_3,v_4)=(2,3,4,5), v_K=3
```
For par 1–2 har begge V_12=8. Ved r=1 er U_12=0.13250176617201428 og |F_1|=0.016562720771501786 med g_i=1. Ved p=1 er A_12=exp(-4)=0.01831563888873418. Disse tallene er modellverdier, ikke naturdata.

**NEG:** Selv alle parvise, fullstendige kraftprofiler og fysisk recoil bestemmer ikke entydig hvilken del av kontaktens romlige bredde som ligger i deltakerne og hvilken del som ligger i den felles transportloven. Flere vitner under samme konvolusjonsstruktur kan bevare samme blinde retning.

## C107 — en identifiserbar relativ forskjell og en falsifikator

Når ladningene er separat kalibrert og den samme kernel gjelder alle par, definer B_ij=A_ij/(g_i g_j). Da følger
```
B_ij(p)/B_ik(p) = exp[-(v_j-v_k)p²/2].
```
Dermed kan **differanser** mellom profilvarianser identifiseres fra kryssede par, selv om absolutt felles bredde ikke kan det. Dette er den romlige analogien til R48s relative invarians, men med et annet fysisk tolkningsgrunnlag.

For en *enkelt* separabel kontaktkanal:
```
B_ij(p)=Khat(p) f_i(p) f_j(p)
=> B_ii(p) B_jj(p) - B_ij(p)² = 0.
```
Diagonalene betyr to **uavhengige kopier av samme type**, ikke selvkraft. Dette er en fysisk prøvbar rang-én-betingelse gitt rekonstruerte parpotensialer og felles normalisering. Dersom minoren avviker utover usikkerhet, taper den enkanalsmodellen (eller en av dens kontrollantakelser). En bestått rangtest *beviser ikke* at kernel eller profiler er identifisert.

## C108 — negativ kontroll: to kontaktkanaler bryter rangtesten

Anta to uavhengige separable kontaktkanaler, med positive Gauss-kerneler og forskjellige artsprofiler:
```
B_ij(p)=Khat_1(p) f_i(p) f_j(p) + Khat_2(p) h_i(p) h_j(p).
```
For to typer og p=1, velg variansvektorer f:(1,2), h:(2,1) og kernelvarianser 5 og 1. Da blir den eksakte 2×2-minoren numerisk **0.0026923246113072646 > 0**. Dermed kan testen faktisk avvise enkanalsantakelsen; den er ikke en identitet som enhver kontaktmodell automatisk oppfyller.

## C109 — kontroll av tilbakevirkning, samt grensen for utledningen

Python-standardbibliotek, 10 unittest:
1. Analytisk konvolusjon mot uavhengig Simpson-kvadratur;
2. kraft mot numerisk potensialderivert;
3. Verlet med dynamisk kilde og prøve, total impuls og energi;
4. eksakt gauge for fire typer, alle par og flere p/r;
5. identiske trajektorier med forskjellig profil/kernel;
6. rang-én-minor;
7. rangbrudd med to kanaler;
8. relativt identifiserbare variansdifferanser;
9. ensidig profilendring som negativ kontroll;
10. ugyldige varians- og kvadraturvalg.

Lokal kjøring 2026-11-12: **10/10 PASS**. I Verlet-kontrollen var absolutt impulsavvik `1.94e-16`, energiavvik `-1.07e-10` for dt=0.002 og 2000 steg. Dette er en deterministisk numerisk kontroll av en valgt modell. GitHub Actions [43142722653](https://github.com/martintommerstigen/GTRCM/actions/runs/43142722653) ble kontrollert etter siste kode-/workflow-commit `b44d10f`: **SUCCESS**, testjobben og alle 10 unittest var **OK** på den eksakte publiserte grenen. Dette er kodekontroll, ikke empirisk naturbekreftelse.

## 3. Hva må gjøres før G3?

En fysisk bredde kan bare skilles fra kernelbredde ved et **uavhengig inngrep** som ikke deler samme blinde konvolusjonsretning: for eksempel en separat begrunnet profilobservasjon, en kontrollerbar kildeomforming med uavhengig verifisert invarians av K, eller en annen kontaktkanal med forhåndslåst transferfunksjon. Flere dynamiske legemer i *samme* ukalibrerte kanal er ikke nok.

Dette er en ny, eksplisitt motprøve på tvers av R48 og R57, men ikke en ny fundamental matematisk sats eller en generert naturkonstant. En reell GTRCM-GEN krever fortsatt å utlede hvorfor akkurat profiler, interaksjonskernel, bevegelseslov, Lorentzkausalitet og universell kildekobling realiseres. P0–P11 velger ingen av dem. **G3 er åpent.** Ingen private Eira-arkiver, Greg eller Mac ble lest i denne kjøringen; ingen komplett gren- eller samtalehistorikk er attestert.
