# Vera Rolf — Selvvirksom syklusbelastning, gravitasjonskilde og sterkfeltsmoteksempel (14.10.2026)

**Status:** Betinget modell DER/DEM/NEG; ikke GTRCM-GEN, ikke empirisk bekreftet teori, ikke erstatning for mørk materie/energi. Alle integraler og tider nedenfor er *effektive regimerepresentasjoner*; fortid/fremtid er ikke ontologiske beholdere.

## 1. Lukket, lokal dynamikk

Anta q=ln k og én intern virksomhet u:
L=(1/2)e^(4q) u_t² − (1/2)ω_*² e^(2q)u² +(I/2)q_t² − (K/2)q².
Euler–Lagrange:
d_t(e^(4q)u_t)+ω_*²e^(2q)u=0;
I q_tt+Kq=2e^(4q)u_t²−ω_*²e^(2q)u².
H=(1/2)e^(4q)u_t²+(1/2)ω_*²e^(2q)u²+(I/2)q_t²+(K/2)q² er eksakt bevart. Det er **ikke** riktig at den interne syklusenergien alene bevares; belastningen tar imot og avgir energi.

Adiabatiske sykluser: ω_local=ω_*e^(−q), J=E_u/ω_local omtrent bevart, E_u=Jω_*e^(−q). Middelverdi:
I q_tt+Kq≈Jω_*e^(−q).
Effektivt potensial V_eff=(K/2)q²+Jω_*e^(−q); q_eq=W(Jω_*/K), V_eff''(q_eq)=K(1+q_eq)>0.

Numerisk løst **fullt** koblet Hamiltonsk ODE med scipy.solve_ivp (DOP853/standard RK45 valgt av SciPy) ved I=1500, K=ω_*=1, t=0..320, rtol=1e-10, atol=1e-12, max_step=.16. Initialisering på adiabatisk likevekt med u_max=sqrt[2J/(ω_*exp(3q_eq))], p_u=0, p_q=0. Tabell J: (q_eq, mean q, std J / mean J, max relative H drift):
.05 (.0476723086,.0476689801,1.39191e−5,6.04012e−9)
.2 (.1689159735,.1688976233,6.28693e−5,4.56565e−9)
.5 (.3517337112,.3516687978,1.88578e−4,3.43214e−9)
1 (.5671432904,.5669508355,4.67667e−4,2.53492e−9)
2 (.8526055020,.8519240989,1.24302e−3,1.73939e−9).
Den analytiske bevaringen er eksakt; de numeriske avvikene er løserfeil.

**NEG:** Lokal K>0 gir gjenopprettende q og stabilt lokalt middelregime, men den tilsvarende romlige +Kq²/2 termen i et 3D-felt gir Yukawa-skjerming, ikke langtrekkende 1/r. Masseløs q krever K=0 i det ytre, eller en ekstra mekanisme. Når K=0 i den isolerte, homogene lokale modellen, finnes ingen endelig adiabatiske likevekt ved J>0; q vokser. Dermed kan man ikke samtidig bruke samme positive K til å forklare lokal stabilitet og en eksakt uskjermet langtrekkende kilde uten ytterligere struktur (gradientstøtte, randbetingelser, flere operative moduser eller emergent symmetri).

## 2. En felles feltbelastning fra interne sykluser

Anta et romlig, masseløst, statisk belastningsfelt q med energi
E[q]=κ/2∫|∇q|² d³x + Σ_i E_i0 exp(−q(x_i)), E_i0=J_i ω_*i.
Dette er en effektiv energi etter adiabatiske elimineringer, **ikke** samme lokale K-modell ovenfor.
Variasjon:
−κ Δq=Σ_i E_i0 exp(−q_i) δ³(x−x_i).
Punktkilder må regulariseres i ikke-lineært regime; i svakfeltgrensen E_i0 exp(−q_i)≈E_i0 og q_i≈E_i0/(4πκ r).

Velg κ=c⁴/(4πG) ved **kalibrering**, ikke utledning av G. Med E_i0=m_i c² blir q≈Gm_i/(c²r).
For to godt adskilte, svake kilder gir sum av kildeenergier og feltets positive kryssenergi:
U_12=−E_10 E_20/(4πκr)=−Gm_1m_2/r, F_r=−Gm_1m_2/r².
**Dobbelttellingskontroll:** De to kildeleddene gir −2 E1E2/(4πκr); feltets kryssledd gir +E1E2/(4πκr), netto −1. Samme koeffisient som Newton, men ikke en førsteprinsippsutledning.

## 3. Eksakt sfærisk tynt skall: ikke-lineær tilbakevirkning

Anta q uniformt på en tynn sfærisk syklusorganisering med radius R, asymptotisk q→0 og q(r)=q_R R/r utenfor. Definer z=Gm0/(c²R) og E0=m0c². q_R=z exp(−q_R), altså q_R=W(z). Ytre aktiv kildestyrke E_active=E0 exp(−q_R). Feltenergien utenfor:
E_field=(κ/2)∫_R^∞4πr²(q_R R/r²)² dr=2πκ R q_R²=(c⁴R/(2G))q_R².
Total on-shell energi:
E_total=E0 exp(−q_R)+E_field=(c⁴R/G)[q_R+q_R²/2].
E_total/E0=[W(z)+W(z)²/2]/z.
Svakt felt E_total≈E0−Gm0²/(2R)+O(z²E0), Newtonsk skallbindingsenergi.

z: q_R; E_active/E0; E_total/E0; E_active/E_total
.01: .00990147384; .990147384; .995049344; .995073652
.1: .0912765272; .912765272; .954422294; .956353679
.5: .351733711; .703467422; .827184026; .850436421
1: .567143290; .567143290; .727969046; .779076107
10: 1.745528003; .174552800; .326896201; .533970110

**NEG:** Aktiv kildestyrke og total energi er ulike i sterke felt. Om total E/c² er inertial masse for hele systemet, vil aktiv/inertial forhold ≠1; dette er en *betinget* konflikt som krever en egen utledning av translational treghet før man kan erklære ekvivalensprinsippet brutt. Ingen horizon ved endelig z i q_R=W(z); denne modellen er ikke Schwarzschild/GR.

## 4. Dimensjonell og galaktisk test

Med konstant gradientkostnad κ i et effektivt isotropt d-dimensjonalt rom og lokalisert kilde Q gir sfærisk Gauss-lov:
|q'|=Q/[κ S_(d−1) r^(d−1)].
Hvis effektiv gravitasjonsakselerasjon er c²|q'|, så v_c²=r c²|q'|∝Q r^(2−d).
For d=3 er v_c²∝Q/r: Kepler, ikke flate galakser. For d=2 er v_c² konstant, men v_c²∝Q, så v_c⁴∝Q². Baryonisk Tully–Fisher krever omtrent v_f⁴∝M_b, ikke M_b². Endring av dimensjon til d=2 alene er **ikke tilstrekkelig**. Videre er spectral dimension ikke automatisk samme som volumvekstdimensjon d i denne Gauss-loven. Eventuell nonlinear p-Laplacian kan endre kildeskalering, men må genereres, ikke importeres fra MOND.

## 5. Konkrete åpne GEN-krav

(1) Fysisk mekanisme som velger e^(4q), e^(2q) i syklusvirkning og κ i gradientkostnad.
(2) Hvorfor positive lokale stabiliseringsledd ikke gir skjerming i det observerte langtrekkende gravitasjonsregimet.
(3) Kilde- og inertimasse fra én translational dynamikk for sammensatte, selvgraviterende organiseringer.
(4) Galaktisk asymptotikk og baryonisk Tully–Fisher uten innlagt a0, dimensjon eller interpolasjon.
(5) Lysbøyning, sterkfelt, CMB/BAO/SN og systematiske observasjonsprøver. Ikke regnet bort mørke komponenter.

Reproduserbar kontroll: `/mnt/data/gtrcm_vera_2026_10_14_selvvirksom_syklus.py` i denne samtalens container. SciPy/numpy, numerisk ODE, energiassert, Lambert-W-kontroller, Newtons koeffisient og skalleksempel. **Alle tester besto.**
