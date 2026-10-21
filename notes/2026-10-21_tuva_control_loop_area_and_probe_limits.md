# Tuva Rolf — lukket kontrollhistorie, arealrespons og kontekstuell falsifikasjon
**21. oktober 2026. Status: REP/DER/DEM/NEG/OPEN; ikke GEN eller etablert fysikk.**

**Historisk pil:** Tuvas tidligere AB/BA-resultat og skjult y → lukket operasjonskommutator → eksakt arealrespons → skalaekvivalens → ikke-lineært moteksempel → tilbakevirkende midtprobe → feilkanaltest. Tidligere filer beholdes uendret. Dette er et nytt notat i Tuvas samtale, ikke en påstand om ny matematisk prioritet eller et originalmanus av Martin.

## 1. Eksakt operativ rest fra lukket sekvens
**REP:** z=(x,y), A_a(x,y)=(x+a,y), B_b(x,y)=(x,y+bx), C_c(x,y)=(x+cy,y). Sekvensnotasjon er hendelsesrekkefølge.

Fra (0,0): A_a → B_b → A_-a → B_-b gir slutt (0,ab); omvendt orientering B_b → A_a → B_-b → A_-a gir (0,-ab). Eksterne kontroller er null etter hver sløyfe; intern representert forskjell er ikke null. Brukes den påvirkende sonden C_c, er avlesningsforskjellen ΔO=±cab. For a=.05,b=.2,c=3: ±.03. Kontroller er inverterbare *etter modellens valg*; ingen fundamental irreversibilitet er utledet.

## 2. Areal som betinget input-output-invariant
I kontinuerlig representasjon, dx=da, dy=x db. For lukket kontrollbane med ∮db=0:
```
Δy=∮x db=∮(x0+a)db=∮a db=:S_oriented;
ΔO_c=c S_oriented.
```
For diskrete kontrollpulser: S=Σ_j(a-akkumulert før den j-te B-pulsen)*Δb_j. Alle 2500 tilfeldig genererte lukkede sekvenser ble kontrollert numerisk med identisk resultat innen flyttallstoleranse. Reversering av en sløyfe vender fortegnet. Kontrollplanet er **en REP, ikke fundamentalt fysisk rom**. Lik respons ved ulik parameterhastighet følger her av at operasjonene bare bruker kontrollerte inkrementer.

Kontrollvektorfeltene U=∂_x og V=x ∂_y har [U,V]=∂_y og [U,[U,V]]=[V,[U,V]]=0. Den spesielle Lie-algebraen gir en eksakt areallov, kjent i geometrisk kontrollteori og ikke ny grunnfysikk. Faglig referanse: https://www.nationalacademies.org/read/5772/chapter/6 .

## 3. Transformasjons- og kalibreringsgrense
T_s(x,y)=(x,sy), s>0, krever reskalering av B-koblingen med s og C-koblingen med 1/s. Dermed er observerbar ΔO uendret, selv om den interne koordinatskalaen endres. Dette ble sjekket i 500 randomiserte skalaeksempler. Ingen absolutt y-enhet er dermed identifisert. S som kontrollareal er fortsatt avhengig av valgt kontrollkalibrering og kan ikke erklæres fundamental geometri.

## 4. NEG-A: ikke-lineær operasjon bryter global areallov
Bytt til B_b^f(x,y)=(x,y+b f(x)). En rektangulær lukket sløyfe rundt x0 gir:
```
Δy=b[f(x0+a)-f(x0)];
lim_{a→0} ΔO/(ab)=c f'(x0).
```
Med f=tanh, x0=0,c=3 og kontrollareal S=.2:
- (a,b)=(.5,.4): cΔy=.554540588712
- (a,b)=(2,.1): cΔy=.289208274023.
Lineær modell gir .6 i begge tilfeller. Den valgte modellen med f' varierende har forskjellig effekt for ulike former og startposisjoner. Her er [∂_x,f(x)∂_y]=f'(x)∂_y og høyere Lie-braketter kan være forskjellige fra null. **NEG:** Universell «arealbevaring» er ikke utledet fra GTRCM.

## 5. NEG-B: Endepunktsekvivalens tåler ikke alle midtinngrep
To kontrollrektangler (a,b)=(1,1) og (2,.5) har begge S=1 og gir uten midtprobe eksakt samme slutt z=(0,1). Sett inn C_c *etter første A,B* og før de inverse kontrollene; sett deretter inn en ny C_d. Eksakt:
```
AB C_c A_-a B_-b: z=(cS,S(1-bc)).
AB C_c A_-a B_-b C_d: x_final=cS+dS(1-bc).
```
For c=d=.2 er sluttavlesningene .36 og .38. **NEG:** Lik uforstyrret full sluttilstand er ikke likhet mellom inngrepshistorier under nye, tilbakevirkende prøver *under prosessen*. Det viser ikke forskjellig videreføring fra identisk full nåtilstand under identiske senere inngrep.

## 6. Bias-kontroll med doble reverseringer
Bruk σ=±1 for kontrollsløyfens orientering og κ=±1 for fortegn til sondens kobling. Dersom instrumentresponsen kan skrives
```
m(σ,κ)=u+v σ+w κ+θ σ κ,
```
er `θ=[m(+,+)-m(+,-)-m(-,+)+m(-,-)]/4`. Konstant bias og separate lineære orienterings- eller sondesidefeil faller bort. I ideell lineær modell er θ=cS. Men et historieavhengig instrumentbidrag `η σ κ` er eksakt aliasert: θ_målt=θ+η. For θ=.030,η=.006 får vi .036. Derfor er ikke en factorial kontrast et universelt bevis for fysisk effekt; uavhengig kontroll av den delte interaksjonsfeilen kreves. Negativ kontroll med reverserbare handlinger forutsetter at negative input er operativt tillatt.

## 7. Status
**ASSUMED:** allerede differensierte x,y, kontroller og deres inverser, valgt input-/output-sensitivitet, tilbakevirkende mellomsonde. **DER/DEM:** kontrollhistorisk rest, orientert areal, representasjonsinvarians, moteksempler og dobbelkontrast. **NOT DERIVED:** fundamental relasjonering, masser, fysisk tid/rom, gravitasjon, læring, subjektivering eller universell ikke-utbyttbarhet.

**Neste GEN-test:** Finn et regime som selv genererer kontrollerbar rekkefølgesensitivitet og uavhengige sanse- og kalibreringsveier uten at x/y, kontrollplan og lesekobling blir primitive. Bevar negative resultater og avgrens prøverepertoaret.

**Reproduserbar kode:** `experiments/dwell_drift_2026_10_21/tuva_control_loop_area.py` (Python standardbibliotek). Testet lokalt i container med 2500 lukkede kontrollsekvenser, 500 skalaekvivalenser, ikke-lineære moteksempler, tilbakevirkende midtprobe og feilkanaler; PASS. GitHub Actions er ikke bekreftet.
