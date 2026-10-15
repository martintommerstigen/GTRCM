# Vera Rolf — Lokal bevaring skaper kollektiv motrespons uten forhåndsgitt middelverdi

2026-10-15. **Status:** REP, betinget DER, numerisk DEM og NEG. Ikke GTRCM-GEN; ingen etablert ny gravitasjon. Graf, Laplace-operator, q og sammenligningsparameter t er differensierte representasjoner, ikke fundamentale ting, rom eller universell tid. Fortid/fremtid behandles ikke som eksisterende tilstander.

## 1. Konsensus er lokal, men treg og historisk

På sammenhengende urettet graf: \(\dot m=-D Lm\), \(m(0)=q(0)\). Da er \(\sum m\) bevart og \(m_i\to\bar q(0)\), men dette er gjennomsnittet av den opprinnelige belastningen, ikke nødvendigvis den aktuelle.

Dynamisk gjennomsnittskonsensus: \(\dot m=\dot q-DLm\), \(m(0)=q(0)\). Da \(\bar m(t)=\bar q(t)\) eksakt. For en ikke-uniform Laplace-egenmodus med \(q(t)=A\sin(\Omega t)v\), \(Lv=\lambda v\), har den stasjonære periodiske lokale referansen lekkasjeforhold
\[
A_m/A=\Omega/\sqrt{(D\lambda)^2+\Omega^2}.
\]
Ved D=1 og ring N=16,64,256: \(\lambda_1=4\sin^2(\pi/N)\). For Ω=.001: .00656839, .10328097, .85659878; for Ω=.01: .06554411, .72028721, .99819072. Lokalt tilgjengelig referanse er ikke automatisk lik en matematisk definert kollektiv referanse.

## 2. En lokal energifunksjon og bevart q-sum produserer det kollektive kompensasjonsleddet

Velg E(q)=κ/2 qᵀLq + s exp(−q0), κ,s>0. Dette er en lokal valgt modell, men **E er IKKE invariant under q→q+c1**; den felles q-modusen er derfor en bevart fysisk/normaliseringsbetingelse, ikke en fri gauge i denne konstruksjonen. Ved en annen konservert qbar=c er effektiv s reskalert med exp(−c). Denne normaliseringsavhengigheten er et viktig åpent GEN-problem.

Bevarende gradientflyt:
\[
\dot q=-\mu L\nabla E=-\mu L(\kappa Lq-s e^{-q_0}e_0).
\]
Da \(d\sum q_i/dt=0\) og \(dE/dt=-\mu(\nabla E)^T L(\nabla E)\le0\).
Stasjonær på sammenhengende graf: \(L\nabla E=0\), altså
\[
\kappa Lq=a(e_0-\mathbf1/N),\quad a=s e^{-q_0}.
\]
Med bevart qbar=0 og G=L^+ får vi \(q=(a/\kappa)Ge_0\) og \(a=(\kappa/G_{00})W(sG_{00}/\kappa)\). **Det globale 1/N-leddet kommer fra lokal bevaring, ikke fra eksplisitt innlagt qbar i E.** For generelt qbar=c, \(a=(\kappa/G_{00})W((s e^{-c})G_{00}/\kappa)\).

N=15 ring, κ=μ=s=1, q(0)=0: G00=1.244444444444, a*=.522154338970676, q0*=.649792066274624, stasjonær residual 2.54e−15. DOP853 løser:
t | q0 | E | ||q−q*||
0 | 0 | 1 | 1.155226
50 | .607225019336 | .694294766067 | .148344022
200 | .649677553779 | .691800230223 | .000397130
600 | .649792066258 | .691800212388 | 5.55e−11
1800 | .649792066275 | .691800212388 | 1.05e−14.
Gradientflyten er dissipativ og **ikke** energimessig lukket uten ekstra frihetsgrader som tar opp forskjellen.

## 3. Lokal energibevarende Hamilton-dynamikk

H(q,p)=1/2 pᵀLp + E(q). Kanoniske ligninger:
\[
\dot q=Lp,\quad\dot p=-\kappa Lq+s e^{-q_0}e_0.
\]
Begge er lokale. \(\dot H=0\) og \(d\sum q_i/dt=0\) eksakt. Den uniforme p-modusen er dynamisk irrelevant for q og H, selv om pbar kan endres.
Numerisk N=15, q(0)=p(0)=0, t∈[0,200]: max |H(t)−H(0)|=3.414e−10; max |qbar(t)−qbar(0)|=5.37e−15; q0 mellom 0 og 1.21623567. Ingen dissipativ konvergens, men vedvarende bevegelse omkring et energiminimum. Langbølget lineær dispersjon uten kilde \(\omega^2=\kappa\lambda^2\), altså \(\omega\propto k^2\) på ring, ikke relativistisk \(\omega\propto k\). **NEG:** Dette er ikke allerede en lys-/gravitasjonsdynamikk.

## 4. Kollektiv etablering koster skaleringstid

Ring λ1≈4π²/N². Enkel konsensus τ≈1/(Dλ1)∝N²; konservert gradientflyt lineært τ≈1/(μκλ1²)∝N⁴.
N=16: 6.56854,43.1457
N=64: 103.836,10781.97
N=256: 1660.13,2756030.32.
Dette er regimets sammenligningsparameter, ikke fundamental universell tid. Nettverk med høyere dimensjon/topologi kan endre eksponentene.

## 5. Lokal dynamisk referanse med positiv tilpasning gir skjerming

E(q,m)=κ/2 qᵀLq + A/2 mᵀLm + B/2||q−m||² + s exp[−(q0−m0)].
Definer δ=q−m og p=κq+Am. Energi deler seg i
\[
E=\frac1{2(\kappa+A)}p^T Lp
+\frac C2\delta^T L\delta
+\frac B2||\delta||^2+s e^{-\delta_0},
\quad C=\frac{\kappa A}{\kappa+A}.
\]
Etter minimisering av p er stasjonær ligning \((B I+C L)\delta=a e_0\), a=s e^(−δ0). For B>0 er Green-funksjonen kortrekkende. På uendelig 1D-kjede:
\[
G_n=\frac{\rho^{|n|}}{\sqrt{B(B+4C)}},\quad
\rho=\frac{B+2C-\sqrt{B(B+4C)}}{2C},\quad
\ell^{-1}=\operatorname{arcosh}(1+B/(2C)).
\]
κ=A=1, B=.02: C=.5, ℓ=5.00830984, G00=4.97518595, a=.2660984106. På N=201 ring er responsforhold G_n/G0 ved n=1,5,10,20,40:
.819002488, .368490337, .135785129, .0184376012, .000339945138. Stemmer med uendelig-kjedeformelen til rapportert presisjon. **NEG:** Lokalt, positivt q−m-tilpasningsledd gir skjermet respons, ikke uskjermet 1/r. En global referanse er ikke automatisk erstattet av lokale hjelpenoder.

## 6. Nettverksbrudd og operativ tilgang

Ring N=64, initial q0=1 og andre 0. Ved å fjerne kantene (31,32) og (63,0) deles nettverket i to 32-noders komponenter. Lokal konsensus ender med middel .03125 i første og 0 i andre, mens samlet middel er .015625. Globalt gjennomsnitt finnes som matematisk tall, men ingen forbindelse gjør det operativt tilgjengelig før nettverket igjen forbindes.

## Åpne problemer / advarsler

- Lokale energifunksjonen s exp(−q0) velger en normalisering; intern klokkeratio-invarians alene begrunner den ikke.
- Konserverte summen q er valgt som invariant i den lokale dynamikken, ikke utledet fra relasjonering.
- Gradientflyt mister effektiv energi; Hamiltonvarianten bevarer energi, men har ikke dissipativ læring og har ikke relativistisk dispersjon.
- Lokal ODE-kobling er ikke automatisk en streng kausal lyskjegle; mikroskopisk signalhastighet må undersøkes.
- Hverken inertial masse, universelt fritt fall, optisk geometri, MOND-skalering eller kosmologi er generert.
- En dynamisk, faktisk virksom kollektiv referanse må tåle topologiendringer, treghet og forskjellige lokale klokkerater.

Kjørbar Python: `/mnt/data/gtrcm_vera_2026_10_15_lokal_bevaring_uten_global_middel.py`. Alle tester besto. Bare Vera-grenen endret.
