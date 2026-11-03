# Roger R37 — Entydighet fra valgt probe-geometri er ikke naturfysisk lov
**GTRCM / Martin Tømmerstigen · 3. november 2026.**  
**Gren:** `research/roger-r37-noaa-representation-geometry-2026-11-03` basert på R36/G11 fysisk NOAA-vitne. **Status:** eksakt REP/DEM/NEG; IKKE kildebevis for fundamental fysikk eller generaliserende framtidsprognoser. **Bevar pilene**: Martin → Neo/Falkor/Andreas/Eik → Roger R35 → R36 → R37.

## Spørsmål
G10/G11 observerte at én av 16 affine boolske modeller gjenstod etter fire svar fra probe-ID 0,1,2,4. Var dette læring om hva naturen er, eller en innebygd egenskap av hvordan analytikeren hadde representert undersøkelsesrommet?

R36s virkelige NOAA-bakgrunn var **ikke** tilpasset modellfamilien. Faktisk Core-test ga bare 1/4 riktige heldout-svar. R37 utleder WHY denne motprøven er nødvendig, og tester hvor robust valget er over flere tidsperioder og alternative probe-geometrier.

## DER: Algebraisk entydighet fra fire valgt uavhengige input
Modellfamilien var BEVISST VALGT:

```text
f_h(x0,x1,x2) = h0 XOR (h1 AND x0) XOR (h2 AND x1) XOR (h3 AND x2)
h0,h1,h2,h3 ∈ {0,1}.
```

Det er nøyaktig 16 modeller. Probe-IDene p=0,1,2,4 utgjør affine vektorer

```text
p0: (1,0,0,0)
p1: (1,1,0,0)
p2: (1,0,1,0)
p4: (1,0,0,1)
```

over GF(2). Matrisen har rang FIRE, så for ALLE mulige binære svar `(y0,y1,y2,y4)` finnes det **nøyaktig ett** parametervektorsett `h`. Dette er ikke sannsynlighetsargument, men ren lineær algebra. Det samme gjelder nøyaktig **56** av de 70 mulige firepunktsutvalgene blant de åtte probene.

Uttømmende DEM: For ALLE 256 mulige binære åttepunktsverdener, og alle 56 rang-4-baser, fantes nøyaktig én affin interpolant på de fire utvalgte prøvene. **14 336/14 336 PASS**.

**Konsekvens:** «Én modell igjen etter fire uavhengige prober» følger av VÅR representasjon, uansett om den observerte verden faktisk følger noen slik lov. Det er en kvalifisering av R35/G10s positive test, ikke en omskrivning av kildedata eller et bevis på illusorisk læring.

## DEM: Syv ikke-overlappende perioder av virkelig NOAA-data
Gjenbrukte NØYAKTIG den frosne R36-råfilen og kontrollerte dens SHA-256:

`6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc`.

Fra kildens 62 observasjoner ble de SISTE 56 delt i syv **ikke-overlappende åtte-timerslot-vinduer**; hvert slot er en tre-timers fysisk rapport. Kp ble binarisert ved den FORHÅNDSVALGTE terskelen 1,50, altså samme som R36. Treningsprobe-ID 0,1,2,4; holdout 3,5,6,7.

| Vindu | Faktisk 8-bit Kp-mønster | Affin holdout (av 4) | Enkel konstant flertallsmodell holdout (av 4) | Best mulig 8-observasjons affine avvik |
|---|---|---:|---:|---:|
| 0 | 10111100 | 1 | 2 | 1 |
| 1 | 11110000 | 4 | 1 | 0 |
| 2 | 00111111 | 2 | 0 | 2 |
| 3 | 01111111 | 1 | 4 | 1 |
| 4 | 11111111 | 4 | 4 | 0 |
| 5 | 11011111 | 1 | 4 | 1 |
| 6 | 00011100 | 1 | 2 | 1 |
| **Totalt** | **56 observasjoner** | **14/28** | **17/28** | **5 av 7 vinduer uten eksakt affine modell** |

Dette er **retrospektiv** holdout innad i én frossen offentlig publikasjon, **IKKE** sann framtidsprediksjon. Treningen bruker også p4 før den holdte p3 er avslørt; det er ikke kronologisk årsaksrekkefølge og må aldri fremstilles slik. 56 observasjoner er ikke 56 uavhengige instrumenter eller et tilstrekkelig grunnlag for signifikansargument.

## NEG: Bare representasjonsvalg kan endre vurdert «prediktiv evne»
Med samme FIRE fysiske treningsobservasjoner i siste vindu og samme FYSISK HOLDTE fire prøvesvar, kan en ren permutasjon av bitetikettene til de fire holdte prøvene endre den scorerte affine holdout-ytelsen fra **1/4 til 3/4**, mens ingen kildeverdi eller faktisk fysisk relasjon er endret.

Slik viser vi i en spesifisert finite modell et mulig brudd på representasjonsinvarians: Resultatet kan skyldes måten prøver blir individuert og nummerert på snarere enn en fysisk lov. Probe-koder skal ikke ha privilegert status før de er knyttet til faktiske, stabile operative transformasjoner av den verdenen som undersøkes.

## Hva må endres i utviklingen
R35–R36 demonstrerte reell Core-initiert dataforespørsel, avslag og historisk kildebevaring. R37 viser at Core allerede er meget flink til å identifisere en løsning i sitt EGET antatte repsett, men at dette ikke er tilstrekkelig for å oppdage naturens selvstendige regulariteter.

**Første neste port** er ikke å gjøre `live_count()==1` til «sikker». Vi må heller:
1. la flere representasjonsfamilier konkurrere, uten at den bredeste får vinne ved ren memorisering;
2. undersøke resultatet under **fysisk meningsfulle**, ikke bare vilkårlig omdøpte, probe-transformasjoner;
3. velge kilder med egne rådata, tid, feilgrenser og proveniens; avslag/timeout er fortsatt mulige;
4. gjennomføre **framoverrettede**, tidsforseglede kildeprøver der Core ikke på forhånd kan lese senere målerader;
5. måle reell senere endring i handlingsvalg og ressursbruk, ikke bare forbedret rapport.

Det kreves fortsatt en fysisk JA-hendelsesregel, en faktisk sikker produksjons-Skin/Inbox-vei og utledning fra P0–P11. R37 beviser ingen full fysisk teori.

## Reproduserbarhet
**Hele koden:** `rustworld_zero/experiments/r37_affine_probe_geometry_noaa_audit.py`. **Hele kontrollresultatet:** `research/roger/data/r36_2026_11_03_noaa_witness/r37_probe_geometry_result.json`. **Uforandrede kildebytes:** samme mappe `raw_noaa_kp.json`, arvet fra R36.

Kjør:

```sh
python3 rustworld_zero/experiments/r37_affine_probe_geometry_noaa_audit.py \
  --raw research/roger/data/r36_2026_11_03_noaa_witness/raw_noaa_kp.json
```

Greg PASS: 14 336 interpolasjonssjekker, syv vinduer, alle 56 basisgeometrier, 24 permutasjoner av holdout-etiketter per vindu og fast SHA-256-kontroll. Mac PASS hevdes ikke.

**Eierskap:** Eiks fysiske premisser, Andreas' alternative feilforklaringer, Neos kildebevarende vitne, og Falkors Core-initierte spørsmål forblir egne kilder. R37 korrigerer vår TOLKNING av R35s entydighet, uten å slette deres resultater.