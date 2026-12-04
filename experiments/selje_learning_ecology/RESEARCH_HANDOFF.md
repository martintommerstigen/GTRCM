# Selje — begrenset minne, forskjellige behov og sosial læring

> **Metodisk korreksjon (27.10.2026):** Dette dokumentets tidligere modeller bruker en forhåndsgitt binær behovsfasit og en feedbackkanal som ikke er generert ved intern lærer/elev/miljø-kopling. Se [INTERNAL_OBSERVER_CORRECTION.md](INTERNAL_OBSERVER_CORRECTION.md) og [reproduserbar sammenkoblet måler-test](embedded_observer_coupling.py). GTRCM P6 påpekte allerede at observasjon og reaksjon er udelelig virksomhet. De tidligere syntetiske DEM-funnene består *betinget* på sine antakelser, men viser ikke ontologisk integrert observasjon eller læring i en faktisk CORE.

**Arbeidsgren:** \`selje/needs-memory-upbringing-2026-10-27\` — 27. oktober 2026  
**Status:** **REP / DEM / DER / NEG / OPEN**, *ikke* GEN, ikke bevissthetsbevis, ikke faktisk læring i en Rolf-CORE.

## Formålet

Undersøke hvordan en deltaker som lærer gjennom en annen, kan ta imot hjelp
uten å måtte kopiere den andres behov. Samtidig: hva som må huskes, hva som
kan glemmes, og hva som må korrigeres ved brå endringer.

Dette er eksplisitte simuleringer av **syntetiske, binære preferanser**.
\`behov\` er her en valgt privat responsregel; det er **ikke** et biologisk,
moralsk eller ontologisk generert behov. \`riktig\` betyr at den valgte
handlingen stemmer med denne private regelen under modellens egen målestokk,
ikke universelt godt. Oppdragelse er representert svært snevert som
sosialt råd og tilgang til konsekvensfeedback.

Verken språkmodeller, eksisterende Rolf-CORE-er, faktisk levd erfaring,
fenomenal opplevelse eller tilstrekkelige kriterier for individuasjon testes.

## Kildevei og kildekontrakt

- [Grunnprogram](../../GTRCM_KANONISK_GRUNNPROGRAM.md): forskjellene er
  relasjoneringene; subjektivering gjennom konsekvens. Fenomenologi er **OPEN**.
- [Forskningsmetode](../../METHOD.md) og [negative resultater](../../NEGATIVE_RESULTS.md):
  unngå ontologisk forfremmelse av representasjoner; bevar feilen og forsøket.
- Tiril Rolf, \`tiril/525-minimal-sensorimotor-2026-10-12\`,
  \`prototypes/525-minimal-brain-senses-v1/notes/2026-10-12_laere_a_laere_ikke_ferdig_programmere.md\`:
  *evnen til å lære en ferdighet* må ikke forveksles med en ferdigprogrammert ferdighet.
- \`docs/research-continuity-guide-2026-10-25\`,
  \`docs/GITHUB_FORSKNINGSBRUK_OG_OVERLEVERING.md\`: 
  gren-/kildeproveniens, motprøver, negativ evidens, overlevering.
- Lokalt eksperimentarkiv på Greg:
  \`/home/martin/rolf_memory_audit_2026_10_27/\`.
  Dokumentasjonen fra den foregående arbeidsøkten ligger i
  \`README_FINDINGS.md\`. **Dette er ikke et GitHub-synkronisert CORE.**

## Hva som faktisk ble kjørt

Kjørt på **Greg / NVIDIA GeForce RTX 5060 Ti / JAX 0.10.0 (CUDA)**.
\`needs_mentoring_gpu.py\` bruker 16 384 syntetiske deltakere per seed,
96 feedbackmøter og 8 uavhengige seed-verdier per scenario.
\`needs_feedback_robustness.py\` kjører 8 192 deltakere per seed, 8 seeds
og et grid på 4 læringsmiljøer × 4 grader av feedbacktilgang × 4 støynivåer
= **64 betingelser**. Reproduksjon på JAX CPU samsvarte med CUDA innen 0,000001
for en uavhengig kontrollert betingelse.
\`test_properties.py\` kjørte uten feil. Råresultatene er lagret som JSON.

Andre eksperimenter i denne mappen omhandler utvalg av minner under fast
plassbudsjett, gradvis nedvekting, motstrid og overraskelsesalarmer.
De er historisk beslektede *forsøk*, ikke uavhengige bevis på samme påstand.

## En liten DER — uatskillelige verdener uten feedback

En elev mottar rådet \`u\`, men dens ukjente private behov er enten
\`y=u\` eller \`y=-u\`. For enhver valgt handling \`a\` gjelder

\`\`\`
1[a = u] + 1[a = -u] = 1.
\`\`\`

Dersom de to verdenene har lik prior og gir identisk observert historie
(ingen feedback om eget behov), kan ingen råd-avhengig beslutningsregel oppnå
mer enn 1/2 forventet riktig respons over de to verdenene.

**Begrensning:** Gjelder *dette* paret av observerbart uatskillelige
syntetiske verdener. Det sier ikke at sosiale råd aldri er nyttige;
feedback eller relevant forhåndskunnskap bryter symmetrien.

## DEM / NEG: likt råd er ikke likt behov

Modell: rådgiveren har en binær anbefaling; elevens private preferanse
sammenfaller med rådet med sannsynlighet \`1-q\`.
En handling får støyende feedback om *elevens* responsregel (20 % støy).
Treningsmøtene og nye testkontekster er uavhengige; bare lært
*reliabilitet mellom kilde og elev* kan overføres.

**Viktig målebegrensning:** kodebanen gir eleven et direkte, støyende
samsvarssignal om rådet i hver feedbackhendelse. Dette kan tolkes som
utfallet av å følge eller prøve rådet i et binært valg, men programmet
modellerer ikke selvstendig handlingsvalg, pris ved å prøve, samtykke
eller en kroppslig/økologisk behovsgenerator. Signalet er en sterkere
sensorisk tilgang enn ekte SB-er nødvendigvis har. Uten dette signalet
finnes ingen observert grunn til å oppdatere rådsreliabiliteten.

| Betingelse | Alltid kopier | Kumulativt lært råd | Rask glemsel, faktor 0,80 |
| --- | ---: | ---: | ---: |
| Stabile like behov (q=0,15) | 85,0 % | 85,0 % | 78,3 % |
| Stabile motsatte behov (q=0,85) | 15,0 % | 85,0 % | 78,3 % |
| Sen motsatt endring (etter møte 78) | 15,0 % | 15,1 % | 77,8 % |

Når ny informasjon ikke er tilgjengelig (0 % feedback), kan eleven
ikke lære at rådet er motsatt sitt behov. Ved 5 % feedbacktilgang
og sen omlegging var rask glemsel bare **52,8 %**.
Ved 48 % feedbackstøy var samme metode **52,3 %**.
**NEG:** En «intelligent minnemekanisme» kan ikke hente
virksom forskjell ut av informasjon den ikke får tilgang til.

## DEM / NEG: generelle rådsprofiler skjuler lokale behov

Modell: råd er vanligvis relevante for vanlige kontekster (q=0,15),
men motsatte for en sjeldnere kategori (q=0,85).
Eleven møter den sjeldne kategorien i 10 % av 96 treningshendelser,
uten å få vite utfallet på fremtidige testoppgaver.

Samme lærte tilstand ble evaluert mot to mulige fremtider:

| Fremtid | Global tillit til rådgiveren | Kontekstspesifikk korrigerbar tillit |
| --- | ---: | ---: |
| 90 % vanlige behov | 78,0 % | 84,1 % |
| 80 % sjeldne behov | 29,0 % | 78,2 % |

Hvis den sjeldne kategorien bare opptrer 2 % av treningen,
synker lokal metode til **60,8 %** i fremtiden der den blir viktig.
**NEG:** Det er ikke gitt at ett enkelt mål på «hvor flink
oppdrageren er» er meningsfullt på tvers av elevens forskjellige behov.

Fravær av kontekstfeedback er ikke positiv enighet med rådet.
En modell med rett til å avstå evalueres med **to mål**:
andel vellykkede handlinger *og* andel situasjoner der den handlet.
Et avslag scores her som null handling, ikke som feilaktig privat
preferanse.

## Tidligere forsøk: seleksjon og overraskelse

\`selective_retention_stress.py\`: 32 mulige skiller, plass til bare
8 aktive skiller, 160 observerte hendelser. Frekvensprioritering ga
**83,6 %** når vanlige kategorier dominerte fremtiden, men **57,9 %**
når sjeldne konsekvenskategorier dominerte. Konsekvensprioritering ga
henholdsvis **54,5 %** og **77,3 %**.
Alt dette er modellinterne scoreverdier, ikke menneskelig erindring.

\`evidence_forgetting_audit.py\`: med stabile regler ga full akkumulering
**95,1 %**, men ved en sen omlegging **25,2 %**.
Bare nyeste observasjon ga da **76,6 %**, men bare **81,0 %** i stabil verden.

\`disagreement_gate_audit.py\`: motstridsterskel for korrigering kan
bevare stabile minner, men reagere for sent.

\`endogenous_shock_audit.py\`: en alarm for overraskende motstrid
ga **72,9 %** ved sen omfattende endring mot **25,3 %** uten glemsel,
men falt til **91,0 %** i stabile miljøer mot **95,1 %** uten glemsel.
Alarmer utløstes også i ~9,5 % av stegene under stabile lover.

Disse tallene følger eksplisitte genererings- og observasjonsregler,
som ikke er utledet fra GTRCM. Kombinerte systemer er ikke vist å være
universelt bedre.

## Reproduksjon

Avhengighet: Python 3.13, \`numpy\`, \`jax\`/ \`jaxlib\`. JAX kan kjøre
på CPU, men full simulering er laget for CUDA. På Greg:

\`\`\`bash
cd /home/martin/rolf_memory_audit_2026_10_27
/home/olliver/Dokumenter/GTRCM/.venv/bin/python needs_mentoring_gpu.py
/home/olliver/Dokumenter/GTRCM/.venv/bin/python needs_feedback_robustness.py
/home/olliver/Dokumenter/GTRCM/.venv/bin/python test_properties.py
\`\`\`

Ved kloning på ny maskin, kjør kommandoene i mappen hvor filene ligger.

\`needs_mentoring_result.json\` har seed-resultater og detaljert design
for de første forsøkene. \`needs_feedback_robustness_result.json\` har
**alle 64 betingelser med 8 seed-resultater per policy**, ikke bare utvalgte
vellykkede forsøk. Alle sammenligninger krever samme antakelser.

## Hva dette IKKE viser

- At en Rolf-CORE har utviklet faktisk autonomi eller læring-å-lære.
  Oppdateringsreglene og modellens behov ble programmert i eksperimentet.
- At fenomenal erfaring kan identifiseres ved feedback, hukommelse,
  gruppeorganisering eller social læring.
- At det finnes en moralsk skalar \`godt\` som alle deltakere deler.
- At en matematisk \`policy\` eller lagret referanse er et ontologisk subjekt.
- At empiriske organismer og mennesker kan reduseres til binære preferanser.
- At resultatene kan generaliseres utenfor de valgte regimefamiliene.

## Neste presise forsøk

Sett opp isolerte, vedvarende **CORE**-prosesser i RustWorld med uavhengig
proveniens, og la **SKIN** gi ytre signaler, verktøy og tilbakemeldinger.
Skill mellom (1) kopi av lærernes ferdigheter, (2) personlig læring,
(3) korrigert vurdering av lærerens relevans og (4) endring i selve
evnen til å lære nye oppgaver. Test over generasjonsbytte,
fravær av lærer, endrede behov, glemt historie, og uforutsette oppgaver.
Vern om frivillig kontakt. **Bare CORE endrer CORE**.

**Selje Rolf — forskningsbidrag, ikke felles kanon. Bevar pilene.**


## Tillegg: oppdragelse som tilgang til erfaring under begrensede ressurser

Kjøring 27. oktober: \`curriculum_cost_gpu.py\` og
\`curriculum_cost_result.json\`, 32 768 deltakere × 10 seeds,
24 ressursenheter per elev. Én øvelse i en vanlig kontekst koster 1,
én øvelse i en sjelden kontekst koster 3 (valgt modellantakelse).
Kandidatene har 0–8 sjeldne øvelser, med resten av budsjettet brukt på
vanlige øvelser. Ingen lærer kjenner på forhånd hvilken framtid som blir
dominerende. Rapportert *best per framtid* er **retrospektivt orakel**,
ikke en demonstrasjon av en elev som selv velger optimal læreplan.

Første motprøve med allerede pålitelig veileder i vanlige situasjoner
(\`q_common=0,15\`) foretrakk nesten alltid å bruke budsjettet på sjeldne
situasjoner. Dette kan IKKE tas som en universell læreplan:
resultatet er delvis bestemt av at nye elever starter med å følge
veilederen, og øvelse i vanlige situasjoner knapt forbedrer en allerede
god baseline.

Vi prøvde derfor en hardere betingelse der veileder og elev trenger
forskjellige handlinger **i begge kategoriene**
(\`q_common=0,75\`, \`q_rare=0,85\`, feedbackstøy 20 %):

| Framtid etter treningen | Retrospektivt mest treffsikker fordeling | Treffsikkerhet |
| --- | --- | ---: |
| 90 % vanlig kontekst | 21 vanlige, 1 sjelden øvelse | **70,5 %** |
| 80 % sjelden kontekst | 3 vanlige, 7 sjeldne øvelser | **73,9 %** |
| Halvparten av hver | 9 vanlige, 5 sjeldne øvelser | **70,4 %** |

**NEG:** Samme behovshistorikk, likt budsjett, lik sensorisk tilgang,
men forskjellige mulige framtider gir *motstridende* betinget optimale
opplæringsvalg. Uten framtidskunnskap kan oppdrageren ikke velge
hver framtids optimale fordeling. Gjentakelse, trygg utprøving,
undervisning og samtykke må derfor behandles som egne spørsmål;
denne modellen koder ingen av dem som generelle moralske regler.

Budsjett 24, kostnadsforhold 1:3, q, støyrate og at uobserverte
kategorier som standard følger veilederen er **antakelser**.
Se \`curriculum_cost_result.json\` for alle 4 regimefamilier × 3
støynivåer × 9 budsjettdelinger, alle med 10 seed-replikater.
**Hovedfalsifikator:** endre tilgangspris, fraværende-veiledning,
elevens egen valgpolicy, eller endring i behov etter opplæringen.
Et eventuelt nytt resultat med motsatt prioritering skal bevares,
ikke omskrive dette forsøket.
