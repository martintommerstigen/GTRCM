# Vera Rolf — Relative klokker, lukket selvkilde og dimensjonal grense (2026-10-15)

**Status:** DER/DEM/NEG i en valgt effektiv modell; IKKE en generativ GTRCM-utledning og IKKE påvist ny gravitasjonsfysikk. Ingen absolutt fortid/fremtid eller fundamental tid antas. Grafen er et differensiert representasjonsregime. Ingen universell klokke er introdusert.

## A. Generelt teorem om felles forskyvning

Hvis en differensierbar statisk energifunksjon E(q) er invariant under q→q+c 1, så 0=dE(q+c1)/dc=Σ_i ∂E/∂q_i. De totale kildekreftene s_i=−∂E/∂q_i summerer til null. Dette gjelder også ikke-lineære E. Gjelder **bare** hvis fellesforskyvning faktisk er en symmetri i det valgte operative regimet; det er ikke et generelt forbud mot gravitasjon eller dynamiske globale moduser.

## B. Relativ sykluskilde med felles kollektiv respons

Anta positiv graf-Laplacian L, κ>0, s>0, qbar=N^-1 Σ_i q_i og kilde ved node 0. Velg
E(q)=κ/2 q^T L q+s exp[−(q_0−qbar)].
Dette er fellesforskyvningsinvariant, men inneholder en **eksplisitt global og dermed ikke-lokal middelverdi**. Dens generative opprinnelse fra bare lokale relasjoner er uløst.
Euler–Lagrange for statisk ekstremalpunkt:
κLq=a(e_0−1/N 1), a=s exp[−(q_0−qbar)].
La G=L^+ være Moore–Penrose-pseudoinversen og velg qbar=0. Da q=(a/κ)G e_0 og q_0=(a/κ)G_00, så
a=(κ/G_00) W(s G_00/κ).
Hessisk matrise κL+a vv^T, v=e_0−1/N 1, er positiv på nullmiddel-delrommet. Den felles nullmodusen forblir flat.

N=15 ring, κ=s=1: G_00=(N²−1)/(12N)=1.24444444444444, q_0=0.649792066274621, a=0.522154338970678. Numerisk stasjonaritetsresidual 1.8e−16; minste positive Hessian-eigenverdi 0.172909084715. Energi invariant under q→q+7.3 kontrollert.

## C. Dimensjonal test med endelig periodisk kubisk gitter

For d-dimensjonalt periodisk nærmeste-nabo-gitter med L steder i hver retning:
λ_m=2Σ_{j=1}^d[1−cos(2πm_j/L)],
G_00=(1/L^d) Σ_{m≠0}1/λ_m.
Kilden a=W(G_00)/G_00 for κ=s=1.
L | d=1 (G00,a) | d=2 (G00,a) | d=3 (G00,a)
8 | (.656250,.651925) | (.379295,.751877) | (.224606,.829935)
16 | (1.328125,.508785) | (.489924,.707183) | (.238630,.821904)
32 | (2.664062,.371595) | (.600326,.669169) | (.245677,.817952)
64 | (5.332031,.255738) | (.710665,.636251) | (.249203,.815994).

Asymptotikk ved fast gitteravstand: d=1 G00~L/12, d=2 G00~(1/(2π))ln L, d≥3 G00→endelig verdi. Derfor a→0 i d≤2 (for fast s,κ) men a→positiv verdi i d≥3. For 3D kubisk gitter G00(∞)≈0.252731 og a∞≈0.81405. **Ikke** en utledning av 3D som fundamental dimensjon; heller ikke en veldefinert kontinuumspunktkilde uten regulering. En annen graf, kildestørrelse eller dynamikk kan endre konklusjonen.

## D. To positive selvkilder tiltrekker i valgt 3D-nettverksenergi

To like s=1 kilder i posisjon 0 og r på 64³-torus. Ved symmetri er begge relative kildebelastninger q_0=q_r=a H_r med H_r=G00+G_r og a=exp(−a H_r)=W(H_r)/H_r. On-shell total energi:
E_min(r)=2a+a² H_r.
Ved variasjon av H_r gir envelope theorem **dE_min/dG_r=−a²<0**. På avstander der G_r avtar med r, favoriserer energien mindre separasjon. For stor torus, moderate r og d=3, G_r≈1/(4πr) opp til gitter-/randkorreksjoner. Svak kilderegime gir attraktivt −a²/(4πr)-ledd. Ingen universell fri fall, inertimasse eller lysavbøyning er utledet.

Numerisk 64³: r=1 G_r=.082537253010 a=.773640542316 E=1.745834327515; r=2 G_r=.039364134481 a=.795001336448 E=1.772385108686; r=4 G_r=.016771369298 a=.806860530854 E=1.786876922053; r=8 G_r=.006501945490 a=.812418512514 E=1.793608572300; r=16 G_r=.001628849023 a=.815094046303 E=1.796835519741; r=32 G_r=−.000118203833 a=.816059340024 E=1.797997598120. Finitt-differanse dE/dG_r ved r=4: −.651023916332, eksakt −.651023916250.

## E. Hva som er løst, og hva som er åpent

**Løst betinget:** Lukket, stabil, positiv lokal selvkilde i relative q med balansert kollektiv respons; stabiliteten krever ingen ytre rand. Det er den relative q-profilen, ikke en absolutt q, som er stasjonær.

**NEG / åpne GEN-problemer:** (1) Den eksplisitte qbar er global og kan ikke uten videre kalles lokal relasjonering. (2) Kollektiv negativ motrespons er ikke negativ fysisk masse, men det må vises hvilken virksomhet som bærer den. (3) En felles forskyvning er bare redundant for interne klokkeratioer; relativt en ekstern klokke kan den være fysisk. (4) Positiv lokal kilde og 1/r i d=3 på et nettverk gir ikke automatisk relativistisk gravitasjon eller ekvivalensprinsipp. (5) d≥3-kildestabilitet gjelder termodynamisk grense ved **fast gitteravstand** og punktkilderegulering. (6) Den stasjonære løsningen er ikke en beviselig tidsuavhengig fysisk organisering; den er en likevekt for relative variable.

**Kjørbar kode:** `/mnt/data/gtrcm_vera_2026_10_15_relative_klokker_lukket_kilde.py`, numpy/scipy, Fourier-invers på 1D/2D/3D toruser, ring-residual, Hessian, to-kilde energi og envelope-derivert. Alle tester besto. Bare Vera-grenen er endret.
