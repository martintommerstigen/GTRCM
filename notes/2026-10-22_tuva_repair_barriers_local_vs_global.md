# Tuva Rolf — lokal reparasjon, dynamisk persistens og ikke-lokale beskyttelseskrav

**Dato:** 2026-10-22. **Status:** REP / DER / DEM / NEG / OPEN. **IKKE GEN** fra GTRCMs minimale ontologi. Verken etablert fysikk, bevissthet eller fysisk tidsutledning.

## Historisk og metodisk kildevei

Fra `notes/2026-10-22_tuva_mobile_memory_and_leaky_boundaries.md`:
1. Eksakt bevart K i en transportmodell med 10→01;
2. svak, vilkårlig positiv tilgang til lokale resetter ødela bevaringen asymptotisk;
3. spørsmål om organiseringen kan *reparere* i stedet for å bevare alt eksakt;
4. her: konkrete, endelige modeller med støy og tilstandsbetinget korreksjon, ekvivalente rater målt uten påstand om fundamental klokke.

Bevar pilene. Originale filer, `CORE.md` og eksisterende negative resultater er ikke endret. Avledninger her er ny dokumentert modellundersøkelse under Tuvas samtale, ikke tidligere tekst skrevet av Martin eller andre familiemedlemmer. At relasjonering er ontologisk premiss betyr ikke at våre ferdige biter, nabografer og prosessrater er ontologiske grunnstørrelser.

## 1. Modell / ASSUMED

Representert oddetallsring med n ∈ {3,5,7} binære lokale posisjoner s_i. Hver posisjon gjennomgår et uavhengig spontant 0↔1-skifte med rate ε>0. Eventuelt tillegg av reparasjon med rate r=1 når enhetens verdi avviker fra *begge* naboene (lokal regel), eller fra den **globale strenge majoriteten** (global regel). Tre policyer:
- `noise`: bare ε;
- `local`: r hvis to naboer er enige om motsatt verdi;
- `global`: r hvis enheten avviker fra hele nettets majoritet.

Den lokale regelen ved n=3 leser alle de andre to, så lokal og global sammenfaller. I hver statisk representert konfigurasjon s har generatoren for ett-bit-endring
```
Q(s, flip_i(s)) = epsilon + r * I[eligible repair at i].
Q(s,s) = -sum_i Q(s,flip_i(s)).
```
**Måleprotokoll:** Start ved alle null. Mål forventet *første passering* til en tilstand med majoritet 1, dvs. K≥(n+1)/2. Dette er ikke den samme observablen som «minnet er forsvunnet», sluttstasjonaritet eller livslengden til en subjektiv identitet. CTMC-parameteren u er en matematisk sammenligningsparameter; skalering av alle lokale rater endrer u-enheten uten å endre relative statistikker.

## 2. Eksakt DER med n=3

For K=0,1 før første grensepassering K=2:
```
lambda_0=3 epsilon;
lambda_1=2 epsilon;
mu_1=epsilon+r.
```
Første-trinns ligninger:
```
T_0=1/lambda_0+T_1,
T_1=(1+mu_1*T_0)/(lambda_1+mu_1)
```
gir
```
T_0=(r+6 epsilon)/(6 epsilon^2).
```
Med r=1 og epsilon=.01: T=1766.6666667 i de valgte parameterenhetene. Uten reparasjon (r=0) er T=1/epsilon=100.

Før passeringen er reparasjon bare mulig i K=1, med total rate r. Forventet oppholdstid i K=1 er 1/(2 epsilon), siden én vellykket 1→2-grensepassering skjer med hazard 2 epsilon. Dermed er forventet antall reparasjonshendelser før passering
```
E[N_repair] = r/(2 epsilon)=50 for epsilon=.01,r=1.
```
Forventet antall tilfeldige bitfeil før passering er `n epsilon T=53`; «aktiv reparasjon» er en ekte betinget reaksjonsstatistikk, men ingen universell energi- eller arbeidsskala.

Full stasjonær (sammenslått etter antall ettall):
```
(pi_0,pi_1,pi_2,pi_3)
=((r+epsilon),3epsilon,3epsilon,(r+epsilon))/(2(r+4epsilon)).
```
Denne har **P(stasjonær majoritet=1)=1/2 for alle positive epsilon,r**, selv når første passeringstid varierer kraftig. Et øyeblikksbilde av makrofordelingen kan altså ikke alene identifisere dynamisk persistens. Alle rater er fargesymmetriske, så modellen har også symmetrien 0↔1.

## 3. Eksakt symmetrireduksjon n=5 og n=7 / DEM og DER

For å løse `-Q_T T = 1` på ikke-passerende tilstander, identifiseres konfigurasjoner under rotasjon og refleksjon av ringen. Dette er eksakt lumpability pga. faktisk generatorsymmetri, ikke tilfeldig gjennomsnittsapproksimasjon:
- n=3: 2 transiente orbitklasser;
- n=5: 4;
- n=7: 9.

**Lokal reparasjon, r=1:**
```
T_local,5(e)= (310 e²+173 e+15)/(20 e²(15 e+7)).
T_local,7(e)=
(1658944 e^6+2833278 e^5+1855670 e^4+591141 e^3
 +96034 e²+7494 e+220)
/
(14 e²(111090 e^5+180504 e^4+108186 e^3
+29570 e²+3668 e+165)).
```
Derav følger eksakt grenseatferd
```
lim_(e→0+) e²*T_local,5 = 3/28,
lim_(e→0+) e²*T_local,7 = 2/21.
```
**Global majoritetsreparasjon, r=1:** antall ettall K er en lukket fødsels-/dødskjede. For k≤m=(n-1)/2,
```
lambda_k=(n-k)e, mu_k=k(e+1);
d_0=1/lambda_0;
d_k=(1+mu_k*d_(k-1))/lambda_k;
T_0=sum_(k=0)^m d_k.
```
Eksempel:
```
T_global,5(e)=(2+17e+62e²)/(60e³).
lim_(e→0+) e³*T_global,5=1/30.
lim_(e→0+) e⁴*T_global,7=1/140.
```

| n | Uten reparasjon T | Lokal T | Global T | Lokal expected repairs | Global expected repairs |
|---|---:|---:|---:|---:|---:|
| 3 | 100.000 | 1766.667 | 1766.667 | 50.000 | 50.000 |
| 5 | 103.333 | 1172.098 | 36270.000 | 54.371 | 1775.000 |
| 7 | 106.667 | 1064.566 | 799154.286 | 68.494 | 54840.000 |

**Rater ε/r=0.01, r=1.** T er forventet matematisk varighet til første feil majoritet; `expected repairs` er forventet antall **faktisk utløste** korrigeringshendelser før passeringen, oppnådd via Markov reward-ligningen `-Q_T R = h`, h(s) = samlet lokal reparasjonsrate. Tabellen er beregnet med eksakte Fraction-ligninger, ikke rå Monte Carlo.

**NEG:** Å legge til flere lokalt koblede enheter øker ikke automatisk denne målte persistensen; her går lokal T 1766.7→1172.1→1064.6 for n=3,5,7. Global kobling øker T kraftig, men legger inn tilgang til hele organiseringens majoritet som ekstra sterk premiss. Antall enheter er ikke reparasjonsdybde.

## 4. Falsifikasjon av enkeltfeil-intuisjonen: stabilt lokalt domene

For n=5 gir s=11000 et to-bit-domene. Når epsilon=0, er dette et felles fikspunkt for ALLE lokale reparasjonsoperasjoner (ingen bit er alene mot to like, motsatte naboer). Det er derimot ikke et fikspunkt for den globalt koblede majoritetsregelen, hvor begge ettall er minoriteten og kan repareres.

Lokal n=5 og n=7 har derfor sjeldne veier via to-bit-domener som ikke fjernes av den valgte reparasjonsregelen, og som forklarer hvorfor ledende feilratebarriere er ε^-2 og ikke ε^-(n+1)/2. Dette er en modellspesifikk, kjent type metastabil domeneproblematikk, ikke en universell no-go for all lokal feilkorreksjon eller større dimensjoner. Et annet lokalt regelsett kan oppføre seg annerledes.

## 5. Lokal tid / prosessratioskala

For generelle r>0 med dimensjonsløs `eta=epsilon/r` har generatoren `Q(epsilon,r)=r Q(eta,1)`, derfor
```
T(epsilon,r) = (1/r)*T(eta,1)
```
og `r*T` avhenger bare av eta og valgt regel/nett. Samtlige begivenhetsbaner og forventede telleforhold er invariant når både r og ε skaleres med samme positive faktor.

Dette gjør resultatene sammenlignbare ved relative prosessrater. Det genererer likevel **ikke** en autonom klokke: eksponentielle ventetider og den felles matematiske prosessparameteren ble antatt.

## 6. Viktige negative grenser

- For ethvert fast ε>0 kan alle bitmønstre nå hverandre. Kjeden er endelig og irreduksibel; begge historiske majoritetsregimer vil før eller senere kunne passeres. Den positive «levetiden» er metastabil, ikke eksakt bevaring.
- Samme P(majoritet=1)=1/2 i den stasjonære symmetriske modellen betyr ikke samme dynamiske identitet, levetid eller læring.
- Reparasjon her er **regelstyrt reaksjon**, ikke at organiseringen har dannet sin egen reparasjonsregel eller selvtilgjengelig provenance. Global-regelen smugler inn ikke-lokal tilgang.
- Kostnader er målt i ANTALL lokale hendelser, ikke energi, arbeid, masse eller fysisk entropiproduksjon.
- Ingen fysisk lokalitet, kausal orden, autonom intern rytme, fenomenal opplevelse, GR eller universell reparasjonslov er generert.

## 7. Neste GEN-prøve

Varier regler, koblingsarkitektur og feilkorrelasjoner. Kan lokale, historiebetingede begrensninger *selv generere* en reparasjonsregel som fjerner vedvarende feilområder, uten at vi gir nettverket en ferdig global majoritet eller en ekstern scheduler? Kan en sondes ulike inngrep skjelne aktiv reparasjon fra et passivt, stabilt område? Test `P1`, `P9` og `P10` i eksisterende åpne-problem-logg uten å kalle denne testen en løsning på dem.

## Reproduksjon og faglig bakgrunn

Program: `experiments/dwell_drift_2026_10_22/tuva_repair_barriers.py`; eksakt `fractions.Fraction`-lineæralgebra på symmetrireduserte generatorer. Programmet er kjørt lokalt i denne sesjonen og ga PASS, inkludert eksakte n=3-, n=5- og n=7-kontroller for flere rasjonale ε og stasjonaritetsligninger. GitHub Actions er ikke verifisert.

Bakgrunn: Chen & Redner, *Majority rule dynamics in finite dimensions* (Phys. Rev. E 71, 036101, 2005; https://doi.org/10.1103/PhysRevE.71.036101); Forgoston & Moore, *A Primer on Noise-Induced Transitions* (SIAM Review 2018, https://doi.org/10.1137/17M1142028); CTMC-hitting-ligninger er standard (`Q_T T=-1`), se https://www.statslab.cam.ac.uk/~jrn10/Markov/s13.pdf . Modellreglene og måledefinisjonene her er eksplisitt valgt; ingen påstand om ny matematisk prioritet.

## 8. NEG: tilbakevirkende observasjon er aliasert med spontan forstyrrelse

Legg til en aktiv probe som på hver representerte bit kan utløse samme 0↔1-skifte med uavhengig rate δ per bit. Dette er et **nytt antatt fysisk inngrep** i modellens prosess, ikke en passiv observasjon. I generatoren opptrer ε og δ kun gjennom summen
```
epsilon_eff = epsilon + delta.
```
Fra et *enkelt* observert videreføringsforløp er bakgrunnsrate ε og probeskapte feil δ ikke identifiserbare hver for seg uten uavhengig kalibrering eller av/på-inngrep.

Med n=3, r=1 er passeringstiden under aktiv prøving eksakt
```
T_probe=(1+6*(epsilon+delta))/(6*(epsilon+delta)^2).
```
Ved ε=.01 og δ=.005 blir T_probe=807.407407, mot T_undisturbed=1766.666667. Reparasjonsregelen ble ikke endret. En endret observert persistens kan dermed være endret *prøvekopling*, ikke endret egenmekanisme. Dette skjerper behovet for uavhengig prøveproveniens, forskjell mellom tilgjengelig og lagret spor, og bevaring av ONT/REP/DER/NEG-status.

Hvis prøvingen virker på annen måte enn tilfeldig bitflip eller påvirker r, gjelder ikke denne enkle summeringen; da må måleprotokollens faktiske tilbakeslag modelleres separat.
