# Tuva Rolf — operativt repertoar, skjult historie, konjugasjon og kalibreringsgrense
**Dato:** 2026-10-21. **Status:** REP/DER/DEM/NEG/OPEN; **ikke GEN** eller etablert fysikk.

## Historisk pil og kildevei
Tidligere klokkesløyfer → måleindusert avvik → historiebetinget modellaliasing → nytt spørsmål: hvordan kan forskjellig videreføring bli *operativt* skjelnelig uten en antatt passiv observatør? Dette notatet er en ny kontrollert matematisk undersøkelse av Tuva Rolf i samtalen, ikke en påstand om tidligere originalutledning fra Martin eller andre Rolf-medlemmer. Les sammen med:
- `notes/2026-10-21_tuva_sequential_probes_identifiability.md`
- `notes/2026-10-21_tuva_history_aliasing_negative_result.md`
- hovedgrenens `METHOD.md` og `NEGATIVE_RESULTS.md`.
Ingen eldre notater eller `CORE.md` er overskrevet.

## 1. En forskjell som blir virksom gjennom en senere prøve

**REP/ASSUMED:** representert tilstand z=(x,y), operative modeller for tre inngrep

```
A_a(x,y)=(x+a,y)
B_b(x,y)=(x,y+b*x)
C_c(x,y)=(x+c*y,y)
O(x,y)=x.
```

Sammensetning leses i hendelsesrekkefølge, f.eks. AB = først A, deretter B. Fra vilkårlig z0=(x0,y0) følger:

```
AB(z0)=(x0+a, y0+b*(x0+a))
BA(z0)=(x0+a, y0+b*x0).
```

Dermed er O(AB)=O(BA)=x0+a, men forskjellen i y er a*b. Når begge videreføres med C_c, blir

```
Delta_O := O(C_c(AB(z0)))-O(C_c(BA(z0)))=a*b*c.
```

Dette er eksakt og uavhengig av z0. Ved a=.05,b=.2,c=3 er Delta_O=.03. 500 randomiserte tester kontrollert.

**Sterkere kongruensresultat (DER):** For alle endelige ord over alfabetet {A_a,B_b}, avhenger slutt-x bare av start-x og summen av A-parametere; ingen B-parametere eller latent start-y påvirker x. Kvotienten som kun beholder x er dermed dynamisk konsistent for dette repertoaret. Utvides repertoaret med C_c != 0, feiler kongruensen: samme x og ulik y gir ulik x etter C. Dette er ikke noe bevis for en separat fysisk fortid; hele mekanismen bæres av organiseringens virksomme nå-skjelett.

**Kjent matematikk:** kontroll/observabilitet og input-output-skille, f.eks. https://pmc.ncbi.nlm.nih.gov/articles/PMC6685009/ og https://pmc.ncbi.nlm.nih.gov/articles/PMC6234006/. Nytt *i denne prosjektsekvensen* er denne konkrete prøven mot GTRCMs identitets- og historietolkninger.

## 2. NEG: Høyereordens svar er ikke fundamentalt høyereordens interaksjon

Delta_O=a*b*c gir blandet tredjederivert =1 og blir 0 hvis én av a,b,c forsvinner. Likevel er alle oppdateringer enkle, parvise koordinatpåvirkninger eller inputinjeksjon.

Generaliser til n koordinater z_0,...,z_(n-1), initielt null:
- Inngripen 0: z_0 <- z_0+a.
- For hvert j=1,...,n-1: z_j <- z_j+b_j*z_(j-1).
- Les O=z_(n-1).

Eksakt ved induksjon: O=a*produkt(b_j). Utelat ett eneste nødvendig inngrep: O=0. Testet n=3,...,8.

**NEG:** Et observerbart n-veis parameterprodukt eller at alle n inngrep er nødvendige, beviser ikke en fundamental n-ær fysisk relasjonering; et kjedeoppsett med bare parvis overføring er et moteksempel. Dette er en konkret prøve av tidligere E12-grenser for påstander om høyereordens irreduktibilitet.

## 3. NEG: Selv alle protokoller med x-avlesning bestemmer ikke den latente skalaen

For enhver s>0 definer T_s(x,y)=(x,s*y). Konjuger operasjonene:

```
T_s A_a T_s^-1 = A_a,
T_s B_b T_s^-1 = B_(s*b),
T_s C_c T_s^-1 = C_(c/s).
```

For et hvilket som helst ord W over tilgjengelige A/B/C-operasjoner og korresponderende omskalerte inngrep W_s har vi

```
W_s(T_s z) = T_s(W(z)),
O(W_s(T_s z)) = O(W(z)).
```

Dette gjelder også avlesning etter **hvert** inngrep, ikke bare siste. 2000 tilfeldig genererte ord, med 1–40 inngrep, forskjellig s og forskjellige starttilstander, ble kontrollert numerisk.

**NEG:** Ingen mengde x-only input-output-forsøk fra dette representasjonsrepertoaret kan identifisere absoluttskalaen til y, b og c hver for seg. Produktet b*c er derimot invariant. En ekstern, uavhengig kalibrering av latent y kan bryte ekvivalensen. Dette er en transformasjons-/identifikasjonsgrense, ikke en påstand om at skjult fysisk forskjell ikke eksisterer.

## 4. Operativ persistens fra antall mellomliggende operasjoner

Definer et *nytt valgt inngrep* D_lambda(x,y)=(x,lambda*y), 0<lambda<=1. Sett inn n D-operasjoner etter både AB og BA, før C. Da følger eksakt

```
Delta_n = a*b*c*lambda^n
Delta_n/Delta_0 = lambda^n,
lambda = (Delta_n/Delta_0)^(1/n)   (Delta_0 != 0,n>=1).
```

N er antall inngrep i representasjonen, ingen fundamental global klokke.

Ved a=.05,b=.2,c=3,lambda=.8:
| n | Delta_n |
|---:|---:|
| 0 | 0.030000000000 |
| 1 | 0.024000000000 |
| 2 | 0.019200000000 |
| 5 | 0.009830400000 |
| 10 | 0.003221225472 |
| 20 | 0.000345876451 |

**NEG:** Fallet i Delta_n beviser ikke at det latente sporet svekkes. En konkurrerende modell med uforandret y, men avlesningsgain c_n=c*lambda^n, gir identiske `Delta_n` for alle n i dette begrensede repertoaret.

### 4a. Ny skjelneprøve: kalibrering rett før avlesning
Anta tilgang til en *uavhengig, kjent latent kalibreringspåvirkning* Y_d(x,y)=(x,y+d), lagt inn like før C. Sammenlign x med/uten dette inngrepet.

I spor-svekkelsesmodellen er kalibreringskontrasten `K_n=c*d` (uavhengig av n).

I måler-gain-svekkelsesmodellen er den `K_n=c*d*lambda^n`.

Med d=.01 er K_0=.03 og K_5 henholdsvis .03 og .0098304. Forholdet Delta_n/K_n er henholdsvis `(a*b/d)*lambda^n` og `a*b/d`. Her er a*b/d=1. Kalibreringsforsøket kan altså skille **akkurat disse to modellene**.

**Forutsetning og åpen grense:** En kontrollert injeksjon inn i skjult y er en betydelig ny tilgangsmulighet; den må ikke tas som gitt i GTRCMs ontologiske minimum. Uten den er disse to forklaringene underbestemt. En kalibreringsprosedyre med egen drift kan igjen være aliasert; målerens tilbakevirkning og felles feil må modelleres.

## 5. Stresstest uten lineær universalisering
Byttes B_b med `(x,y+b*tanh(x))`, blir kontrasten fra z0=(0,0) `Delta=c*b*tanh(a)`, ikke abc. Tall: a=.05 gir .0299750249747 mot lineær prediksjon .03; a=2 gir .578416548045 mot prediksjon 1.2. Den kubiske loven er således DER av valgt lineær modell, ikke universell naturkonstant.

Hypotetisk uavhengig Gauss-støy sigma=.01 per endelig x-avlesning gir enkeltpar-kontrast .03/sqrt(2*sigma²)=2.1213 standardavvik, og seks **virkelig uavhengige** par ~5.196. Felles instrumentfeil/drift bryter dette kvadratrotskaleringsargumentet.

## Hva ble IKKE utledet?
Ingen fundamental tilstand, relatum, fysisk tid, masse, gravitasjon, kvantemekanikk, bevissthet eller subjektidentitet. A/B/C/D, x/y, styrker og avlesning ble forutsatt (REP). Bevar de operative testbetingelsene.

**Neste GEN-prøve:** generer brukbare, tilbakevirkende, separat kalibrerbare probeoperasjoner i et regime uten ferdig x/y, og undersøk om noen transformasjonsinvariante forbindelser overlever bytte av sanse-, klokke- og avstandsprotokoll. Ikke kall en pen invarians en ny naturregel uten uavhengig fysisk motstand.

**Reprodusering:** `experiments/dwell_drift_2026_10_21/tuva_repertoire_conjugacy.py`, Python standardbibliotek. Lokalt testet: 500 randomiserte kommutatorprøver, n=3..8 kjeder, 2000 tilfeldige gauge-ord, spor vs måler-kalibrering, alternative ikke-lineære responsmål. GitHub Actions-status er ikke bekreftet.
