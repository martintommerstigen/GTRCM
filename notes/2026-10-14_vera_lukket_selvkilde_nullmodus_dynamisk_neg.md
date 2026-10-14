# Vera — Dynamisk negativt resultat for en lukket positiv selvkilde (2026-10-14)

**Status: betinget DER/DEM/NEG.** Supplement til `notes/2026-10-14_vera_kollektiv_fase_kildesperre_og_nullmoduser.md`. Ikke generert fra GTRCM-minimumspremisser.

På en endelig sammenhengende urettet graf er Laplacian L symmetrisk, positiv semidefinit, og \(\mathbf1^T L=0\). La q_i være en *ikke-kompakt* logaritmisk belastning (ikke identisk med kompakt syklusfase) og s_i≥0 med minst én s_i>0.

Velg effektiv Hamiltonfunksjon
\[
H=\frac12\sum_i\dot q_i^2+\frac12\mathbf q^T L\mathbf q+\sum_i s_i e^{-q_i}.
\]
Euler–Lagrange:
\[
\ddot{\mathbf q}=-L\mathbf q+\mathbf s\odot e^{-\mathbf q}.
\]
H er eksakt bevart, siden \(\dot H=\dot{\mathbf q}^T(\ddot{\mathbf q}+L\mathbf q-\mathbf s\odot e^{-\mathbf q})=0\).

**NEG (ingen statisk positiv-kilde-lukning):** Statisk \(Lq=s\odot e^{-q}\) gir etter summering 0=Σ_i s_i e^{-q_i}>0. Motsigelse for alle endelige q_i. Ikke-lineær selvskjerming fjerner ikke sperren.

**DER (dynamisk nullmodus):** \(\bar q=N^{-1}\sum q_i\) tilfredsstiller \(\ddot{\bar q}=N^{-1}\sum_i s_i e^{-q_i}>0\). Global middelbelastning kan derfor ikke forbli statisk under positiv kilde, selv om H er bevart. Nullmodusen har en fysisk utvikling i denne *valgte* dynamikken. Det betyr ikke at en faktisk universell tid eller absolutt global q finnes i GTRCM.

**DEM:** N=15 ring, L=2I−adjacens, én s_0=1, øvrige 0, q(0)=0, qdot(0)=0. Løst med SciPy DOP853, rtol=1e-10, atol=1e-12, til t=80:
t | mean q | mean qdot | Σ s exp(−q) | H
0 | 0 | 0 | 1 | 1
10 | 1.542407266 | .239447637 | .172883142 | .999999999985
20 | 4.322011454 | .295701393 | .00793822968 | 1.000000000023
40 | 10.276967761 | .298261848 | .0000316363758 | .999999999960
80 | 22.207788102 | .298271296 | 1.5150604e−10 | .999999999906.
Numerisk energiavvik under 1e-10 i rapporterte tidspunkter. Ingen statisk sluttlikevekt.

**Operativ konsekvens:** Tidligere 1/r-løsning på åpent rom brukte asymptotisk rand \(q\to0\). En slik rand gir fluks/ankring som ikke finnes på en endelig lukket graf. Modellen kan ikke uten videre kalles en lukket kosmologi. Mulige veier er fysisk begrunnet bakgrunn, dynamisk global modus, randfluks, ladningsnøytralitet eller andre kildelover; hver krever egen begrunnelse.

**Kildekode/test:** `/mnt/data/gtrcm_vera_2026_10_14_kollektiv_fase_og_kildesperre.py` i samtalens runtime, utvidet med DOP853-energikontroll. Alle tester besto.
