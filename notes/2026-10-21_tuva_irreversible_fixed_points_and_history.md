# Tuva Rolf — irreversible historiske forskjeller: metning, fikspunkt og inhiberende låsing
**Dato: 21. oktober 2026. Status: REP / DER / DEM / NEG / OPEN. Ikke GEN, ikke etablert fysikk.**

## Proveniens
Viderefører Tuvas `notes/2026-10-21_tuva_control_loop_area_and_probe_limits.md`: den forrige kontrollarealloven krevde inverse A-/B-inngrep. Nå undersøkes **utelukkende** idempotente, ikke-injektive og inflationære inngrep i en representert endelig Boolsk tilstandsorden. Eksisterende negative resultater og `CORE.md` beholdes. Matematikken om fair chaotic iteration / least common fixed point er kjent, ikke vår nye oppdagelse. GTRCM-grunnlaget forutsetter **ikke** Boolsk tilstand, gitt klokke eller scheduler.

## 1. REP: irreversible oppdateringer som lar rekkefølgehistorie mette
S={0,1}² med komponentvis orden; start 00:
```
A(x,y) = (1,y)
B(x,y) = (x,y OR x)
```
Begge er inflationære, monotone, idempotente og ikke-injektive. AB betyr A så B, ikke funksjonskomposisjon i vanlig høyre-mot-venstre notasjon.
- AB(00)=11, BA(00)=10.
- ABB(00)=BAB(00)=11.
- Under enhver videreføring hvor begge inngrep forekommer igjen og igjen (fair), blir resultatet 11. Historisk forskjell finnes **midlertidig**, ikke nødvendigvis varig.
- På nåværende tilgjengelig output O=x OR y er både AB og BA lik 1. En *aktiv* ekstra probe `C(x,y,r)=(x,y,r OR y)`, start r=0, gjør forskjellen tilgjengelig (r=1 mot r=0) før den mettes.

La A eller B velges uavhengig med sannsynlighet 1/2 for hvert av n **representerte hendelser**. Ved uttømmende telling:
```
P_n(00)=2^-n,
P_n(10)=n*2^-n,
P_n(11)=1-(n+1)*2^-n.
```
Bevis: 00 bare ord B^n; 10 bare ord B^k A^(n-k), k=0,...,n-1; alle andre ord ender 11. Fulltilstandens Shannon-entropi er 1.5 bits (n=2), 0.090395332310 bits (n=10), 0.000347001772 bits (n=20). Dette gjelder randomiseringsensemblet, ikke fundamental fysisk informasjon. For et fast antall a>=1 A og b>=1 B, er kun ett av C(a+b,a) distinkte ord et sluttord med y=0 (B^b A^a), så P(y=0|a,b)=1/C(a+b,a).

## 2. Eksakt DER: order-independent fair fixed points
La L være en **endelig** poset/lattice med et endelig antall monotone og inflationære selvavbildninger f_i, og start i x0. Anta sekvensiell atomisk oppdatering der hver f_i forekommer uendelig ofte (fair schedule).

Hver videreføring har x_n<=x_(n+1) (inflationær), derfor stabiliseres den i endelig høyde. Fairness sikrer at grenseverdien x* er felles fikspunkt. For ethvert felles fikspunkt y>=x0 gjelder induktivt x_n<=y, siden monotoni gir f_i(x_n)<=f_i(y)=y. Dermed er x* **minste felles fikspunkt over x0**, uavhengig av rekkefølge. Denne standardfikspunktssetningen begrenser GTRCM-modeller, men utleder ikke ontologisk persistens.

Merk også: Antall strenge økninger er begrenset av tilstandslatticens høyde. Derfor kan disse **rene** finitære inflationære oppdateringene ikke alene produsere uavbrutt, tilstandsendrende intern rytme. En ekstern scheduler i simuleringen er ikke en generert GTRCM-klokke.

## 3. REP/DEM: irreversibel historie som forblir skjelnelig under fair fortsettelse
Erstatt oppdateringsreglene med gjensidig inhibisjon:
```
A'(x,y)=(x OR (NOT y), y)
B'(x,y)=(x, y OR (NOT x))
```
Disse er **fortsatt inflationære, idempotente og ikke-injektive**, men de er **ikke monotone** for komponentvis boolsk orden.

Fra 00:
```
A'B' = 10, B'A' = 01.
```
Begge 10 og 01 er felles fikspunkter for A' og B'. Etter hvilken som helst senere sekvens forblir de forskjellige, selv om hver handling fortsetter å være mulig og blir anvendt uendelig ofte. Første handling bestemmer hvilken inhibert gren som låses.

Vanlig output x OR y er 1 i begge. Aktiv probe `C(x,y,r)=(x,y,r OR y)` skiller dem (r=0 for A'B', r=1 for B'A'), men er et separat antatt tilgangsregime. Ved uavhengig equiprobabel A'/B' på n>=1 hendelser er fulltilstandens fordeling alltid P(10)=P(01)=1/2; 1 bit om første handling er bevart i det representerte tilstandsregisteret. Dette er statisk lock-in etter første hendelse, ikke selvvedlikeholdende rytme, erfaringskrav eller læring.

## 4. Uttømmende to-bit søk / DEM
Alle inflationære selvavbildninger på {0,1}²: 4*2*2*1 = 16. Av disse er én injektiv (identitet), femten er ikke-injektive. Tolv er idempotente (11 også ikke-injektive). Kategorifordeling etter (idempotent, monoton) er:
- (ja, ja): 7
- (ja, nei): 5
- (nei, ja): 2
- (nei, nei): 2.

Det finnes 12²=144 ordnede par idempotente inflationære kart. Fra 00 har:
- 38 par ulik utgang etter AB mot BA;
- 22 par **begge** AB og BA i forskjellige felles fikspunkter (stabil order-lock-in);
- **0** av disse 22 har begge operasjonene monotone.
Klassifikasjonen er helt uttømmende i dette **lille, representerte** rommet. Alle 9²=81 par av monotone inflationære kart ble også kontrollert etter alternerende fair A/B-iterasjon og gav samme endefikspunkt, i samsvar med DER-teoremet.

## 5. NEG og åpent generativt spørsmål
NEG1: Ikke-invertibilitet + ikke-kommutativitet innebærer **ikke** vedvarende historisk differensiering.
NEG2: Selv vedvarende ulike felles fikspunkter innebærer **ikke** vedvarende aktivitet, endogen klokke, adaptiv læring eller subjektiv erfaring; disse modellene stanser i en fast tilstand.
NEG3: Monoton inflationær finite closure med fair tilgjengelighet kan ikke alene forklare permanent ordensavhengig individuasjon fra samme starttilstand; svakere premisser må oppgis.
NEG4: Ulike fullstendige tilstander kan være skjelnelige under aktiv probe uten å være skjelnelige under angitt passiv output.
OPEN: Undersøk hvilke mekanismer som *genererer* konkurrerende lokale begrensninger, gjensidig tilbakevirkning og dynamisk opprettholdt identitet uten gitte tilstander, global tid, statisk lock-in eller ekstern scheduler. Denne matematiske toy-modellen viser nødvendige skilleprøver, ikke en fysisk GEN-utledning.

**ASSUMED:** to bit, ordensrelasjon, fast event-alphabet, omverdenens valg av neste handling, mulig C-probe. **DER:** konvergens under monotoni/fairness; eksakte fordelinger. **DEM:** eksakte småtilstandssøk. **NOT DERIVED:** GTRCM atomos, rom, masse, gravitasjon, klokker, opplevende subjekt, universell fysisk persistens.

## Reproduksjon og bakgrunn
`experiments/dwell_drift_2026_10_21/tuva_irreversible_memory.py`: Python standardbibliotek, enumererer opptil 2^13 ord, 16 inflationære kart og samtlige 144 ordnede par; kjørt lokalt med PASS.
Bakgrunn: monotone fair fixpoint/chaotic iteration er etablert matematikk, se f.eks. https://arxiv.org/abs/2602.10486 og tidlig Cousot/Cousot/Apt-arbeid. Notatet påstår ikke matematisk prioritet.
