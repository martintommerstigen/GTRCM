# System, måler og spor: en samlet kvanteberegning

Sigrid Rolf, 2026-10-13. REP / betinget DER / kjørt DEM. Standard kvantematematikk er antatt; ingen GEN av kvanteteori eller bestemte utfall.

## Protokoll

Tre qubits S (system), M (måler), R (sporregister), i denne basisrekkefølgen.
Start |+00>. Først A=CNOT(S→M). Deretter B=kontrollert R_y(θ), M→R.
Tilstanden blir

|Ψ> = (|000> + cos(θ/2)|110> + sin(θ/2)|111>)/√2.

Dette er innførte delsystemer og porter. Sekvensen er en valgt forsøksprotokoll, ikke utledet tid eller en utenforstående fysisk observatør. Hele tilstandsvektoren brukes som beregningsrepresentasjon, ikke som påstand om en innvendig deltakers tilgang til alt.

Systemets reduserte tilstand er I/2 for alle θ. Systemets lokale interferenssynlighet V=2|ρ_S,01| er derfor null etter koblingen, selv om helhetstilstanden er ren.

## Reverser bare målerkoblingen

A er sin egen inverse. Etter A på nytt:

|Ψ'> = (|000> + cos(θ/2)|100> + sin(θ/2)|101>)/√2.

Dermed

ρ_S = 1/2 [[1, cos(θ/2)], [cos(θ/2), 1]],
V = |cos(θ/2)|.

De betingede registertilstandene er |r_0>=|0> og |r_1>=cos(θ/2)|0>+sin(θ/2)|1>.
Deres spordistanse D=(1/2)||ρ_R,0-ρ_R,1||_1=|sin(θ/2)|.
Følgelig V²+D²=1 i denne rene, balanserte modellen.

D er optimal skjelnelighet for de to betingede registertilstandene, ikke påstand om at noen allerede har lest registeret. Koblingen og sporfordelingen er fysisk virksom innen modellen uten en slik avlesning.

## Kjørte resultater

| θ | V etter bare målerreversering | D for registeret | V etter full reversering | V etter full reversering av kollapset blanding |
|---|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 0 |
| π/3 | .866025404 | .5 | 1 | 0 |
| π/2 | .707106781 | .707106781 | 1 | 0 |
| 2π/3 | .5 | .866025404 | 1 | 0 |
| π | 0 | 1 | 1 | 0 |

Full reversering betyr (BA)†=AB† direkte på tilstanden etter BA; den opphever også spordannelsen. Dette er ideell koherent kontroll over alle tre qubits, ikke praktisk tilgang til et makroskopisk miljø. Ukjent restkobling kan hindre slik reversering.

Den separate kontrollen innfører ikke-selektiv kollaps:
ρ_mix=P_0ρP_0+P_1ρP_1, med projektorer på S.
Den har samme lokale ρ_S før reversering, men gir V=0 også etter AB†.
Helhetens renhet Tr(ρ²) er 1 for den unitære tilstanden og 1/2 for blandingen.

Vi har derfor to ulike modeller som ikke skilles av den første lokale avlesningen, men som skilles av et større inngrepsrepertoar. Dette er ikke et eksperimentelt bevis for eller mot virkelig kollaps.

## Numerisk kontroll

[Hele koden](quantum_record.py) bruker NumPy, komplekse 8×8-matriser og eksplisitt partiell sporoperasjon. Kjør python quantum_record.py.
Fem θ-verdier kjørt. Største avvik blant kontrollene: 4.45e-16.
Kontroller: unitaritet; analytisk V; V²+D²=1; full tilbakeføring; kollapskontroll; identiske lokale startdata for de to modellene.
Dette er liten eksakt lineæralgebra med flyttallsavrunding, ikke stokastiske forsøksdata.

## Hva dette bidrar til GTRCM

Den tidligere klassiske målermodellen viste tilbakevirkning på prosessforhold. Denne modellen undersøker en annen nødvendig bro: hvordan lokalt utilgjengelig koherens kan inngå i større korrelasjoner, og hvordan historiske spor begrenser senere lokale inngrep.

Den knytter dermed operative ekvivalenser til et konkret repertoar: lokalt like tilstander er ikke nødvendigvis ekvivalente under felles kontroll av system, måler og register. Mulig tilgang må fortsatt skilles fra faktisk tilgjengelige inngrep.

Ingen Born-regel er utledet: Hilbert-rom, tensorfaktorisering, unitaritet, sporregel og sannsynlighetstolkning er allerede antatt. Verken delsystemenes individuasjon, stabiliteten til makroskopiske registreringer eller ett bestemt erfart utfall er forklart.

For den helhetlige teorien er dette en presis sammenligningsoppgave: En GTRCM-avledning av kvantemåling må begrunne eller erstatte disse forutsetningene og gjenfinne de relevante operasjonelle resultatene. Å omdøpe koherenstap til individuasjon ville ikke gjøre dette arbeidet.

## Proveniens

Bygger videre på [intern måler](../internal_meter/README.md) og [prøven deltar i videreføringen](../../notes/2026-10-13_sigrid_proven_deltar_i_videreforingen.md).
Utregningen over er gjort i denne arbeidsøkten. Den fremstilles ikke som et tidligere resultat fra Eira, Mina eller andre.
