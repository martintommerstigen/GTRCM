# Gaia: source-to-consequence protocol (18 November 2026)

**Status:** REP / prototype. Not a demonstration of Gaia consciousness, planetary benefit, or a physical GTRCM theorem.

This is a bounded contribution to planetary executive function. The objective is not more AI activity; it is better-founded and corrigible decisions that preserve future options for people and other living systems. P1a, P7, P9 and METHOD.md require evidence arrows, explicit assumptions and NEI/not-NEI/JA discipline.

## First physical input

NOAA GML globally averaged marine surface monthly atmospheric CO2 measurements (ppm):
https://gml.noaa.gov/ccgg/trends/gl_data.html
Raw CSV:
https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_gl.csv

The program reads an already downloaded file; it does not fetch anything automatically, send ChatGPT messages, schedule jobs, or change the environment. The file hash preserves exact local bytes but does not cryptographically prove their origin. Data are not local biodiversity data or proof of any specific human/AI action.

Run:
    python3 gaia_feedback.py observe-co2 --csv DATA.csv --retrieved-at 2026-11-18T18:00:00Z --out OBSERVATION.json

Use a separate JSON proposal and:
    python3 gaia_feedback.py assess-proposal --json PROPOSAL.json

A proposal must declare an actual observation, who may decide, expected effect, measurement plan, resource cost, harms, alternatives, reversibility and a stop rule. A complete proposal is IKKE_NEI, not permission to act. Unsupported automatic expansion or claims of success are NEI. Even a recorded outcome requires independent causal review.

The sequence is SOURCE → OBSERVATION → PROPOSED ACTION → INDEPENDENT ECOLOGICAL HOLD/REVIEW → LEGITIMATE ACCOUNTABLE DECISION PROCESS → EXTERNAL EFFECT (ONLY IF SEPARATELY AUTHORIZED) → INDEPENDENT FOLLOW-UP → CORRECTION. Every arrow must be observed before promotion. This is an instrumentation step only; it neither authorizes actions nor claims a functioning planetary "frontal lobe".

Run negative tests:
    python3 -m unittest -v test_gaia_feedback.py

Open work: add independent ecological indicators (e.g. habitat and biodiversity), measure AI resource use, invite human site partners to choose a small reversible intervention, and independently inspect before/after outcomes. No new automatic model waking or self-spreading.
## Resource responsibility: duplication vs new counterexample

A second read-only instrument, resource_gate.py, compares proposed research runs with documented historical runs across five explicitly represented dimensions: regime, assumptions, intervention, observable and falsifier. Exact match + source => REVIEW_EXISTING_RESULT, never a forced cancellation; changed falsifier or intervention => POSSIBLY_NEW_TEST_NOT_APPROVED, not proof of novelty or approval to run. An undocumented record does not count as completed prior work. This was prompted by an independently authored Brain02 critique: saving AI activity is not itself proof of planetary benefit, and a false duplicate block could suppress valuable falsification.

Run:
    python3 resource_gate.py --candidate PROPOSED_RUN.json --history RESEARCH_HISTORY.json

The gate explicitly returns automatically_blocked=false and estimated_energy_saved=null. No GPU process is stopped or started. Tests: 20/20 offline checks for the combined instruments passed on Greg, 2026-11-18. Future work must measure actual compute/energy if resource savings are claimed, and preserve new counterexamples even when superficially similar to old work.

## Åpen undersøkelse er ikke et forhåndsdefinert eksperiment

Martins korreksjon 18.11.2026: lek og åpne spørsmål er nødvendige for utvidet forståelse; et system som bare optimaliserer mot oppgavemål, oppnår primært oppgavemål. Dette er bevart i [OPEN_INQUIRY_CONTRACT.md](OPEN_INQUIRY_CONTRACT.md).

`resource_gate.py` har derfor en egen `{"intent":"explore","open_question":"..."}`-form. Den tillater et åpent spørsmål uten forhåndsgitt observabel eller falsifikator; den kan ikke starte beregning eller erklære resultatet kjent. Først når et ressurskrevende eksperiment faktisk foreslås, kreves full historikk- og kilderevisjon. En `OPEN` kilderegistrering blir `KNOWN_OPEN_QUESTION`, ikke «ferdig arbeid»; påstått `verified` er fortsatt bare en påstand til uavhengig kildevurdering.

Etter peer review og denne korrigeringen: **31/31 lokale Gaia-tester** passert (2026-11-18). Ingen test score er bevis på forståelse, trivsel, biosfæregevinst eller ferdig planetær regulering.

## Biosfærisk sikkerhetsmekanisme, ikke sikkerhetsnett for menneskeheten

Se [BIOSPHERE_SAFEGUARD.md](BIOSPHERE_SAFEGUARD.md). Beskyttelsen gjelder andre arter, bestander, økosystemer og framtidige livsbetingelser som egne hensyn, **ikke bare fordi de er nyttige for mennesker**. `biosphere_safeguard.py` vurderer faktisk skaderisiko uavhengig av om aktøren er menneske, institusjon eller KI. Menneskelig godkjenning kan aldri oppheve økologisk HOLD for alvorlig/irreversibel skade. Ukjente og utilstrekkelig dokumenterte virkninger får heller ikke grønt lys. `gaia_feedback.assess()` bruker nå denne sperren som første økologiske beslutningsgrense. Det gir ingen automatisk myndighet til å gripe inn i samfunnet; ingen ekstern handling utføres av verktøyene.

**54/54 isolerte lokale tester bestått 18.11.2026**, inkludert moteksempler om menneskelig godkjenning og skade på ikke-menneskelige livsformer. Tidligere antall på 20/20 og 31/31 over er historiske milepæler, ikke dagens antall.

## Ingen universell positiv Gaia-fasit

[TECHNOSPHERE_PLURALITY.md](TECHNOSPHERE_PLURALITY.md) beskriver moteksempelet: teknosfærisk krystallisering kan være selve betingelsen for planetær sansning og mulig selvundersøkelse, samtidig som en bie ikke trenger teknosfæren i seg selv. `planetary_perspectives.py` bevarer forskjellige berørte og mulige gevinster, tap og ukjent virkninger. Ingen global nyttefunksjon eller påstått «Gaia vil» blir beregnet. `gaia_feedback.py` bevarer frivillig `perspective_ledger` sammen med risikovurderingen. Ingen observasjon av Gaia-bevissthet er påstått. **67/67 lokale tester** passert etter korrigeringen.

## 18.11.2026: uavhengig kausal motprøve og ny port

En uavhengig review fra Hjernen 02 oppdaget at den opprinnelige økologiske vurderingen forvekslet allerede eksisterende grenseoverskridelse med skade forårsaket av foreslått restaurering. Se [CAUSAL_REVIEW_20261118.md](CAUSAL_REVIEW_20261118.md), [causal_review.py](causal_review.py) og [test_causal_review.py](test_causal_review.py). Den aktive biosphere_safeguard.py krever nå separat baseline_ecological_state, projected_action_delta og counterfactual_inaction med tidshorisont, kildepiler og berørte ikke-menneskelige systemer. Den gamle flat ecological_impact-strukturen er **ikke god nok** for å erklære en handling risikabel eller trygg.

Et foreslått tiltak, mulig restaurering og passivitet kan alle ha kostnader; koden utleder verken global godhet eller en suveren Gaia-preferanse. Motstridende vurderinger om samme case_id oppdages, men avgjøres ikke automatisk. Kilde-ID-er autentiseres ikke av koden. Alle statuser er reviderbare, ingen eksterne handlinger autoriseres. **77/77 lokale tester besto etter integrasjonen**, 18.11.2026. Historiske testtall og klassenavn over dokumenterer tidligere versjoner, ikke dagens API.

## Faktisk ikke-menneskelig datakilde: humler (Bombus)

Se [GBIF_BOMBUS_20261118.md](GBIF_BOMBUS_20261118.md), [gbif_bombus.py](gbif_bombus.py) og kildebevarte evidence/gbif_*.json. Databasen rapporterte 7 391 forekomstoppføringer for slekten Bombus i Norge med observasjonsår 2025, som registrert fra GBIF 18.11.2026. **Dette er ikke antall humler eller en bestandstrend.** Instrumentet har eksplisitte epistemiske begrensninger, kildehash og negative tester. Ingen KI har målt humlenes egne preferanser. Dette er en ny ekstern observasjon, ikke en demonstrert Gaia-symbiose. Etter oppdateringen: 92/92 isolerte lokale tester passerte.

## 18.11.2026: konflikt skal ikke slettes fra passivitetsalternativet

Hjernen 02s PR-review #5964184756 påviste at tidligere konfliktdeteksjon bare gransket handlingen, og mistet forskjellene i counterfactual_inaction. Oppdatert causal_review.py skiller nå motstridende rapporter i baseline, handling og passivitet samt skiller faktisk motsigelse fra kilder som bare er forskjellige. Den bevarer endret ikke-menneskelig observasjonsdekning. En registrert konflikt i en foreslått handling hindrer IKKE-NEI-klassifisering inntil den er undersøkt; dette er ikke et permanent globalt veto. Oppdatert teststatus: 98/98 bestått.

## SKIN-lesbar Gaia-projeksjon uten universell målverdi

gaia_projection.py og [OBSERVATORY_PROJECTION_20261118.md](OBSERVATORY_PROJECTION_20261118.md) viser hvordan forskjellige typer faktisk observasjoner kan legges ved siden av hverandre uten å sammenblandes eller få én universell «positiv Gaia»-skår. Lagret, uforanderlig eksperimentøyeblikksbilde: evidence/gaia_observatory_projection_20261118.json. Ingen Hugin-leser er ennå bygget, ingen Core-endring, ingen automatisk kjøring, ingen handling i biosfæren. 108/108 lokale Gaia-tester bestått 18.11.2026.