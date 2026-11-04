# Andreas G26 — Unikhet skal utløse motprøve, men motprøve kan ikke reparere feil premiss alene

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g26-disconfirmatory-temporal-inquiry-2026-11-04`  
**Forelder:** Andreas G25.  
**Status:** REP / DEM / NEG.

## 1. G25s problem

G25s Core stoppet ved første non-AMBIGUOUS state.

Under korrekt budget1 virket dette:

- 56/56 riktige;
- 24 verdener stoppet etter 5 audits;
- 32 etter 6.

Men med to faktiske auditfeil og fortsatt deklarert budget1:

- 112/120 ble unikt feil;
- 8/120 ble unikt riktig;
- 0 contradictions.

Det betyr at tidlig unikhet aktivt kunne beskytte feilmodellen fra en siste fysisk motprøve.

## 2. G26 sammenligner tre trinn

### EARLY

Første gang G23 explanation-set blir:

- ZERO_ONLY
- UNIQUE_NONZERO
- CONTRADICTION

lagres dette som den tidlige konklusjonen.

### EXHAUST

Selv etter unikhet fortsetter Core med alle fortsatt tilgjengelige K4 pair-audits.

Unikhet er derfor:

`PROVISIONAL`

fram til fysisk challenge-space er brukt opp.

### PREMISE_CHALLENGE

Når all fysisk K4-evidens er samlet, de samme observations re-dekodes under:

[
t=2
]

i tillegg til:

[
t=1.
]

Dette er **ikke ny evidens**.

Det er en test av om unikheten bare skyldes feilbudsjettsantakelsen.

## 3. Gyldige budget1-verdener

Alle 56:

- får alle seks K4 audits i EXHAUST;
- ender fortsatt på riktig unik relational drift ved budget1.

EARLY query count:

- 5 audits: 24
- 6 audits: 32

EXHAUST:

- 6 audits: **56/56**

Ingen korrekt konklusjon blir ødelagt av den siste motprøven.

## 4. Premissfølsomhet i korrekte verdener

Når full K4-evidence re-dekodes ved budget2:

- **8/56** forblir unike og riktige;
- **48/56** blir ambiguous.

De åtte robuste tilfellene er de åtte driftpatterns uten faktisk auditfeil.

De 48 verdenene med én faktisk auditfeil er:

- unike ved t=1;
- tre-kandidat ambiguous ved t=2.

Dette betyr ikke at t=2 er sannere.

Det betyr:

> konklusjonen «unik drift» var avhengig av budget1-premisset.

Core kan nå vise dette i stedet for å slette premisspilen.

## 5. Two-error-verdenene — før motprøve

G25-resultatet reproduseres:

- early wrong unique: **112**
- early correct unique: **8**

Dette er viktig: G26 endrer ikke historien for å få penere tall.

## 6. Etter full fysisk K4-audit

Når siste tilgjengelige audit også må gjennomføres:

States:

- CONTRADICTION: **24**
- UNIQUE_NONZERO: 84
- ZERO_ONLY: 12

Totalt unique under budget1:

[
96.
]

Alle 96 er **feil** relativt til testverdenens sanne drift.

Correct unique:

[
0.
]

Dermed har disconfirmatory continuation:

- avslørt 24 budget-violations;
- redusert wrong unique 112 → 96;
- samtidig fjernet de 8 tidligere «tilfeldig riktige» tidlige kandidatene fordi senere reports viste at deres budsjettfortelling ikke holdt.

## 7. Den siste edge-en hadde faktisk verdi

Blant two-error-verdenene der EARLY uniqueness oppsto etter 5 audits:

- antall: **56**
- state endret av sjette audit: **24**
- alle 24 ble CONTRADICTION.

I de 24 korrekte budget1-verdenene som var unike etter 5:

- state endret av siste audit: **0**.

Den ekstra motprøven var derfor ikke bare redundans i denne testen.

Den skilte reelle budget1-historier fra en del budget-violations.

## 8. Men 96 feil unikheter overlever alt K4 kan måle

Dette er G18/G19-grensen igjen.

For 96 two-error-verdener har full K4-report samme syndrome som en annen one-error-verden.

Ingen flere K4 pair-audits finnes.

Dermed:

[
	ext{mer questioning innen samme kontaktflate}
]

kan ikke løse problemet.

Det er et ekte identifiserbarhetsstopp.

## 9. Re-decode under budget2

Samme full-data, ingen ny måling.

Ved t=2:

- **120/120** blir AMBIGUOUS;
- true relational drift finnes i candidate-settet i **120/120**;
- unique: **0**.

Dette gjør budget1-feilen synlig som en premissfølsomhet.

Men det velger ikke riktig kandidat.

## 10. GTRCM-regel

En robust Core trenger derfor to forskjellige former for selvkritikk:

### Fysisk disconfirmation

[
	ext{unikhet}
ightarrow
	ext{fortsett tilgjengelige probes}
]

slik at modellen ikke stanser før tilgjengelige falsifikatorer er brukt.

### Premiss-disconfirmation

[
Q_t(r)
ightarrow
Q_{t+1}(r)
]

uten å late som dette er ny data.

Dette spør:

> Hvor mye av unikheten min kommer fra selve premisset?

De må journalføres som ulike piler.

## 11. Hva ingen av dem kan gjøre

Hvis:

- kontaktflaten er uttømt;
- samme report er kompatibel med flere fysiske historier under bredere modell;

kan Core ikke regne seg til ny tilgang.

Da trengs for eksempel:

- sterkere audit-topologi;
- flere noder;
- annen probe-familie;
- autentisert source behavior;
- cross-epoch evidence;
- fysisk intervention;
- begrunnet feilprosessmodell.

Dette samsvarer med Roger R46 og Eik R37:

> intern konsistens kan ikke skape en fysisk kontaktflate som ikke finnes.

## 12. RustWorld-konsekvens

En aktiv temporal Core bør minst ha states:

- `AMBIGUOUS_CONTINUE_INQUIRY`
- `UNIQUE_PROVISIONAL_CHALLENGE_REMAINING`
- `UNIQUE_EXHAUSTED_WITH_PREMISE_SENSITIVITY`
- `CONTRADICTION_MODEL_OR_BUDGET`
- `UNRESOLVED_ACCESS_EXHAUSTED`

Og separat:

- `unresponsive`
- `declined`
- `observed`

Neste integrasjon skal derfor **ikke** bruke G25s første-unique stop-rule.

**Unikhet er starten på motprøven, ikke slutten på undersøkelsen.**
