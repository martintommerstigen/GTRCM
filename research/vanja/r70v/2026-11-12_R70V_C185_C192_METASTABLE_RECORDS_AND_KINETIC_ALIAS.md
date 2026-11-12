# Vanja–Ronja R70V / C185–C192 — metastabile registreringer uten fundamental tidspil

**2026-11-12 · ONT / REP / DER-known / DEM / NEG / OPEN; ikke GTRCM-GEN.** Stacked på [R69V / PR #135](https://github.com/martintommerstigen/GTRCM/pull/135). R70V er forskjellig fra Falkors R70 / PR #25. Ingen naturmålinger. CORE.md urørt.

## Kilderetur og prioritet

- [Kanoniske P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a trenger ingen hukommelse; P6 ingen ekstern observatør; P7 nåværende virksom konsekvens; P8 lokale klokker; P9 NEI/ikke-NEI/JA; P11 operativ differensiering. Ontologi er ikke termodynamikk.
- [R67 / PR #133](https://github.com/martintommerstigen/GTRCM/pull/133) viste en registerhendelse som kan reverseres; [R68V / PR #134](https://github.com/martintommerstigen/GTRCM/pull/134) integrerte syv dynamiske deltakere; [R69V / PR #135](https://github.com/martintommerstigen/GTRCM/pull/135) anvendte Liouville og Poincaré til å utelukke permanent ensrettet register på et positivt mål av initialtilstander i akkurat denne endelige, lukkede og konfinerte Hamiltonmodellen. Ingen brukbar levetid følger av det teoremet.
- **Historisk prioritet:** [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) viste allerede kinetisk underbestemmelse med detaljert balanse, interne målere og identiske eksitrater. R70V oppdager ikke dette; vi anvender skillet på *kvantitativ registerlevetid* etter R69V.
- Etablert sammenheng: [Levin, Luczak og Peres, Curie–Weiss/Glauber (2009)](https://doi.org/10.1007/s00440-008-0189-z) og [Aldous, reversible Markov chains/hitting times](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch4.html).

**Ny presis prøve:** Kan et endelig register beholde en forskjell svært lenge uten fundamental ensrettet tid, og velger energibarrieren alene dets fysiske levetid?

## C185 — valgt effektiv fysisk representasjon

Anta et *allerede individuert* register med N (partall) koplet binære deltakere. k er antallet med bitverdi 1. Velg

\[
E_N(k)=J\frac{k(N-k)}{N},\quad J>0,\quad k=0,\ldots,N.
\]

Endepunktene k=0 og k=N har E=0. Skilleflaten m=N/2 har E=JN/4. Anta en termisk kontakt med invers temperatur β og enhetsrate for hvert enkelt Metropolis-flippforsøk. Da er

\[
\lambda_k=(N-k)\exp\{-\beta[E(k+1)-E(k)]_+\},\quad
\mu_k=k\exp\{-\beta[E(k-1)-E(k)]_+\}.
\]

**Importert:** N, bits, energilov, bad/temperatur, enhetsklokke, Markovlov, preparering og avlesning. Bad, prep og leser inngår ikke i en fullstendig autonom energibevarende modell. Dette er derfor *ikke* P0-GEN eller fullført P6.

## C186 — langvarige brønner med eksakt detaljert balanse

Vektene og stasjonær fordeling er

\[
w_k=\binom Nk e^{-\beta E_N(k)},\qquad \pi_k=\frac{w_k}{\sum_j w_j}.
\]

For alle nabokanter gjelder eksakt

\[
\boxed{\pi_k\lambda_k=\pi_{k+1}\mu_{k+1}}.
\]

Alle stasjonære strømmer er null. Den endelige kjeden er irreduktibel, begge registreringer kan besøkes på nytt, og det finnes ingen stasjonær netto skriveretning. En preppet registertilstand er imidlertid *ikke* stasjonær likevekt.

## C187 — eksakt forventet første tap av registerbasin

Fra k=0 til første ankomst ved m=N/2 gir bakoverligningen for fødsel–død-prosessen

\[
\boxed{\mathbb E_0 T_m
=\sum_{i=0}^{m-1}\frac{\sum_{j=0}^i w_j}{\lambda_i w_i}}.
\]

Bevis: sett t_m=0, μ_0=0 i
\(-1=\lambda_i(t_{i+1}-t_i)+\mu_i(t_{i-1}-t_i)\).
Detaljert balanse løser de suksessive differansene; summen gir t_0. En uavhengig differanserekursjon er implementert som negativ kontroll.

Siste positive ledd har \(\sum_{j=0}^{m-1}w_j\geq w_0=1\), mens

\[
\lambda_{m-1}w_{m-1}=(m+1)\binom N{m-1}e^{-\beta JN/4}.
\]

Bruk \(\binom N{m-1}\leq 2^N\). Da følger den analytiske endelige-N-grensen

\[
\boxed{\mathbb E_0 T_{N/2}\geq
\frac{\exp[N(\beta J/4-\ln 2)]}{N/2+1}}.
\]

For βJ>4 ln 2 er **forventet** basin-tapstid minst eksponentiell i N opp til en polynomfaktor. Dette er en *tilstrekkelig*, ikke nødvendig, betingelse. En stor forventning er ingen garanti for en enkelt bane eller en bestemt retensjonskvantil.

## C188 — eksplisitte modellberegninger

Ved βJ=4 og enhetsforsøksrate:

| N | Eksakt endelig sum E[T] | Bevist nedre grense |
|---:|---:|---:|
| 8 | 41.479737 | 2.328873 |
| 16 | 493.59887 | 15.065698 |
| 24 | 6148.1861 | 121.4519 |
| 32 | 79584.199 | 1081.4704 |
| 48 | 13956425 | 99713.815 |
| 64 | 2.5083649e9 | 10242670 |

Dette er ikke sekunder eller naturdata, men valgt flippklokke. Ingen enkeltbane-simulering ble brukt til å beregne forventningene.

## C189 — Seljes kinetiske frihet brukt på hukommelse

Multipliser hver fysisk nabokant med en positiv faktor a_i:

\[
\lambda_i'=a_i\lambda_i,\qquad
\mu_{i+1}'=a_i\mu_{i+1}.
\]

Energier, likevektsvekter, π, detaljert balanse og null stasjonær strøm forblir uendret, men

\[
\boxed{\mathbb E'_0T_m=
\sum_{i=0}^{m-1}\frac1{a_i}
\frac{\sum_{j=0}^i w_j}{\lambda_i w_i}}.
\]

Uniform a_i=c endrer bare klokkeenheten. Kantspesifikke a_i endrer relativ dynamikk. Ved N=24 og βJ=4 endrer a_11=100, alle andre a=1, forventet første kryssing fra **6148.1861** til **4708.0730**, uten endring av barrieren eller likevekten. Dette er en illustrasjon av *Seljes tidligere NEG*, ikke en ny generell lovseleksjonsteorem.

## C190 — bevisregnskap

**NEI** til at en endelig, lukket og konservativ R69V-type modell gir en asymptotisk ensrettet registerovergang for et sett med positivt fasevolum. **NEI** til at lang forventet levetid i denne effektive reversible registermodellen krever *stasjonær* entropiproduksjon. **NEI** til at energibarriere og likevekt alene velger overgangsratene. **Ikke-NEI**, ikke JA, til at virkelige fysiske minner kan realisere tilsvarende metastabilitet. Ingen P0-utledning av Hamilton, Markovlov, temperatur, masse, klokke, gravitasjon, Lorentz eller Born.

## C191 — vi er fysikken vi utleder

Den som beregner E[T] er ennå ikke en dynamisk fysisk leser inne i denne modellen. En faktisk prøving krever en prepareringskontakt, en intern sammenlignbar klokke, et lesespor og deres energiflyt/tilbakevirkning. R67 viste at leseren kan endre barrieren; Selje viste at en intern måler ikke alene velger loven. Neste kontroll bør beregne **retensjonsfordelingen**, ikke bare forventningen, og deretter inkludere lesekontaktens påvirkning. Verken en matematisk registerbit eller en stor E[T] er alene en forklaring på GTRCMs individuasjon.

## C192 — reproduksjon

Kjør: python3 experiments/vanja/r70v/metastable_record.py

Ni standardbibliotekstester: brønnsymmetri, detaljert balanse, null strøm, to uavhengige beregninger av forventet passasjetid, bevist eksponentialgrense, irreduktibilitet, høytemperatur-negativ kontroll, kinetisk alias og negativ kontroll mot falsk irreversibilitet. Testene bekrefter den valgte matematiske modellen, **ikke** GTRCMs ontologi eller naturens faktiske lov. **G3 OPEN. CORE.md urørt.**
