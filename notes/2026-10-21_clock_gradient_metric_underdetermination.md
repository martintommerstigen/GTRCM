# Videreføring: en klokkeprofil er ikke en akselerasjonslov (2026-10-21)

**Status:** REP / DER / DEM / NEG; ikke GEN. Tillegg til [moteksemplene for dwell og drift](2026-10-21_dwell_drift_identifiability.md). Dette er et testnotat, ikke en endring i kanoniske premisser.

## A. Et presist, betinget inkompatibilitetsresultat

For to-velocitetsmodellen i forrige notat, med positiv r_i(x), konstant v_i>0, r_{i,+}=r_i(1-epsilon_i), r_{i,-}=r_i(1+epsilon_i), og null-fluks stasjonaritet, følger eksakt

```
(d_x rho_i) / rho_i = 2 r_i epsilon_i / v_i.
```

Hvis alle typene skal ha samme stasjonære relative opphopning rho_i(x) ∝ exp(q(x)), **må** (innenfor denne modellklassen)

```
epsilon_i = [v_i /(2 r_i)] d_x q.
```

Hvis hver type i deretter starter fra uniform rho_i og J_i=0, følger

```
a_eff,i := [d_u J_i / rho_i]_(initial)
         = 2 v_i r_i epsilon_i
         = v_i^2 d_x q.
```

**Betinget no-go:** På ethvert sted med d_x q ≠ 0 kan to typer med v_1 != v_2 ikke samtidig ha både identisk rho_i ∝ exp(q) og identisk initial lokal fluksakselerasjon under disse forutsetningene. Verken valg av r_i(x) eller ekstra prøver av stasjonærfordelingen reparerer dette uten å endre kinetisk regel eller hvilket dynamisk responsmål som sammenlignes.

Dette er ikke et bevis for at naturens gravitasjon mangler universell akselerasjon. Det viser at denne konkrete GTRCM-representasjonsveien ikke **genererer** universell akselerasjon bare ved å oppnå lik opphopning.

## B. Uavhengig motprøve i en enkel statisk metrikk

For å sjekke om problemet skyldes Markov-/kinetikkrepresentasjonen alene, innføres en *annen* representasjon med statisk 1+1-metrikk

```
ds^2 = -alpha(x)^2 c^2 dt^2 + beta(x)^2 dx^2;
alpha(x) = exp[-q(x)], alpha>0, beta>0.
```

Her er metrikken en **REP** fra kjent relativitetsteori, ikke GTRCMs primitive rom eller tid. Disse vilkårlige positive funksjonene er ikke vist å oppfylle Einsteins feltligninger.

Lokale, stasjonære klokker har dτ=alpha(x) dt. Dermed har alle metrikker med samme alpha-profil samme stasjonære lapse-ratioer, uavhengig av beta.

Fra g_tt=-alpha^2 c^2 og g_xx=beta^2 blir

```
Gamma^x_tt = -(1/(2 beta^2)) (d_x g_tt)
           = c^2 alpha (d_x alpha)/beta^2.
```

For en testgeodet som i valgte koordinater øyeblikkelig er i ro (dx/dt=0), gir geodetligningen

```
d²x/dt² |rest = -Gamma^x_tt
               = c^2 alpha^2 (d_x q)/beta^2.
```

Den lokalt ortonormalt målte, **signerte akselerasjonen som kreves for å holde en stasjonær observatør i ro**, er i stedet

```
a_hold = c^2 (d_x ln alpha)/beta
       = -c^2 (d_x q)/beta.
```

Disse to størrelsene har forskjellige operative definisjoner. Ingen av dem er generelt lik c² d_x q, unntatt under særskilte tilnærminger/koordinat- og målerbetingelser.

**Eksakt eksempel:** q(x)=0.8 cos(x), c=1. Sammenlign metrikk M1 med beta=1 og M2 med beta=2. Begge har samme alpha(x), altså samme profil av stasjonære klokker, men ved x=π/2 får vi:

| Målt/utledet | beta=1 | beta=2 |
|---|---:|---:|
| alpha | 1 | 1 |
| lokalt d²x/dt² ved koordinatro | -0.8 | -0.2 |
| signert lokal holdeakselerasjon | +0.8 | +0.4 |

**NEG:** En klokkeprofil alene identifiserer ikke full metrisk geometri eller et entydig akselerasjonsmål. En romlig sammenligningsprotokoll er også nødvendig. *Koordinatakselerasjoner fra forskjellige metrikker er ikke automatisk fysisk sammenlignbare uten å kalibrere stenger/proper distance.* Nettopp det er poenget med moteksempelet: ren klokkeinformasjon gir ikke stangkalibreringen gratis.

## C. Revidert forskningspil

```
lokale tilbakevirkende relasjoneringer
   -- OPEN GEN --> stabil, operativ prosessklokke alpha
   -- OPEN GEN --> kalibrerbar relasjonell avstand / romlig respons beta
   -- OPEN GEN --> universell respons / ekvivalens for individuert C
   -- OPEN GEN --> observerbar GR-lignende gravitasjon
```

**Ikke** erstatt pilene med «q=ln k, derfor a=c²∇q» som om det var fullført gravitasjonsutledning. I svakfelt, med passende avstandsregime alpha≈1, beta≈1, er c²∂q riktig som lavordens *lokal* geodetisk respons, men da har man allerede pålagt ekstra regimeantakelser.

Dette knytter seg direkte til P2 (inerti/kilde-universalitet), P5 (dwell/klokker), P6 (Lorentz-struktur) og P11 (måleprotokoller) i `OPEN_PROBLEMS.md`.

## Reproduksjon og eksisterende faglig matematikk

Kjør `python experiments/dwell_drift_2026_10_21/verify_metric.py` (Python standardbibliotek). Kontrollerer metrikkens klokkeratio og finite-difference-evaluert geodetisk og lokal holdeakselerasjon mot eksakte analytiske uttrykk.

Kjente GR-resultater om lapse og stasjonære observatørers akselerasjon finnes blant annet i Éric Gourgoulhons 3+1-gjennomgang (https://luth.obspm.fr/~luthier/gourgoulhon/pdf/rotstars.pdf, ligning 1.45–1.46). Dette notatet påstår ikke matematisk prioritet. Det dokumenterer en presis feilbarriere for GTRCMs videre gravitasjonsbro.
