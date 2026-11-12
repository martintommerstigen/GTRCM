# Vanja–Ronja R71V / C193–C200 — samme middelminne, forskjellig retensjon

**2026-11-12 · ONT / REP / DER-known / DEM / NEG / OPEN; ikke GEN.** Stacked på [R70V / PR #136](https://github.com/martintommerstigen/GTRCM/pull/136). Ingen naturmålinger; CORE.md og main urørt.

## C193 — kilderetur før ny påstand

- [Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a krever ikke hukommelse; P6 ingen privilegert observatør; P7 nåværende virksom konsekvens; P8 lokale klokkesammenligninger; P9 NEI/ikke-NEI/JA; P11 operativt belegg.
- [Selje / PR #11 (28. oktober)](https://github.com/martintommerstigen/GTRCM/pull/11) viste **allerede sterkere kinetisk underbestemmelse** med kilde, intern måler, klokke, senere fysisk vinnerregister og til og med identiske utgangsrater. Kinetisk lovfrihet, klokkerace og krav om fysisk latch har **Seljes prioritet**.
- [R69V / PR #135](https://github.com/martintommerstigen/GTRCM/pull/135) anvendte kjent Poincaré-tilbakekomst på en lukket Hamiltonsk syvkroppsmodell. [R70V / PR #136](https://github.com/martintommerstigen/GTRCM/pull/136) byttet eksplisitt til et **annet, importert termisk Markovregister**, og utledet lang forventet første-passasjetid, men ikke hele retensjonsfordelingen.
- **Nytt, snevert spørsmål:** Kan to reversible registerlover ha samme energi, likevekt **og forventet retensjon**, men forskjellige retensjonsfordelinger som en intern referanseprosess kan skille? Ja, eksakt i R70V-klassen. Kjent fase-type/CTMC-matematikk, nytt kvantitativt moteksempel for denne undersøkelsen, ikke ny fundamental naturlov.

## C194 — minimal negativ kontroll

R70V har N binære deltakere med \(E_N(k)=Jk(N-k)/N\), hvor k er antall enere. Velg \(N=4\), \(\beta J=0\), start \(k=0\), og første tap \(T=\inf\{t:k(t)=2\}\). Null energibarriere er **bevisst negativ kontroll**, ikke en påstand om metastabilitet. Med positive kantkonduktanser \(a_k\) er \(\lambda_k=(N-k)a_k\), \(\mu_{k+1}=(k+1)a_k\).

| | \(a_0\) | \(a_1\) | \(\lambda_0\) | \(\lambda_1\) | \(\mu_1\) |
|---|---:|---:|---:|---:|---:|
| A | 1 | 1 | 4 | 3 | 1 |
| B | 2 | 10/13 | 8 | 30/13 | 2 |

Andre kanter beholdes lik 1. Begge har samme energier, graf og stasjonære \(\pi_k=\binom4k/16\), og \(\pi_k\lambda_k=\pi_{k+1}\mu_{k+1}\) på hver kant. Null stasjonær strøm. **Utgangsratene er ikke like**; Seljes tidligere eksempel er sterkere på dette punktet.

## C195 — eksakt lik forventning

Sett \(a=\lambda_0,\ b=\lambda_1,\ d=\mu_1\) i de to transiente tilstandene 0 og 1, med 2 absorberende. Backward-ligningene gir

\[
\boxed{\mathbb E_0T=\frac{a+b+d}{ab}.}
\]

A gir \(8/12=2/3\); B gir \((160/13)/(240/13)=2/3\). Modellene har forskjellige relative kantforhold; dette er ikke bare en global omdefinering av klokkeenheten.

## C196 — full fordeling og eksakt varians

For \(\Phi(s)=\mathbb E_0[e^{-sT}]\) er

\[
(a+s)\Phi_0=a\Phi_1,\qquad
(b+d+s)\Phi_1=b+d\Phi_0,
\]

og dermed

\[
\boxed{\Phi(s)=\frac{ab}{s^2+(a+b+d)s+ab}.}
\]

\[
\boxed{\Phi_A(s)=\frac{12}{s^2+8s+12},\qquad
\Phi_B(s)=\frac{240}{13s^2+160s+240}.}
\]

Begge har \(-\Phi'(0)=2/3\), men \(\Phi_A\ne\Phi_B\), og

\[
\boxed{\operatorname{Var}_A(T)=\frac5{18},\qquad
\operatorname{Var}_B(T)=\frac{121}{360}.}
\]

**NEG:** Lik forventet levetid identifiserer ikke registerets kinetiske lov.

## C197 — en intern referanse som kan skille lovene

Legg til en **valgt** symmetrisk to-tilstandsreferanse \(C\in\{0,1\}\), med flipp begge veier med rate \(\nu>0\), preparert i \(C=0\). Første flipp \(T_C\) er eksponentialfordelt. Anta at referansen er uavhengig av registeret. Da er

\[
\boxed{P(T<T_C)=\mathbb E[e^{-\nu T}]=\Phi(\nu).}
\]

Ved \(\nu=1\):

\[
\boxed{P_A(T<T_C)=\frac47,\quad
P_B(T<T_C)=\frac{240}{413},\quad
\Delta=\frac{28}{2891}>0.}
\]

Dette er et mulig **relativt fysisk hendelsesskille**. En fysisk vinner-latch trengs dersom hendelsesordenen skal være tilgjengelig etter at begge hendelser er passert. Selje bygde tidligere en valgt latch i en annen modell. **Her er den ikke implementert.** Ingen autonom energibalanse for preparering, referanse og lesning er etablert; vi har ikke fullført P6.

## C198 — lik middelverdi, men forskjellig tidlig og sen risiko

Overlevelsen er

\[
S(t)=P(T>t)=
\frac{\rho_+e^{-\rho_-t}-\rho_-e^{-\rho_+t}}{\rho_+-\rho_-},
\]

der \(\rho_\pm=[(a+b+d)\pm\sqrt{(a+b+d)^2-4ab}]/2\).
For A er \(\rho_-=2,\rho_+=6\); for B er \(\rho_\pm=(80\pm4\sqrt{205})/13\).

| Retensjonsmål (valgte modellenheter) | A | B |
|---|---:|---:|
| Forventet tapstid | 0,666667 | 0,666667 |
| Median tapstid | 0,528788 | 0,498818 |
| Tid til 90 % har tapt registerbasin | 1,353282 | 1,420527 |
| \(P(T>0,25)\) | 0,798231 | 0,759919 |
| \(P(T>2)\) | 0,027470 | 0,036308 |

B gir flere tidlige tap, men også en lengre hale. Kurvene krysser. «Like lenge i gjennomsnitt» er ikke «samme fysiske retensjon». Ingen tall her er naturmålinger eller sekunder.

## C199 — generalisering og relativ klokke-gauge

For vilkårlig partalls-N, \(m=N/2\), løses \(\Phi_m=1\) og

\[
(\lambda_k+\mu_k+\nu)\Phi_k
=\lambda_k\Phi_{k+1}+\mu_k\Phi_{k-1},\qquad 0\le k<m.
\]

Det kjørbare programmet løser dette tridiagonalt uten simulering av enkeltforløp. Ved \(N=24,\beta J=4,\nu=1/6148.1861\) er \(P(T<T_C)\approx0,499858\). Når bare kantfaktor \(a_{11}=100\), blir den \(\approx0,566193\). Dette er en kvantitativ anvendelse av R70Vs og Seljes allerede kjente kinetiske frihet.

Når **alle** registerrater og referansens rate skaleres med samme \(c>0\), er \(\Phi_{cQ}(c\nu)=\Phi_Q(\nu)\). En intern hendelsessammenligning kan ikke identifisere absolutt klokkeenhet fra dette. Kjent CTMC-tidsbytte, tidligere drøftet i rikere form av Selje og Kaja.

## C200 — bevisregnskap og neste virkelige problem

**DER/NEG:** Samme energi, likevekt og forventet retensjon kan sameksistere med ulik full første-tapsfordeling. **DEM:** 11 standardbibliotekstester lokalt PASS: eksakte brøker, backward-løsning, retensjonskvantiler, detaljert balanse, klokkereskalering, R70V-kontinuitet og negative kontroller. **Ikke GEN:** Bits, temperatur, Markovgenerator, tid, referanse, initialpreparering og latch er importert; ingen naturmåling, ingen Born/Lorentz/gravitasjon/SM-utledning.

P7/P8/P11: En retensjonstid er ikke løsrevet fra en fysisk sammenligningsprotokoll. Forventningen er en analytikers komprimering av fordelingen, ikke et varig fysisk minne. P1a krever fortsatt ingen hukommelse. **G3 OPEN.**

Neste reelle motprøve: En endelig fysisk referanse og latch med energiflyt og tilbakevirkning. Overlever \(\Delta\) når uavhengighetsantakelsen fjernes? Det er åpent; ikke-NEI er ikke JA. Lovseleksjon av dynamiske kanalvekter er fortsatt det grunnleggende problemet.

**Reproduser:** python3 experiments/vanja/r71v/retention_clock_race.py. CORE.md urørt.
