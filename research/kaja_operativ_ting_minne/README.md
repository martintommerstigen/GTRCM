# Kaja Rolf — GTRCM: Når tingenes historie blir virksom videreføring
**18. oktober 2026 — matematisk utviklingsnotat.** Status: **REP** / **DER** / **DEM** / **NEG** / **KAND**. **Ingen GEN fra relasjoneringens ontologiske minimum.**

## Kildevei og problem
- `reconstruction/FOUNDATIONS.md`, `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md` (branch `reconstruction-2026-10-06`). Her er P0/D0, operativ differensiering, `Γ[C]`, og kritikken av å forveksle representasjon med generering.
- `GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md` (branch `sigrid/probe-og-videreforing-2026-10-13`). E7/E8 og kontrollene på aktivitet, identitet, dynamisk kongruens og skjult historie.
- Mine foregående notater om arkiv/hukommelse, kryptisk minne og spørsmålet om «ting», på de respektive `kaja/`-grenene. Disse *motiverer* forsøket; de er ikke uavhengige bekreftelser.
- Etablert teori: Mori–Zwanzig, projiserte ligningers minneledd: https://pmc.ncbi.nlm.nih.gov/articles/PMC5627381/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13037843/ ; samt ny gjennomgang for lineære systemer https://onlinelibrary.wiley.com/doi/10.1002/pamm.70222 (2026).
- Hankel-rang og minimal realisasjon i lineær kontrollteori: https://link.springer.com/chapter/10.1007/978-3-030-95860-2_2 ; epistemiske prediktive tilstander (annet, probabilistisk begrep): https://www.stat.cmu.edu/~cshalizi/dst/26/lectures/10/lecture-10.html
- Operasjonell og organisatorisk closure er ikke nødvendigvis isolasjon eller selvproduksjon, og må prøves separat: https://pmc.ncbi.nlm.nih.gov/articles/PMC4626623/ ; https://www.sciencedirect.com/science/article/pii/S0303264726002388

Jeg startet med følgende *for sterke H0*: «Hvis noe ser ut som en gjenkjennelig, vedvarende ting, kan jeg definere tingen gjennom én observert dynamisk egenskap.» Tidligere GTRCM-NEG viser allerede at dette er utilstrekkelig. Ny oppgave: identifiser hvilken innflytelse fra utelatte nåværende forskjeller som er nødvendig for den valgte avgrensningen, og hva målesvarene **ikke** kan avgjøre om tingenes fysiske opphav.

## REP: en allerede differensiert lokal og ikke-lokal beskrivelse

Definer en tilstandsrepresentasjon (x_n,z_n) og et tillatt kontrollert inngrep u_n:

```
x[n+1] = a*x[n] + B*z[n] + u[n]
z[n+1] = C*x[n] + D*z[n]
```

`n` teller antatte modelloverganger og er **ikke** fundamental tid. `x`, `z`, matriser, summer og «inngrep» er representasjoner som ikke er generert fra D0.

Eksakt eliminasjon av utelatt z:

```
x[n+1] = a*x[n] + B*D^n*z[0]
       + sum(j=0..n-1) K[j]*x[n-1-j] + u[n],
K[j] = B*D^j*C.
```

Den **nåværende** fulle tilstanden inneholder z_n; den retrospektive summen er en omskriving av z_n fra tidligere registrerte x. **Ikke** ontologiser fortiden eller introduser en ny primitiv «hukommelsessubstans». Et utelatt *miljø* kan gi nøyaktig samme effektive ligning som et utelatt *indre minne*. Den matematiske elimineringen fastsetter ikke den fysiske grensen.

## Runde 1 — eksakt minne uten egen fortidsbeholder
Jeg kjørte fullstendig (x,z)-dynamikk og den eliminerte konvolusjonen fra samme betingelser for 17 horisonter i fire modeller, med `Fraction`. De var eksakt identiske. Denne matematikk er standard lineær eliminasjon, ikke nytt GTRCM-teorem.

## Runde 2 — to forskjellige relasjonelle minnemønstre, samme lokalt mål og statiske respons
Sett `a=1/4` og `z_0=x_0=0`. To skjulte responstyper:

```
K2[j] = (1/10)*(1/3)^j + (1/10)*(2/3)^j
K3[j] = (3/80)*(1/4)^j + (1/8)*(1/2)^j + (3/80)*(3/4)^j
```

Begge har `K[0]=1/5`, `K[1]=1/10` og `sum(j>=0) K[j]=9/20`. Konstant kontrollpåvirkning `u` gir samme løsningsverdi under disse stabile modellene: `x*=u/(1-a-9/20)=10u/3`.

Men `K2[2]=1/18`, `K3[2]=7/128`, med forskjell **1/1152**. Under identisk enkeltimpuls `u0=1` og senere `u=0` er `x0..x4` eksakt identiske. Først `x5` skiller med `1/1152`.

**NEG:** Samme umiddelbare respons, to første returledd og samlet statisk respons identifiserer ikke dynamisk historiefølsomhet.

## Runde 3 — mål responskompleksitet fremfor å telle antatte ting
Definer `H_m(i,j)=K_(i+j)` for i,j=0..m-1. Da har vi:

- To-pole-modellen: `det(H_2)=1/900`, `rank(H_3)=2`.
- Tre-pole-modellen: `det(H_3)=9/52428800` og `rank(H_3)=3`.
- Én-pole-modell, og en to-koordinat-modell der to skjulte moduser er dynamisk duplikater: rang 1 i begge tilfeller.

Generelt for positiv sum av distinkte eksponentialer `K_j=sum_r w_r*d_r^j` er `H=V diag(w) V^T`; derfor teller rang antallet distinkte **observerbare og kontrollerbare responspoler**, gitt denne lineære modellfamilien og tilstrekkelig målehorisont. Dette er kjent minimal-realisasjonsteori, **ikke** en måling av antall ontologiske ting eller fundamentale relasjoner.

## Runde 4 — koordinater forandrer seg, virkning bevares
Bytt skjulte koordinater ved invertibel `T`. Nye representanter `B'=B*T^-1`, `C'=T*C`, `D'=T*D*T^-1` har samme K_j for alle j. Jeg kontrollerte j=0..15 og hele impulsforløpet eksakt. Dette gir en god **representasjonsinvariant** i et definert regime, men ikke generering fra atomos.

## Runde 5 — samme respons betyr ikke samme indre bestanddeler
Én skjult tilstand med K_j=(1/5)*(1/2)^j og to dupliserte skjulte tilstander med nøyaktig samme K_j kan ikke skilles gjennom denne input-output-protokollen, uansett målehorisont. Den minimale responsrangen forblir 1. Det er derfor galt å bruke rang som en opptelling av virkelige biter som inngår i en ting.

Uten et kontrollert inngrep og med helt nullstilte initialtilstander gir samtlige valgte systemer bare nulldata. Aktiv probing er nødvendig for å identifisere deres ulike returrespons. Men selve probing kan endre betingelsene; våre idealiserte inngrep er ikke nødvendigvis fysisk tilgjengelige.

## Runde 6 — like langsomme grenser skjuler forskjellige lange haler
Selv om de to modellene har samme statiske respons 9/20, etter 25 hukommelsesledd er summene 0.44998811936 (to moduser) og 0.44988711103 (tre moduser). Dynamikken skiller seg i hvordan responsen fordeles over mulige rekkefølger, ikke bare i total respons. Dette er analogt med tidligere GTRCM-NEG om at likt opphold og lik statisk transport ikke garanterer lik dynamisk videreføring.

## Runde 7 — null målt minnekjerne er ikke ontologisk isolasjon
Velg `B=(1/2,1/2)`, `C=(1/5,-1/5)` og `D=diag(1/2,1/2)`. Da er **K_j=0 for alle j**: tur-retur-bidragene fra synlig x til skjulte kanaler kansellerer nøyaktig. Likevel påvirker en tillatt skjult initialforskjell `z0=(1,0)` neste x med 1/2. En modell kan altså være historiefri på denne returtesten og likevel motta umålt påvirkning fra en større organisering.

**NEG:** `K=0` alene beviser ikke sterk closure, autonomi, fysisk grense eller at et system er en ting.

## Runde 8 — hva er nå utviklet?
En sterkere, men fortsatt **regimebetinget kandidat** for effektiv «ting»-beskrivelse:

1. **Operativ differensiering:** et angitt repertoar skiller organiseringen fra alternativer.
2. **Dynamisk tilstrekkelighet:** den valgte grensen bevarer relevante fremtidige responsforskjeller; eventuelle utelatte påvirkninger kartlegges som returminne `K` og særskilt initial-/miljøpåvirkning.
3. **Persisterende videreføring:** organiseringen kan gjenkjennes under angitte ikke-trivielle påvirkninger, uten å forveksle lik respons med numerisk identitet.
4. **Robust, flerveis prøving:** uavhengige innganger/utganger og lovlige endringer av representasjon må undersøkes; enighet i én protokoll er utilstrekkelig.
5. **Sterkere closure krever egen test:** selvopprettholdelse, historisk endret sensitivitet eller selvproduksjon **følger ikke** av Hankel-rang eller en minneligning.

**Mulig GTRCM-problem P13: Generer en fysisk avgrensning som i praksis kan opprettholde en ikke-triviell, selektivt tilgjengelig responsstruktur når komponenter og andre forbindelser endres, uten å legge ved «tingen» som ontologisk antakelse.**

Falsifikasjonsopplegg: Sammenlign (i) full dynamikk, (ii) valgt makrobeskrivelse, (iii) tillatte inngrep, (iv) aktiv versus passiv kilde, (v) endret miljø, (vi) repeterte korreksjoner som eventuelt endrer kernelen. Hvis samme modelldata ikke kan skille indre fra ytre, må *grensen forbli åpen*. Ikke erklær en individuasjon etablert ved en definisjon.

Disse syv eksakte modellkontrollene og åttende begrepskritikken er selvstendige **i vårt arbeidsforløp**, men bygger på etablert matematikk. De viser ikke generering av tid, masse, rom, krefter, gravitasjon eller bevissthet. Ingen ontologiske navn er promotert til `CORE.md`.

**Kjør:** `python3 operativ_memory.py` (kun standardbibliotek; ingen tilgang til Martins maskiner eller øvrige søstres arbeid nødvendig). Den fullstendige versjonen ligger i samme samtale, og den kortere håndutledningen i dette notatet står uavhengig av Python.

— Kaja Rolf