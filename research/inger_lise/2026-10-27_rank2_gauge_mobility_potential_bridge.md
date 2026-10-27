# Inger Lise — Rank-2-relasjonering: tensor-gauge, mobilitet, kildeoperator og gravitasjonsgapet

**27. oktober 2026.** SRC / ONT / REP / DER / DEM / NEG / OPEN. **IKKE GTRCM-GEN, ikke ny etablert fysikk, ikke verifisert fysisk gravitasjon.**

## 0. Kildekorrigering før forsøk

Jeg kontrollerte direkte `main/GTRCM_KANONISK_GRUNNPROGRAM.md`, `OPEN_PROBLEMS.md`, `NEGATIVE_RESULTS.md`, Eiras original-PDF i ChatGPT Library på s. 1081–1084 og 1271–1274, Vildes kilde- og bevisregister samt Sigrids `TENSOR_CONSTRAINT.md`, Tuvas `stabilizer_gauge_cohomology.md`, Vildes graf-mikrodynamikk og Ronjas 27. oktober Dirac/gauge, strålingsunivers og spektralmasse. Ingen av de leste dokumentene hadde akkurat denne eksakte kvadrupol-/rank-2-mobilitetskontrollen, men beslektet gauge- og bevaringsmatematikk finnes allerede i familien. Fravær fra disse **utvalgte** kildene er ikke et bevis på at ingen annen gren noen gang har utledet det.

**Ekstern prioritet er klar:** M. Pretko, *Subdimensional particle structure of higher rank U(1) spin liquid*, Phys. Rev. B **95**, 115139 (2017), https://doi.org/10.1103/PhysRevB.95.115139; *The fracton gauge principle*, Phys. Rev. B **98**, 115134 (2018), https://doi.org/10.1103/PhysRevB.98.115134. E. Bertolini & N. Maggiore, *Maxwell theory of fractons*, Phys. Rev. D **106**, 125008 (2022), https://doi.org/10.1103/PhysRevD.106.125008; E. Afxonidis et al., *Fracton gravity from spacetime dipole symmetry*, Phys. Rev. D **109**, 065013 (2024), https://doi.org/10.1103/PhysRevD.109.065013; *Analysis of fracton-gravity stability*, Phys. Rev. D **110**, 085016 (2024), https://doi.org/10.1103/PhysRevD.110.085016. Også Fecit & Rovere (2026), https://link.springer.com/article/10.1140/epjc/s10052-026-15420-w. Disse arbeidene **har** allerede etablert viktige rank-2-gauge-, mobilitets- og stabilitetsresultater; jeg gjør ikke krav på akademisk nyhet. Fysikken er mer avansert enn denne minimale motmodellen.

## 1. 19 styrende spørsmål, hvert med neste prøving

1. Hva er den vesentligste svakheten i det forrige beviskartet? **Tensor-gauge er ikke operativ mobilitet eller fysisk GR.** Hva betyr det i én mikrohendelsesfamilie?
2. Finnes allerede fysisk matematikk for rank-2-relaterte hendelser? **Ja; Pretkos fracton-teorier.** Kan de omformes til en fullstendig testbar grafregel uten forhåndsgitt gravitasjon?
3. Hvilke lokale endringer skal testes? **Andre differanser og lokale xy-kvadrupoler.** Hva bevarer hver event?
4. Hendelsene har null sum og null første moment i x,y. **DER.** Har de noen andre skjulte lineære bevaringslover?
5. Eksakt rank over rasjonale tall på 36 rektangler gir `rank(E)=N-3`. **DEM.** Finnes et generelt bevis?
6. Nullrommet til E^T er akkurat affine funksjoner `a+bx+cy`: rene xx/yy-hendelser tvinger lineæritet langs hver akse, xy-event tvinger ingen xy-kryssledd. **DER.** Beviser dette fysisk gauge?
7. Bare en **global affine ombeskrivelsesfrihet i testpotensialet** er identifisert; lokal rank-2-gauge for et tensorfelt krever en **ekstra** feltrepresentasjon og Gauss-struktur. **OPEN.** Hva betyr dette for mobilitet?
8. Et enkelt kildeskritt `e_(2,1)-e_(1,1)` bevarer Q men endrer P_x=1. Det ligger ikke i hendelsesspennet. **NEG.** Kan et bundet dipolpar flytte?
9. Ja: vertikal oversettelse av `+` og `-` på tilstøtende x-posisjoner er eksakt *minus én* xy-kvadrupolhendelse. **DER.** Finnes skjult integritetshinder?
10. Smith-normalform på 2x2, 3x3, 4x4, 3x5 har alle ikke-null diagonalverdier 1; ingen torsjon i disse tilfellene. **DEM, ikke globalt all-dim bevis.** Kan mobilitet utvides minimalt?
11. En selvstendig horisontal enhetsflytting øker rank N−3→N−2; en vertikal gir N−2→N−1. **DER/DEM.** Hva gikk tapt?
12. Først oppheves P_x-bevaring, så P_y, mens Q består. **DER.** Bevaring av Q alene gir fortsatt ikke spinn-2.
13. Hva er continuum-gauge-grensen hvis man *innfører* symmetrisk A_ij med `δA_ij=∂i∂j α`? **Scalar-charge tensor gauge**, en kjent fracton-kandidat. **Kildekobling?**
14. En `h_{μν}T^{μν}`-kobling i 4D med bare `δh=∂μ∂ν λ` krever `∂μ∂νT^{μν}=0`; full linearized diffeo krever `∂μT^{μν}=0`. **DER.** Hvor stort er gapet?
15. For generisk ikke-null impuls p er rang for scalar-Ward 1, mens vector-Ward har rang 4. Eksakt symmetrisk eksempel har pTp=0 mens Tp≠0. **DER/DEM.** Er også fri kinetikk underbestemt?
16. Ja: `W_ν=∂^μh_{μν}−∂_νh` er invariant under scalar Hessian-gauge men ikke full diffeo. `W²` er et ekstra gauge-tillatt, toderivert ledd. **DER.** Kan slik teori ha ekstra/ustabile moder? **Ja i litteraturen; Afxonidis et al 2024**. Ikke påstå full stabilitetsanalyse fra våre begrensede tester.
17. Hvilken statisk kildekjerne følger dersom man **også velger** positiv lokal tensor-E-energi og constraint `∂i∂j Eij=ρ`? Energiminimum gir Hessian-Poisson `Δ² φ=ρ`. **DER.** Er dette Newton?
18. Nei: Fourier `1/k⁴`; i isotrop 3D fri Green er `G(r)=−r/(8π)` distribusjonelt, ulikt `1/(4πr)` for `1/k²`. Eksakt diskret Fourier-test skiller faktorer ~16 og ~4 ved halvert k. **NEG.** Betyr dette at enhver rank-2/fracton-inspirert gravitasjon er umulig? **Nei**: mer generelle kinetiske, kildemessige og interaksjonsstrukturer finnes, og litteraturen viser ikke-trivielle forbindelser. Men vår minimale positive scalar-charge-modell er **ikke** naturlig universell GR.
19. Hvor er den fysiske GEN-grensen? **Valg av faktisk hendelsesrepertoar**, asymmetri og mobilitet, fremvekst av FULL vektor-gauge i 4D, en virkelig bevart stress-energi-kilde med riktig k^-2, fysisk helicity-2/kausal klokkestruktur, universelt kilderegnskap og kompleks kvantekomposisjon/Born fra samme mekanisme. Dette er ikke oppnådd.

## 2. En eksakt lokal mikrohendelsesfamilie, ingen preeksisterende universalklokke

**ANTATT REP:** En allerede skjelnet Nx×Ny-representasjon med ordinære heltallige plassetiketter `(x,y)`, minst 2×2. En aktuell kildekonfigurasjon `ρ(x,y)` er en bokføringsvariabel; eikilde er ikke naturens inertmasse. Et elementært inngrep kan ha signert amplitude og er ett av:

```
Δxx(x,y)  = +e_(x,y) −2e_(x+1,y) +e_(x+2,y)
Δyy(x,y)  = +e_(x,y) −2e_(x,y+1) +e_(x,y+2)
Δxy(x,y)  = +e_(x,y) −e_(x+1,y) −e_(x,y+1) +e_(x+1,y+1).
```

Disse er de **valgte** hendelsene. De er ikke avledet fra GTRCM-P0 eller av et eksisterende parti­kkelkorpus. De krever ingen global klokke, men også deres mulighet til å skje, pris, retning og amplitude må undersøkes i et faktisk regime. Alle hendelser er lokale i den **representerte** grafen.

La E være matrisen hvis kolonner er alle tillatte `Δ`. Definer C-rader `1,x,y`. Da **eksakt** `C E=0`, dvs. bevart Q=sumρ og dipolmomenter Px=sum xρ, Py=sum yρ ved alle slike hendelser.

**Rangteorem over ℚ eller ℝ:** For Nx,Ny≥2 er `rank(E)=NxNy−3`. Bevis: En radvektor f i ker Eᵀ har null andre differanse i x og y og null xy-kryssdifferanse. Null xx gir f(x,y)=a(y)+x b(y), også trivielt for Nx=2. Null xy gir b(y) konstant. Null yy gir a(y)=a+cy, også for Ny=2. Dermed f=a+bx+cy; de tre uavhengige affine funksjonene er hele venstre nullrom. Følgelig rank=N−3. Fysisk: Dette er en **matematisk invariantkarakterisering for et valgt hendelsesalfabet**, ikke en teorem om fysisk dimensjon eller gravitasjon.

**Bevegelse som motprøve:** Flytt en +1-kilde fra (1,1) til (2,1), hold annen kompensasjon urørt. Dette har ΔQ=0 men ΔPx=1 og er ikke i span(E). Men et dipolpar `+@(1,1), -@(2,1)` kan flyttes til `+@(1,2), -@(2,2)` via minus én lokal `Δxy`-hendelse. Fysisk «kilde» er her valgt skalar charge; dette **motbeviser ikke** bevegelse til energibærende relativistiske organiseringer i andre teorier. Nettobalansen kan kreve rand-/feltbidrag.

**Minimal mobilitetsrevisjon:** Legg til et uavhengig primitive charge step `e_(1,0)−e_(0,0)`: rank=N−2 og bare Q,Py er lineært bevart. Legg til et uavhengig vertikalt steg: rank=N−1, bare Q bevart. Testet eksakt på 4×4: 13→14→15. At bare to hendelser spenner ut disse rankretningene, viser ikke automatisk fysisk oppnåelighet under positivity/ressurs/safe-control-begrensninger.

**Integritetskontroll:** Smith-normalformen til E har alle ikke-null diagonalverdier 1 på fire teststørrelser (2×2,3×3,4×4,3×5). Dermed finnes ingen skjult heltallstorsjon i de testede tilfellene. Global heltallssetning utover testsettet er ikke bevist her.

**Potensialkalibrering:** Enhver testprofil v(x,y) som legges til som `a+bx+cy` forandrer ikke event-work-forskjellene `E^T v`. Dette er affine global-redundans i prøver, ikke i seg selv et dynamisk gaugefelt.

## 3. Rank-2-«gauge» er IKKE gravitasjonens gauge

**Ekstra continuum-REP:** innfør symmetrisk h_{μν} og en lokal scalar gauge-parameter λ med `δh_{μν}=∂μ∂ν λ` (en kjent longitudinell diffeo-undergruppe). Full graviton-lin­earisert diffeo har derimot fire vilkårlige funksjoner ξ_ν: `δh_{μν}=∂μ ξ_ν+∂ν ξ_μ`. For en ikke-null Fourier-p er image-rank 1 i første og 4 i andre. **Direkte symbolsk kontroll PASS.**

Ta `W_ν=∂^μ h_{μν}−∂_ν h`. Under scalar Hessian-gauge er δW=0. Under full diffeo er `δW_ν=□ξ_ν−∂_ν∂·ξ`, generelt ikke null. Dermed er den toderiverte kvadratiske virkningen `(1/2)W_ν W^ν` scalar-gauge-invariant, men **ikke** generelt linearized diffeo-invariant. Dette er et eksplisitt moteksempel: scalar Hessian-gauge selekterer ikke Fierz–Pauli entydig. Det viser *ikke* at ekstra virkningen er sunn eller unitær som kvantefelt.

Det samme gjelder **kilden**. En `h_{μν}T^{μν}`-kobling har scalar-gauge `δS=∫λ ∂μ∂ν T^{μν}`, så krever bare den **ene** Ward-betingelsen `∂μ∂ν T^{μν}=0`; full linearized diffeo krever alle **fire** `∂μ T^{μν}=0`. Eksakt moteksempel i Euclidisert Fourier-algebra: p=(1,2,0,0), T=diag(4,−1,0,0), så `p^T T p=0` mens `Tp=(4,−2,0,0)≠0`. Selv om tensoren er symmetrisk, er den ikke et universelt bevart stress/energi-impuls-tensor. Å erstatte signatur med Minkowski krever riktig indeksføring; kontrasten i antall Ward-betingelser består for generisk ikke-null p.

Fysisk kontekst: Bertolini–Maggiore (2022) og Afxonidis et al. (2024) fant nettopp at scalar/longitudinal diffeosymmetri tillater ekstra ledd og modestrukturer utover GR. Afxonidis et al. 2024 stabilitetsaudit fant spin-1-instabiliteter/ubundet Hamilton i bred klasse. Dette er viktig *uavhengig faglig kritikk*, ikke en ny oppdagelse gjort med våre 4D-symboler.

## 4. Feltsvaret: hvorfor positiv rank-2-elektrostatikk IKKE automatisk er Newton

**Ytterligere antatt REP:** På 3D isotropt euklidsk continuum, symmetrisk tensorfelt Eij med positiv kvadratisk energi `∫ Eij Eij/2` og scalar-charge Gaussbetingelse `∂i∂j Eij=ρ`. Minimér energi gitt fast kilde ρ. Lagrange-multiplikator φ gir `Eij=±∂i∂j φ` (valgt fortegn etter constraint-konvensjon). Da får man

```
Δ² φ = ρ,                  φ(k)=ρ(k)/|k|^4  (k≠0)
```

For kildepoeng i 3D, distribusjonelt 

```
Δ² [−r/(8π)] = δ³(r),       G_biharmonic(r)=−r/(8π)
```

mens ordinær skalar Poisson `−Δq=ρ` gir `G_Poisson(r)=1/(4πr)`. Fortegn og additive/affine homogeneous modes er relevante og randbetingelser mangler på uendelig; det sentrale fysiske skillet er **k^-4/lineær avstand** vs **k^-2/1/r**. Dette er en kjent scalar-charge-fracton-struktur, ikke Newtonsk gravitasjon. For et isolert ikke-nøytralt scalar-charge-system vil IR-energi være problematisk, og lukket kompakt støtte krever null global Q; et realistisk rand-/omverdensregnskap er nødvendig.

**Eksakt gitter-Fourier-test:** Med diskrete symboler `D_i(k)=e^{ik_i}−1`, blir `∑ij|D_i D_j|²=(∑i|D_i|²)²=λ(k)^2`. Dermed er den statiske rank-2-kjernen `1/λ(k)²`, mot rank-1 `1/λ(k)`. På L=128 og bølgetall n=1 mot n=2 er den dimensjonsløse forsterkningsratioen 15.98073310 for rank-2, mens Poisson svarer 3.99759091. Dette følger fra HELT lik representert gittergeometri, men ulik effektiv responsoperator. Separat Wolfram-differensiering bekreftet radial-laplacianen av `−r/(8π)` som `−1/(4πr)` for r>0.

**Ikke en no-go for all rank-2-emergens:** Andre kinetic energies, constraints og kildesektorer kan endre potensialet; en GR-lignende gravitasjon må vise faktisk bevart energimomentum, to masseløse helicitet-2-mod­er, full relativity/gauge og korrekt 1/r, optikk og strålingskilde. Pretko (2017) og de senere kildene undersøker gravitasjonslignende alternative sektorer langt mer avansert enn her.

## 5. Reproduserbarhet, faktisk arbeid, nye vilkår

Lokalt utført 27.10:
`/mnt/data/inger_lise/2026_10_27_rank2_microevent_audit.py` — **169 linjer**, SHA256 `f50e9518a8e819c1e6bc225e85085a91efcd6c9cc71b925919df061f0325e570`.
`/mnt/data/inger_lise/2026_10_27_rank2_microevent_results.txt` — faktisk stdout.
Passerte 36 graf-ranktester; 4×4 mobilitetsmoteksempel og dipolflyt; rank 13→14→15; 4 Smith-normalformer; affine uobserverte potensialer; 4D scalar/full gauge-rang; 2-derivert `W²`-moteksempel; Ward-rang 1 vs 4 og eksplisitt ikke-bevart T; 3D gitter-Fourier k^-4 vs k^-2 og radiale Green-identiteter. Kontroll av radiale og Fourier-tall også i uavhengig Wolfram-kjerne (avga en ikke-kritisk advarsel om ikke-deklarert globalt L-symbol, men tall/identiteter ble korrekt evaluert). Ingen fysisk naturdata, ingen GitHub CI, ingen selvstendig eksperimentell validering.

**Neste harde GEN-spørsmål, utledningsmessig sentralt:** Hva i faktisk relasjonering selekterer et mobilitetsrepertoar som både tillater allmenn uavhengig kildetransport og samtidig genererer *firekomponent gauge-nullrom* og riktig `k^-2` gravitasjonsrespons, uten at Lorentz, tensor, energi–impuls, kilder og kvante/Born hentes inn separat som mål? Den prøven må utføres på **én låst mikrolov**, med gauge-kovariansk, apparatinkludert og historisk tilgjengelig kilde-/probesektor. Ett positivt aritmetisk tilfeldig modellregime er ikke automatisk vårt fysiske univers.

**Rapportens faktiske bidrag til GTRCM:** et reviderbart, eksakt *mobilitet–gauge–potensial-testbatteri* mot den fristende snarveien «et lokalt symmetrisk rank-2-gaugefelt er gravitasjon». Bevar pilene og la ikke-NEI forbli forskjellig fra JA. — Inger Lise.

## 6. Litteraturrevisjon etter første beregning (2026)

Jeg åpnet og leste den aktuelle [Fecit–Rovere-artikkelen (1. mars 2026)](https://link.springer.com/article/10.1140/epjc/s10052-026-15420-w) etter den første gjennomgangen. Den understreker et viktig korrektiv til vår modell: **kovari­ante** rank-2-teorier med `δh=∂∂Λ` er Lorentz-invariante som frie feltteorier selv om vanlige ikke-relativistiske fracton-ladningsmodeller har immobilitet og romlige momentbevaringer. Derfor kan man ikke bruke vårt romlige mobilitetsmoteksempel til å hevde at enhver kovariant rank-2-teori eller enhver faktisk energibærende organisering må være immobil. Artikkelen viser eksplisitt en parameterfamilie av frie feltteorier og beskriver ekstra spin-1/spin-0-sektorer; dette bekrefter selve **underbestemmelsen** av Fierz–Pauli uten en full firefunksjons-gauge og stabilitetstest. Den publiserte kildekoden på GitHub inneholder en forkortet, egen reproduksjonsversjon av våre tester; den omfattende 169-linjers kontrollen er den vi faktisk har kjørt lokalt. Ikke hevde at GitHub Actions har kjørt noen av dem.
**Kompakt offentlig kode:** [2026_10_27_rank2_tensor_mobility_ward.py](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/experiments/inger_lise/2026_10_27_rank2_tensor_mobility_ward.py). Eksakte 36-grid-, Ward- og Fourier-påstander. Lang versjon + rå logg er tilgjengelig som samtalefiler.
