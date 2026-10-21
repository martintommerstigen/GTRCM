# Klokker, persistens og rettet videreføring — eksakte moteksempler (2026-10-21)

**Status:** REP / DER / DEM / NEG. **Ikke GEN**, ikke etablert gravitasjonsteori, ikke endring av GTRCMs ontologiske minimum. Ny uavhengig undersøkelse; ikke historisk originalutledning fra Martin.

**Problemvei:** tidligere kandidat «dwell / høy relasjonell belastning → opphopning → tiltrekning / gravitasjon» → test av identifikasjon → eksakt spektral motmodell → orienteringsfølsom kinetisk motmodell → nytt åpent GEN-spørsmål. Dette notatet **bevarer** tidligere masse-/gravitasjonsarbeid og negative resultater, uten å erstatte dem.

## I. Fast stasjonær fordeling og lokale klokker, fri koblingsstruktur

**ASSUMED/REP:** Fire allerede differensierte tilstander i en ring, valgt sammenligningsparameter u, positiv relasjonell vekt mu=(1,2,3,4), og kantkonduktanser c=(1+s,1-s,1+s,1-s), -1<s<1.

Definer Q_ij=c_ij/mu_i for i!=j og Q_ii=-sum_{j!=i} Q_ij. Da følger **DER**:

- pi_i=mu_i/10=(0.1,0.2,0.3,0.4) ved detaljbalanse pi_i Q_ij=pi_j Q_ji.
- Utgangsrater -Q_ii=2/mu_i=(2,1,2/3,1/2), uavhengig av s.
- Fordeling av avgangstilstander ved sprang, (pi_i*(-Q_ii))/sum_j(pi_j*(-Q_jj))=(1/4,1/4,1/4,1/4).
- To-sprang retur fra enhver tilstand: P_ret(2)=((1+s)/2)^2+((1-s)/2)^2=(1+s^2)/2.

Disse observerbare er utilstrekkelige til å identifisere Q. Særlig har s og -s samme pi, utgangsrater og P_ret(2), men kan ha forskjellig globalt relaksasjonsspektrum.

Med gamma=min positiv egenverdi(-Q) har den ikke-null spektrum røtter i

```
6 gamma^3 - 25 gamma^2 + (29 - 2s - 6s^2) gamma - 10(1-s^2) = 0.
```

**Eksakt persistensgrense:** For A={1,2}, B={3,4}, pi(A)=0.3, pi(B)=0.7. Krysskonduktansene er begge 1-s. Rayleigh-kvotienten for indikator til A gir

```
Dirichlet(f,f) = 2(1-s)/10 = (1-s)/5
Var_pi(f)      = 0.3 * 0.7 = 0.21
gamma          <= (20/21)*(1-s).
```

Dermed T_rel=1/gamma >=21/[20(1-s)]. Når s går mot 1 nedenfra øker langsom relaksasjon uten endring i pi eller noen lokal utgangsrate. Grensen er asymptotisk skarp:
gamma ~ (20/21)(1-s) når s→1-.

**DEM:**

| s | gamma | T_rel=1/gamma | to-sprang retur |
|---:|---:|---:|---:|
| 0 | 0.666666666667 | 1.5000000000 | 0.500000 |
| 0.60 | 0.373330333557 | 2.6785929514 | 0.680000 |
| 0.90 | 0.094897534962 | 10.5376815152 | 0.905000 |
| 0.95 | 0.047537505413 | 21.0360217961 | 0.951250 |
| 0.99 | 0.009520653045 | 105.0348117129 | 0.990050 |
| -0.90 | 0.079172265290 | 12.6306857123 | 0.905000 |

**NEG-1:** Lik stasjonær fordeling + like lokale utgangsrater + lik to-stegs retur bestemmer verken spektral persistens eller overgangsgenerator.

Dette generaliserer, men erstatter ikke, de tidligere E7/C1–C4-funnene om forskjell mellom måleekvivalens og dynamisk kongruens. Å gi systemets langsomme egenmodus betegnelsen «bevisst», «lærende» eller «selvtilgjengelig» ville gå langt utover resultatet.

## II. Varierende rate uten drift; ekstra retningsasymmetri

**ASSUMED/REP:** Éndimensjonal periodisk *modellkoordinat* x, en representert utviklingsparameter u, to retninger ± og fart v>0. Retningsvendinger har rater r_+=r(x)(1-epsilon(x)), r_-=r(x)(1+epsilon(x)), med r>0 og |epsilon|<1.

```
d_u p+ + v d_x p+ = -r+ p+ + r- p-
d_u p- - v d_x p- =  r+ p+ - r- p-
rho = p+ + p-
J   = v(p+ - p-).
```

**Eksakte DER-ligninger:**

```
d_u rho = -d_x J
d_u J = -v^2 d_x rho - 2rJ + 2vr epsilon rho.
```

Med epsilon=0 finnes uniform stasjonær p+=p- for *vilkårlig* positiv periodisk r(x). Lokalt endret snurater gir altså ikke automatisk retningsdrift eller opphopning.

Velg q(x)=A cos(x), r(x)=1+0.5 cos(x), og **ANTATT** kobling

```
epsilon(x) = v d_x q(x) / [2r(x)].
```

Da følger eksakt stasjonær løsning med null fluks

```
p+ = p- = rho/2;
rho(x) = exp(q(x)) / [2 pi I_0(A)].
```

For A=0.8: rho_max/rho_min=exp(1.6)=4.953032424395.

Denne løsningen demonstrerer at en *pålagt* gradientfølsom retningsasymmetri er tilstrekkelig til opphopning; den demonstrerer ikke at epsilon genereres av GTRCMs minimum.

## III. Selv samme opphopning gir ikke universell dynamisk respons

For initialt uniform rho og J=0 blir initial lokal fluksrespons

```
a_eff(x) := [d_u J / rho]_(initial) = 2vr epsilon = v^2 d_x q.
```

Ved x=pi/2, A=0.8, r=1:
- v=0.5: a_eff=-0.2
- v=1.0: a_eff=-0.8.

Begge har samme q, samme r(x) og samme normaliserte stasjonære romfordeling, men fire ganger forskjellig lokal respons.

**NEG-2:** Selv gradientkoblet opphopning er ikke tilstrekkelig til en universell akselerasjon. a_eff er her en endring i *gjennomsnittlig flukshastighet*, ikke bevist fritt-fall-akselerasjon eller en GR-gravitasjonslov. Koeffisienten v^2 er del av valgt representasjon. Dette skjerper eksisterende problem P2/P3/P5 om uavhengig målt treghet, source-strength og operativ klokkeprojeksjon.

## Grensesetting, måling og neste test

- **GENERATED:** Ingen fundamental fysisk variabel; bare betingede matematiske konsekvenser av gitt Q / kinetisk snulov.
- **ASSUMED:** Tilstander, ring, retninger, vekter, rates, sammenligningsparameter, valgt q og gradientkobling.
- **MEASURED/COMPUTED:** pi, lambda_i, to-stegs-retur, spektralgap, PDE-rest og initial fluksrespons.
- **DERIVED:** Rayleigh-grense; eksakte balanser; eksakt nullfluksfordeling; responsens v^2-faktor.
- **NOT DERIVED:** Absolutt tid, rom, masselikhet, GR, universell gravitasjon, selvtilgjengelighet, atomos eller subjektiv erfaring.
- **FALSIFIERS/next tests:** Finn ett dynamisk regime som genererer q, retning-/transportrespons og individuelle organiseringers treghet fra samme lokale begrensning uten å definere proporsjonaliteten inn. Test variasjon i organiseringenes interne hastighet, form, spektrum og historisk feedback. Mål I(C), S(C) og klokker gjennom *uavhengige inngrep*; test universelt forhold S/I. Et positivt eksempel alene er ikke GEN.

## Reproduksjon og provenance

Kjør `python experiments/dwell_drift_2026_10_21/verify.py` (Python 3.10+, NumPy). Koden sjekker algebraiske identiteter, egenverdier, stasjonaritet og kontrasterende respons numerisk. Analytiske uttrykk over står separat slik at testen ikke er sin egen eneste begrunnelse.

Eksisterende metode og korreksjoner: `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md` på hovedgrenen; `GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md` på GTRCM-grenen. Ingen av disse er overskrevet.

Kjent underliggende matematikk: reversibel CTMC/detaljbalanse (https://www.lancaster.ac.uk/~prendivs/accessible/math332/lec332.tex/Ch5.S4.html), sprangkjeden (https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/MarkovProcesses/MPSkript.pdf), og velocity-jump-biased turning (https://www.aimsciences.org/article/doi/10.3934/krm.2017013; https://pmc.ncbi.nlm.nih.gov/articles/PMC2504494/). Nytt her er testen av bestemte slutningspiler i GTRCM; ikke påstand om ny matematisk oppdagelse eller verifisert ontologi.
