# Andreas G27 — Core-owned temporal inquiry med post-uniqueness challenge

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g27-core-owned-temporal-inquiry-2026-11-04`  
**Base:** G24 journaled temporal continuity.  
**Forskningsgrunnlag:** G25/G26.

## 1. Hva som flyttes inn i Core

G24 lot operatøren velge temporal pair-audits.

G27 introduserer opt-in:

`G13`

Der:

- epoch-pair og error budget åpnes fortsatt eksplisitt med `TB`;
- Core velger selv neste temporal pair;
- test-Skin kan bare svare på eller avslå **den aktive Core-requesten**;
- operatøren kan ikke bruke G13 CLI til å velge pair.

Scientific target/budget er fortsatt REP.

Pair-valget er Core-owned.

## 2. Query-policy

For hver tilgjengelig unauditert pair simuleres:

[
r_e=0,qquad r_e=1.
]

Core beregner G23 candidate counts etter hvert hypotetisk svar og velger minimax:

1. minste worst-case candidate count;
2. minste sum av branch counts;
3. deterministisk pair tie-break.

Ingen hidden true drift inngår.

## 3. G26-korreksjonen er implementert

G13 **stopper ikke ved unikhet** dersom det finnes en tilgjengelig unauditert pair.

Dermed er:

- `ZeroOnly`
- `UniqueNonzero`

provisoriske mens fysisk challenge-space fortsatt finnes.

Core fortsetter til:

- alle tilgjengelige pair-audits er brukt;
- modellen/budsjettet gir `Contradiction`;
- eller tilgangsbegrensning gjør videre audit umulig.

## 4. Contradiction

Når explanation set blir tom:

[
Q_t(r)=arnothing,
]

stopper temporal inquiry.

Flere constraints kan ikke gjøre et tomt candidate-set ikke-tomt under samme modell.

Outcome:

`MODEL_OR_BUDGET_FAILED:NO_FORCE_FIT`

Core utvider ikke budsjettet automatisk og endrer ikke observed reports.

## 5. Premiss-sensitivitet etter fysisk exhaustion

Når alle tilgjengelige pair-audits er brukt beregnes:

[
Q_t(r)
]

og, dersom mulig:

[
Q_{t+1}(r).
]

Hvis:

[
|Q_{t+1}(r)|>|Q_t(r)|,
]

lagres:

`temporal_premise_sensitive=true`.

Dette er ikke ny evidens.

Det er en markør for at slutningens unikhet er avhengig av feilbudsjetts-premisset.

## 6. Silence er tredje hendelsestype

Temporal inquiry timeout etter fire local cycles.

Ved timeout:

- ingen report skapes;
- pair blir ikke `refused`;
- `unresponsive[pair]` økes;
- pair legges i midlertidig scheduler-`cooldown`;
- Core kan samme cycle velge en alternativ pair.

Når en cooldown-runde er uttømt kan cooldown senere nullstilles.

Dermed:

[
	ext{silence}

e
	ext{decline}

e
	ext{observation}.
]

## 7. Decline

Matching Skin-decline:

- skaper ingen report;
- går inn i `TemporalContinuityLedger.refused`;
- fjerner aktiv inquiry;
- Core replanner rundt permanent unavailable pair.

Off-target svar/decline avvises.

## 8. Energi

Hver Core-originert temporal audit request koster én lokal energienhet fra `spire_1`, på samme eksplisitte forskningsmåte som tidligere inquiry-linjer.

Inquiry er dermed ikke gratis i world-regnskapet.

## 9. G11 videreføres

G13 er basert på Rogers R36/G11-linje.

Før en temporal bridge åpnes kan G13 fortsatt bruke active witness inquiry.

Når en G13 temporal bridge finnes, temporal inquiry får sin egen loop.

`TB` avvises dersom en G11 active-probe request allerede står åpen; den må avsluttes først.

Dette unngår to samtidige Core/Skin requests som om de var én kanal.

## 10. Rust-regresjon

Før World-integrasjon:

- query-selector module: **146/146 PASS**

Første World-run:

- 148/151 PASS
- tre tester stoppet.

To stopp var en gammel G12-only version guard på `temporal_explanations()`.

Den tredje viste at timeout korrekt opprettet cooldown, men scheduler ventet én ekstra `T` før alternativ request.

Korrigering:

- G13 får lese sin egen explanation set;
- timeout setter next temporal cycle til current cycle, slik at samme advance kan replanlegge fordi cooldown allerede blokkerer silent edge.

Etter korrigering:

- **151/151 Rust tests PASS**
- **0 failed**

Med CLI:

- **151/151 PASS**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**

## 11. Nye World-tests

1. G13 åpner Core-selected temporal pair etter explicit bridge.
2. Unique candidate etter fem reports får fortsatt sjette physical challenge.
3. Decline forbids bare requested pair og Core replanner.
4. Timeout markerer unresponsive, ikke refusal, og åpner alternativ pair.
5. Full one-error history blir unique ved budget1 men markeres premise-sensitive når budget2 gir flere kandidater.

## 12. Fersk E2E — faktisk zero drift, ingen auditfeil

Ny G13 world.

Bridge:

`epoch0 → epoch1, budget1`

Core valgte og fikk svar på alle seks K4 pairs.

Alle test-Skin reports = 0.

Final:

- reports = 6
- state = `ZeroOnly`
- candidates = 1
- requests = 6
- premise_sensitive = **false**
- complete = true

Replay:

- **PASS**
- event_replay = **15**
- head =
  `a4838a1e231a28a1814a25254d25d18618f699a5dbe8b502dadde0ca92366a93`

## 13. Fersk E2E — én bevisst auditfeil

Samme skjulte testdrift (q=0).

Første Core-selected audit får report 1.

Resten får 0.

Final:

- state = `ZeroOnly`
- candidates = 1
- premise_sensitive = **true**

Altså:

> Under budget1 er zero relational drift den unike forklaringen, men den unikheten forsvinner når samme evidence vurderes ved budget2.

Replay:

- **PASS**
- event_replay = **15**
- head =
  `54d22a15ab3a65a3537c2a83a62c18ffa0d0a6f26bd63f982d7e5349b94e1931`

## 14. Fersk NEG — to bevisste auditfeil

Testverdenens sanne relational drift er fortsatt:

[
q=0.
]

De to første Core-selected auditene får feil report 1.

Resten 0.

Core samler **alle seks** audits før closure.

Final under deklarert budget1:

- state = `UniqueNonzero`
- candidates = 1
- complete = true
- premise_sensitive = **true**

Dette er en faktisk selvsikker feil relativt til testverdenens skjulte (q=0).

Men Core-output bærer nå maskinlesbart at unikheten er premise-sensitive.

Replay:

- **PASS**
- event_replay = **15**
- head =
  `a29ea9f71a92faa8bbea67cd1b1f247f83d6df873346e8fe023cf9b86087d35a`

Dette er G18/G19/G26 no-go bevart, ikke skjult.

## 15. Fersk E2E — decline

Første Core-selected pair:

`mentor_lek ↔ mentor_ro`

Skin-test declines.

Outcome:

`NO_REPORT_CREATED`

Neste Core cycle velger:

`mentor_lek ↔ spire_1`

Status:

- requests = 2
- declines = 1
- reports = 0 på refused pair.

Replay:

- **PASS**
- event_replay = **5**
- head =
  `38f5dc705553c2d6c4b4dba552ce2ce7e49744a9bd10f0ec8ec332b37a1282e8`

## 16. Fersk E2E — silence

Første pair får ikke svar eller decline i fire cycles.

Resultat:

- timeouts = 1
- `unresponsive[mentor_lek↔mentor_ro]=1`
- pair er i temporary cooldown
- pair er **ikke** refused
- pair har **ingen** report.

Core åpner samme cycle alternativ:

`mentor_lek ↔ spire_1`

Replay:

- **PASS**
- event_replay = **7**
- head =
  `15d8fe805536c24256be7d75c701d92722956dd3a70b793b11f7712e9d29b4dc`

## 17. Hva som nå er håndfast

RustWorld har nå en journalreplaybar temporal inquiry-loop:

[
	ext{explicit epoch bridge}
ightarrow
	ext{Core-selected pair}
ightarrow
egin{cases}
	ext{report}\
	ext{decline}\
	ext{silence}
end{cases}
ightarrow
	ext{updated explanation set}
ightarrow
	ext{continued challenge}
ightarrow
	ext{physical access exhaustion}
ightarrow
	ext{premise-sensitivity check}.
]

External test-Skin velger ikke spørsmålet.

## 18. Hva som fortsatt er åpent

- error budget velges eksternt;
- epoch IDs velges eksternt;
- binary continuity probe er REP;
- local test-Skin er ikke fysisk instrumentattestasjon;
- Core lærer ikke error-process law;
- full K4 kan fortsatt være identisk under one-error og two-error histories;
- premise sensitivity viser sårbarheten, men velger ikke riktig budget.

Neste fysikknære spørsmål er derfor ikke «enda mer smart decoding».

Det er:

> Hvilken uavhengig fysisk relation kan gi evidence om **selve continuity-auditens feilprosess** eller om hvilken cross-epoch bridge som faktisk er bevart?

Der må vi ut av den samme coseten.

**Bevar pilene — Core velger nå spørsmålet, men premisset er fortsatt synlig.**
