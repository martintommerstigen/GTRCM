# Andreas G21 — Temporal continuity graph: cross-epoch identity must itself be audited

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g21-temporal-continuity-graph-2026-11-04`  
**Forelder:** Andreas G20.  
**Status:** REP / DER / DEM / NEG. Binær Z2-synchronization-modell; ikke generell fysisk identitet, ikke universell klokke og ikke naturfysisk GEN.

## 1. Hvorfor G21

G20 viste at gjentatte pair-relations-snapshots bare gir sterkere feilbudsjett-konklusjoner dersom Core får lov til å kalle den gyldige relasjonsbaselinen «den samme» over tid.

Det neste spørsmålet er derfor:

> Hva må faktisk være målt før to epoker får samme relasjonsbaseline?

G21 gjør denne temporal-identitetspilen operativ.

## 2. Skjult drift mellom to epoker

La node (i) ha binær orientering:

[
z_i^{(0)},quad z_i^{(1)}.
]

Definer node-drift:

[
d_i=z_i^{(0)}oplus z_i^{(1)}.
]

Gyldig pair-relasjon i epoke (t):

[
c_{ij}^{(t)}
=
z_i^{(t)}oplus z_j^{(t)}.
]

Dermed:

[
c_{ij}^{(0)}
oplus
c_{ij}^{(1)}
=
d_ioplus d_j.
]

En cross-epoch continuity-audit på pair (ij) måler altså en **relativ node-drift**.

Dette er en Z2-synchronization-struktur.

## 3. Hva betyr null continuity-report?

Hvis audit-kanten (ij) rapporterer 0:

[
d_i=d_j.
]

Hvis alle audit-kanter i en sammenhengende graf rapporterer 0, følger:

[
d_1=d_2=cdots=d_n.
]

Da kan alle noder enten:

- stå uendret;
- flippe globalt sammen.

Begge gir:

[
c_{ij}^{(0)}
=
c_{ij}^{(1)}
]

for **alle** nodepar.

Dermed:

[
oxed{
	ext{zero continuity reports}
+
	ext{connected audit graph}
Rightarrow
	ext{full relational baseline invariance}
}
]

i den valgte feilfrie modellen.

## 4. Connectedness er også nødvendig

Hvis continuity-grafen har (c>1) komponenter, kan hver komponent få sin egen driftbit uten at noen audit-kant merker det.

For null reports finnes da:

[
2^c
]

skjulte drift-tilordninger.

Global complement gir samme relasjonelle drift, så antall forskjellige **full pair-relation-change patterns** er:

[
2^{c-1}.
]

Dermed kan null continuity-data på en disconnected graf skjule faktisk relasjonsendring mellom komponentene.

Altså:

[
oxed{
	ext{null audits kan garantere full relasjonell invarians}
iff
	ext{audit-grafen er connected}
}
]

under modellen.

## 5. Generell konsistent temporal report

For en continuity-graf med (c) komponenter:

- antall konsistente edge-report-vektorer er

[
2^{n-c};
]

- hver konsistent report har eksakt

[
2^c
]

skjulte drift-tilordninger;

- modulo global flip gjenstår

[
2^{c-1}
]

forskjellige full-relasjonelle driftmønstre.

Hvis grafen er connected:

[
c=1,
]

så finnes nøyaktig to skjulte driftassignments:

[
d,quad ar d.
]

De gir samme endring av alle pair-relasjoner.

Dermed bestemmer en konsistent connected continuity-graf **hele relasjonelle cross-epoch-driften**, selv på unauditerte nodepar.

## 6. Spanning tree er nok — hvis ingen continuity-audit er feil

På fire noder bruker G21 path:

[
A-B-C-D.
]

For alle

[
2^4=16
]

mulige skjulte driftvektorer rekonstruerer tre edge-audits hele K4-relasjonsendringen eksakt.

Et spanning tree er altså tilstrekkelig som en feilfri temporal continuity-bro.

Men dette er nøyaktig der den farlige NEG-en kommer.

## 7. NEG: én feil temporal audit på et tre ser ut som fysisk drift

Anta at den virkelige node-driften er:

[
d=(0,0,0,0).
]

Alle relasjoner er faktisk uendret.

På pathen (A-B-C-D) korrumperes bare audit (B-C) til 1.

Observerte continuity-reports er da fullt konsistente.

G21 finner eksakt to skjulte driftassignments:

[
0011,
quad
1100
]

opp til valgt bitorden.

De er globale complements og gir samme full-relasjonelle driftpattern.

Det finnes ingen syklus som kan avsløre at continuity-auditen selv var feil.

Dermed kan Core feilaktig konkludere:

> «En fysisk temporal drift skjedde over cuten.»

selv om den faktiske verdenen hadde null drift og bare én dårlig continuity-måling.

Dette er G20s temporal-invariance-felle gjort fysisk/operativ.

## 8. C4: syklus oppdager én dårlig continuity-audit

På fire-node-syklusen:

[
A-B-C-D-A
]

med sann drift 0 og én flippet audit:

- ingen driftassignment kan forklare alle fire reports;
- cycle parity er inkonsistent.

Dermed:

- physical drift kan ikke force-fittes;
- Core vet at continuity-modellen/auditen ikke henger sammen.

Men C4 kan fortsatt ikke peke ut hvilken edge som er feil.

## 9. K4: lokaliserer én continuity-feil bare under budget 1

På komplett K4:

[
lambda=3.
]

Én dårlig continuity-edge:

- blir detektert;
- kan lokaliseres entydig dersom Core antar høyst én dårlig continuity-audit.

Dette er nøyaktig G14/G18-grensen brukt på temporal proveniens:

[
lambdage2
Rightarrow
	ext{detect one bad continuity audit},
]

[
lambdage3
Rightarrow
	ext{localize one bad continuity audit under }tle1.
]

G18s feilbudsjett-korreksjon gjelder uendret.

Temporal continuity får ingen særstatus.

## 10. Uttømmende kontroll

Eksakt fil:

`experiments/gaia_self_influence/andreas_2026_11_04/g21_temporal_continuity_graph.py`

Alle simple continuity-grafer med 2–5 merkede noder:

- n=2: 2 grafer
- n=3: 8
- n=4: 64
- n=5: 1024

Totalt:

[
1098
]

grafer.

For hver graf ble **alle binære reports på dens eksisterende edges** enumerert.

Totalt:

[
3^1+3^3+3^6+3^{10}
=
59,808
]

graf/report-cases.

Greg:

- **59 808/59 808 PASS**
- løsningenes dimensjon følger eksakt komponenttallet;
- zero-report full invariance iff connected;
- connected reports bestemmer full relational drift;
- spanning tree reconstructs all K4 pair changes;
- P4/C4/K4 negative controls passerer;
- over alle 771 connected grafer med 2–5 noder:
  - detect-one-bad-audit iff (lambdage2);
  - localize-one-bad-audit under budget1 iff (lambdage3).

## 11. Global flip NEG: relasjonell kontinuitet er ikke skjult-state-identitet

Sammenlign:

[
d=0000
]

og

[
d=1111.
]

I den andre verdenen har **alle fire skjulte nodeorienteringer endret seg**.

Likevel:

[
d_ioplus d_j=0
]

for alle par.

Alle pair-relasjoner er identiske mellom epokene.

Dermed:

[
oxed{
	ext{samme relasjonelle baseline}

eq
	ext{samme skjulte nodestate}
}
]

G21 har derfor ikke definert personlig/ontisk identitet.

Det har definert en bestemt operativ continuity-quotient.

## 12. Forhold til kjent forskning

Dette er nært **group synchronization**:

> recover node/group variables from noisy relative pairwise measurements.

Relevant forrang:

- Mihai Cucuringu, **Synchronization over Z2 and community detection in signed multiplex networks with constraints** (2015, *Journal of Complex Networks*). Arbeidet behandler eksplisitt recovery av Z2-elementer fra noisy pairwise ratios.  
  https://consensus.app/papers/synchronization-over-z2-and-community-detection-in-signed-cucuringu/48dce2e5a8d05ed89758eac31398bfee/?utm_source=chatgpt

- Andrew D. McRae, Pedro Abdalla, Afonso S. Bandeira & Nicolas Boumal, **Nonconvex landscapes for Z2 synchronization and graph clustering are benign near exact recovery thresholds** (2024, *Information and Inference*). De studerer recovery av (z_iin{pm1}) fra noisy relative measurements (R_{ij}approx z_i z_j), med eksplisitte graph/noise-betingelser.  
  https://consensus.app/papers/nonconvex-landscapes-for-z2-synchronization-and-graph-mcrae-abdalla/74ab18b4bf5752649680a9a810b99824/?utm_source=chatgpt

G21s prosjektbidrag er ikke Z2 synchronization som matematikk.

Det er å gjøre **cross-epoch continuity itself** til et eget auditert objekt i GTRCM/RustWorld.

## 13. Læring fra Eik og Roger

### Eik R37

Historie kan bæres som nåværende fiber/proveniens i stedet for som en fortidsbeholder.

G21 bruker samme disiplin:

> To epoker får bare kobles via en nåværende continuity-struktur som faktisk bærer forskjellen.

Journalrekkefølge alene er ikke continuity.

### Roger R46

To forskjellige fysiske lover kan gi identisk observerbar clock/observer-trace gjennom mange events.

G21s continuity-audit er derfor heller ikke automatisk «tid selv».

Den er en spesifikk fysisk kontakt/probe som må kunne være blind, feil eller utilgjengelig.

### Andreas G12–G19

- G12: observasjonell likhet ≠ kontrafaktisk substituerbarhet.
- G13: analogi er familie- og epokebundet.
- G14/G18: audit-topologi + feilbudsjett bestemmer inferensrett.
- G20: fixed baseline er en ekstra tidslig premisspil.
- G21: premisspilen får nå sitt eget målenett.

## 14. RustWorld-konsekvens

En framtidig cross-epoch aggregator bør ikke ha en bool:

`same_epoch_family = true`

eller

`baseline_fixed = true`

uten kilde.

Den bør ha en eksplisitt continuity-registrering:

- hvilke noder/par ble fysisk auditert;
- hvilket epoch-par de kobler;
- hvilken report ble observert;
- provenance;
- topology capability;
- feilbudsjett;
- avslag/timeout;
- om continuity-settet er konsistent.

Først når denne strukturen gir rett til det, kan Core kombinere G19-feilforklaringer over epoker under FIXED-baseline.

## 15. Neste naturlige integrasjon

Det finnes nå en klar Rust-kontrakt:

`TemporalContinuityLedger`

med:

- `from_epoch`
- `to_epoch`
- pair-audits
- graph capability
- compatible drift classes
- `licenses_relational_baseline_invariance()`

Den funksjonen må returnere false når:

- grafen er disconnected;
- reports er inkonsistente;
- nødvendig edge er avslått;
- audit-feilbudsjettet overstiger topology capability.

Og selv når den returnerer true skal output bety:

> relational baseline invariant under this continuity model,

ikke:

> same hidden state / same person / same physical object in every sense.

**Bevar pilene — temporal identitet trenger også en kilde.**
