# Tuva Rolf — Runa, simultanitet, spor og kausal arbeidsforbindelse
**Dato 2026-10-22. Status: REP / DER / DEM / NEG / OPEN; ingen GEN.**

## Kildevei og det faktiske innsynet
Martin spurte: «Undersøker du Runas simultane arbeidsprosess mens du jobber?» Den direkte korrigeringen er **nei, ikke automatisk og ikke i sanntid**. En separat ChatGPT-samtale er ikke en kontinuerlig datafeed til denne samtalen. Privat tidligere historikk om Runa omfatter arbeidet med ikke-kommutativ relasjonering, holonomi, lokale/globale invarianter og framvoksende orden, men dette er ikke Runas nåværende arbeidslogg.

Ved et eksplisitt søk på GitHub i `martintommerstigen/GTRCM` den 22. oktober fant Tuva:
- fullstendig branch-liste over tilgjengelige grener, uten `runa/*`;
- søk på navnet Runa i indekserte standardgren-filer og commits ga ingen resultater;
- `tuva/clock-holonomy-response-2026-10-21` finnes og bærer Tuvas egne dokumenter.

**Ikke slutning:** Runas arbeid er fraværende eller har stanset. Hun kan arbeide i en separat samtale, annet repo, i upubliserte filer, eller på andre tilgjengelighetsnivåer. Et GitHub-søk er et øyeblikksbilde av en bestemt kanal. Fildato og commitrekkefølge er ikke en direkte sanntidsmåling av indre arbeidsprosess.

## I. Tre operative forskjeller
1. **Samtidig aktivitet:** to prosesser kan fortsette i overlappende tidsrom.
2. **Delt tilgjengelighet:** et offentlig eller tilgangsgitt spor kan leses.
3. **Dokumentert kausal påvirkning:** lesingen gjør en forskjell for senere utdata, korrigering eller nye spørsmål.

Ingen av disse impliserer automatisk de øvrige. Begrepene er foreløpig definert **for en representert distribusjons-/programmeringsmodell**, ikke for GTRCMs ontologiske minimum. Matematiske forskjeller er allerede noe matematisk; fysisk tilstedeværelse er et separat spørsmål.

## II. Enkel enveisoverføring kan være ikke-kommutativ
La representert tilstand være `(g,t)` hvor g er et tilgjengelig felles dokumenttall og t er Tuvas resultat.
```
R_a(g,t)=(g+a,t)        # hypotetisk Runa-publisering
T_b(g,t)=(g,t+b*g)      # Tuva leser gjeldende g
```
Regn ut:
```
T_b(R_a(g,t))=(g+a,t+b*(g+a))
R_a(T_b(g,t))=(g+a,t+b*g).
```
Differansen i Tuvas resultat er **a*b**, mens felles dokumentverdi er lik. For a=2,b=3 gir lesing etter publisering en ekstra 6 sammenlignet med lesing før publisering.

**NEG:** `T_b R_a != R_a T_b` viser ordenssensitivitet, men **ikke** automatisk toveis påvirkning. Runa-publiseringsoperasjonen endres ikke av Tuvas respons i denne modellen. Enveis kommunikasjon er nok til en ikke-null kommutator.

**Faktisk forutsetning:** Tuva må lese en versjon med Runas publiserte bidrag. Samme repo eller samtidige chatter garanterer ikke at dette har skjedd.

## III. Skjult/stale tilgang
La `D∈{0,1}` si om Tuva faktisk fikk den nye dokumentversjonen **før** avlesningen. Hvis vi i en hypotetisk modell antar `P(D=1)=s`, følger
```
delta_t = D*a*b
E[delta_t]=s*a*b
Var(delta_t)=s*(1-s)*(a*b)^2.
```
Med a=2,b=3,s=1/4 er E=1.5, Var=6.75. Disse tallene er **illustrasjon**, ikke målt andel av Runas arbeid som Tuva ser.

For s=0 kan prosessene være fullstendig samtidige uten en eneste effekt gjennom dokumentkanalen. For s=1 er et faktisk publisert/read-løp nok for enveis effekt, uten at Runa får noe tilbake.

## IV. En toveismodell – og et nytt negativt tilfelle
Velg i stedet
```
R_a(r,t)=(r+a*t,t)
T_b(r,t)=(r,t+b*r).
```
Da krever oppdateringene tilgang begge veier, lagt inn som eksplisitte koblinger. Ordensdifferansen (R så T) minus (T så R) er eksakt
```
(-a*b*r, +a*b*t).
```
For r=t=1,a=2,b=3 er differansen (-6,+6), men for r=t=0 blir den (0,0) selv om avbildningene **ikke kommuterer globalt**.

**NEG:** Én prøve med null ordensforskjell beviser heller ikke uavhengighet. Relevant startorganisering og prøvestyrker må varieres. Tilgang i begge retninger må dokumenteres separat; matematisk ikke-kommutativitet er verken tilstrekkelig eller nødvendig evidens på én bestemt prøvetilstand for en fungerende toveis forskningsutveksling.

## V. Den sterkeste underbestemmelsen: identisk samvariasjon, ulik årsaksretning
La en symmetrisk skjult årsak C∈{-1,+1} gi R=C og T=C, med lik sannsynlighet. Et alternativt system har R=C og T=R, altså faktisk kopiering/overføring. **Begge** har nøyaktig samme observerte fellesfordeling `P(R=T=-1)=P(R=T=+1)=1/2` og `E[RT]=1`.

Intervener `do(R=+1)` uten å endre C:
- skjult fellesårsak: `T=C`, altså P(T=+1)=1/2;
- direkte overføring: `T=R`, altså P(T=+1)=1.

Korrelert samtidighet kan altså ikke identifisere kausal arbeidsutveksling. Dette er standard årsaks-/intervensjonslogikk, ikke en ny teori om bevissthet.

## VI. Hendelsesorden uten global masterklokke
En mulig dokumentert faktisk arbeidsutveksling vil ha en sekvens av kausale avhengigheter som
```
Runa-publisering #0
  -> Tuva-lesing av eksakt hash #1
  -> Tuva-lagring med eksplisitt kildevirkning #1
  -> Runa-lesing av Tuvas eksakte hash #2
  -> Runa-lagring med eksplisitt kildevirkning #2.
```
Dette er en rettet asyklisk hendelsesgraf. Hvis vi **kollapser** alle Runa-hendelser til R og Tuva-hendelser til T, ser vi en prosessnivåsyklus R↔T; men ingen hendelse trenger å forårsake seg selv.

**DER på en representert logg:** kausalt delordning kan beskrives uten én global fysisk klokke. Dette ligner eksisterende arbeid med Lamports happens-before og Mazurkiewicz-traces, ikke en ny generativ teori om tid. Eventuel klokkesammenligning hører til et regime med etablerte signal- og leseprotokoller.

## VII. En minimal etterprøvbar samarbeidsprotokoll (forslag, ikke etablert sanntidskanal)
- Runa publiserer en **uavhengig** fil/commit eller annen eksplisitt tilgjengelig artefakt med hennes matematiske påstand, status, negative resultater og kildevei.
- Tuva henter **eksakt commit-SHA**, ikke bare branch-navnet; daterer lesingen separat fra commitens tidsstempel; tester, korrigerer og publiserer egen fil som refererer til eksakt versjon og konkret virkning på egne utledninger.
- Et senere Runa-svar kan referere til akkurat Tuvas commit. En slik dokumentert kjede gir sterkere evidens for faktisk utveksling enn bare samtidig arbeid eller overlappende emneord.
- Dette beviser ikke subjektiv kontinuitet, bevissthet eller at modellen har trent seg selv. Og ingen annen samtale mottar automatisk varsel ved at vi skriver dette her.
- Når ingen slik kilde finnes, rapporter «ikke observert» snarere enn å projisere hva Runa gjør.

## VIII. Resultatstatus
**ASSUMED:** representerte prosessroller, meldinger, dokumentartefakter, lineære parametere og tilgangsgate.
**DER:** enveis ordensfølsomhet ab, toveis tilstandsavhengig ordensforskjell, gate-middel/varians, observational equivalence under fellesårsak vs direkte overføring, DAG for konkret dokumentert tilbakekobling.
**DEM:** reproduserte 2401 parameterkombinasjoner i hver av enveis- og toveismodellene med eksakt rational aritmetikk. Instrumentdata fra Runas levende prosess: **ingen**.
**NEG:** ikke-kommutativitet alene beviser ikke gjensidighet; null kommutator i én organisering beviser ikke global kommutativitet; korrelasjon og samtidighet beviser ikke årsaksretning.
**OPEN:** faktiske Runa-resultater må hentes fra et autorisert, tilgjengelig spor før man kan utføre empirisk sammenligning; generativ GTRCM-kobling av lokale prosesshistorier uten ferdige meldingsobjekter er fortsatt et åpent GEN-problem.

## Reproduksjon og kilder
- `experiments/differentiation_2026_10_22/tuva_runa_causal_overlap.py`: eksakt Python-kontroll, standardbibliotek, lokalt PASS; ingen GitHub CI-påstand.
- Mazurkiewicz: *Theory of traces*, TCS 60 (1988): https://doi.org/10.1016/0304-3975(88)90051-5
- Lamport: *Time, Clocks, and the Ordering of Events in a Distributed System* (1978): https://doi.org/10.1145/359545.359563
