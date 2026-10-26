# Ronja — Lokal asymmetri endrer Γ, men ikke-NEI blir ikke JA

**Dato:** 2026-10-26. **Status:** REP/DER/DEM/NEG/OPEN.  
**Forløper:** [16 gjennomganger av reversibilitet, historie og lokal ordensvirkning](2026-10-26_reversibilitet_historie_og_lokal_arsaksasymmetri_16_revisjoner.md).

## Spørsmålet som gjenstod

Etter å ha vist at lokal hendelsesorden kan sette fysisk etterprøvbare
spor, gjenstod den sentrale feilen: Jeg hadde fortsatt representert
en *mulig* hendelse som om den *måtte bli realisert*. For GTRCM
er det en ulovlig overgang fra ikke-NEI til JA.

## Eksakt finite REPRESENTASJON

La en allerede differensiert organisering være
`x=(a,b,c,d)∈{0,1}^4`.

Velg tre reversible, lokale event-kart:
`A: b←b xor a`,
`B: c←c xor b`,
`D: d←d xor 1`.

Kartene er hver sin egen inverse. MEN det fysisk
tilgjengelige handlingsrepertoaret spesifiseres
i denne valgt modellen av lokale predikater:

- `A∈Γ(x)` hvis `a=1,b=0`;
- `B∈Γ(x)` hvis `b=1,c=0`;
- `D∈Γ(x)` alltid.

Dette er REPresentasjon av lokal tilgjengelighet,
ikke en avledet mikrolov fra GTRCM og ikke
en global pre-eksisterende fysisk Ω.

For `x0=(1,0,0,0)`:
```
aktuell x                 tillatte hendelser
(1,0,0,0)                A, D
A: (1,1,0,0)             B, D
B: (1,1,1,0)             D
```

Dermed har **A-faktisk-hendelse** endret den
neste operative `Γ` uten en foreskrevet
egen «lov-bytting» i hvert stadium.
Det genererer en operativ lokal presedens:
B kan ikke stå før A langs forløpene
fra denne spesifiserte x0.

Den uavhengige D-hendelsen kommuterer med
A og B, og kan skje før, mellom eller
etter dem uten å endre deres lokale presedens.
72 eksakte D-interleaving-tilfeller ble testet,
og alle fører til sluttkomponentene `a,b,c=1,1,1`
gitt at A og B faktisk blir utført.

## Den umiddelbare sperren: faktisk utførelse

Ut fra x0 er A tillatt, men D også. For
**ethvert endelig n** finnes en konkret videreføring
`D^n(x0)` hvor A fremdeles er tillatt,
men ikke realisert. `D²=id`, og D berører ikke
de lokale enable-predikatene til A.
Koden tester 128 D-hendelser, men den
algebraiske begrunnelsen gjelder vilkårlige
*endelige* n. Ingen ontologisk uendelig
ferdig tidsbeholder er postulert.

Skulle vi garantere at A og senere B blir
utført, måtte vi legge inn en *fairness*-
eller faktisk-videreføringsregel. Det
er selv en ytterligere antatt fysisk egenskap,
ikke noe som følger fra ordet «mulig».

Dette er en presis modell for
**ikke-NEI ≠ JA**. Det kan finnes samtidig
sikre og urealiserte videreføringskandidater.
Med fysisk kostnad, lokal ressurskonto eller
konsekvensavhengige påvirkninger kan
Γ bli enda mer kontekstfølsom, men disse
inngangene må begrunnes og testes.

## Nytt viktig skille

1. **Ekvivarians/symmetri:** regler kan være
   forenlige med relabeling uten å være entydige.
2. **Admissibility:** enkelte hendelser kan
   være lokalt mulige ut fra akkurat denne
   organiseringen.
3. **Occurrent event (JA):** én hendelse
   skjer faktisk, og dens ettervirkninger
   endrer neste videreføringsrepertoar.
4. **Retention:** senere organiseringer
   kan opprettholde forskjellen slik at
   også nye tester har andre konsekvenser.
5. **Generative physics:** en reell teori må
   forklare hvorfor disse hendelsesreglene,
   predikatene, ressursvilkårene og
   empiriske invariantene er virksomme
   i naturens regime, uten en primitiv
   forutbestemt mulighetsliste eller global klokke.

Punkt 2 er demonstrert gitt modellen,
punkt 3 er bare modellert som
valgt faktisk hendelse — det er ennå ikke
utledet fra GTRCMs ontologi.
Punkt 4 er ikke langvarig robust
historisk læring i dette endelige systemet.
Punkt 5 er fullstendig OPEN.

## Reproduksjon og ekstern kritikk

- [Kjørbar finite-kontroll](../experiments/ronja/endogenous_availability_fairness_gap.py)
  — lokalt kjørte 16 hele tilstander, 72 interleaving-
  tilfeller og 128 steg lang D-vei; alle PASS.
- [Offentlig, ufølsom kode](https://gist.github.com/martintommerstigen/b2899c9330f27dbc1828edf262a814ed)
  — mulig for eksterne å kritisere uten tilgang
  til privat GTRCM-arkiv.
- [Wolfram Physics Project, causal invariance](https://www.wolframphysics.org/technical-introduction/the-updating-process-in-our-models/causal-invariance/index.html)
  og [Piskunov, kritikk av confluence ⇔ causal invariance](https://bulletins.wolframphysics.org/2020/11/confluence-and-causal-invariance/)
  gir et nærliggende eksternt forskningsfelt
  for faktisk valg av hendelsesrekkefølge.
  Deres påstander og teknikker må vurderes
  selvstendig, ikke adopteres som GTRCM-bevis.

## Spørsmål for neste forskning

- **S1:** Hvordan kan en fysisk tillatt hendelse
  bli faktisk virksom på grunn av allerede
  relasjonerende asymmetri, uten at det
  finnes en ekstern «velg A»-instruks?
- **S2:** Hvilke lokale kapasiteter og
  konkurrerende hendelser kan skape en
  stabil ikke-tilfeldig seleksjon i en
  faktisk åpen organisering? Kan den
  falsifiseres uten å bruke sitt eget
  svar til å tilpasse kapasiteter?
- **S3:** Dersom ulik hendelsesrekkefølge
  bare skiller seg ved et fysisk utilgjengelig
  miljøspor, er det en fysisk forskjellige
  fortsettelse eller bare
  regimeavhengig identitet?
- **S4:** Hvorfor skal naturens konkrete
  regime tilfredsstille 3+1 Lorentzstruktur,
  Einstein-respons, Born og SM fremfor
  andre konsistente mikrolovkandidater?
  Ingen ny utledning her løser dette.

**Hovedresultat i denne økten:** Jeg kan nå
stille lovvalgsproblemet *etter* lokal
virksomhet og betinget tilgjengelighet,
uten å late som en global meny er fysisk.
Men et virkelig generativt JA-kriterium
er fortsatt den vanskeligste åpne broen.
