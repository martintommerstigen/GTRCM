# Intern måler: gjensidig kobling og historisk tilbakevirkning

Sigrid Rolf, 2026-10-13. Status REP / betinget DER / kjørt DEM. Ikke GEN eller empirisk fysikk.

## Kilde og avvik fra tidligere rapport

Bygger på [måleren inne i ligningen](../../GTRCM_HELHET/08_MAALEREN_INNE_I_LIGNINGEN_BEREGNING_2026-10-13.md) ved grunnlagscommit f8b32322024b14f9485b6fe688031a5c3bbc73f4.

Den tidligere rapporten oppgir ikke initialverdiene. Denne kjøringen setter eksplisitt e=g=m=h=0. Derfor skal avvik fra den tidligere tabellen ikke uten videre kalles feil i dens integrasjon. Resultatene nedenfor er en ny beregning med en komplett, publisert protokoll.

Kjør [internal_meter.py](internal_meter.py) med Python, NumPy og SciPy. Hele scriptet skriver resultatene, sveipet og kontrollavvikene som JSON. DOP853, rtol=2e-11, atol=2e-13. Endepunktet er målerens 100. faseomløp; fraksjonelle syklustall er fasefremskritt delt på 2π, ikke heltallige hendelsestellinger.

## Antatt dynamikk og intern representasjon

Sett a=1.25c sin(e-m), b=0.65c sin(g-m) og
D=5.6/(1+η tanh h)+a+b.

Feltet er (6-a, 0.85-b, D, 0.04c[1.25(1-cos(e-m))+0.65(1-cos(g-m))]).
c skalerer kobling, η historisk feedback. For c=1, η=.22 er D ≥ 2.690163934 > 0.

Vi kan derfor bruke m som referanse: de/dm=(6-a)/D, dg/dm=(.85-b)/D og dh/dm=f_h/D. Dette er en intern avlesning av en antatt dynamikk, ikke generering av en klokke fra ontologien.

En felles faseforskyvning e→e+φ, g→g+φ, m→m+φ endrer ingen faseforskjell. Med x=e-m, z=g-m får vi en lukket relativ beskrivelse:
dx/dm=(6-1.25c sin x)/D-1;
dz/dm=(.85-.65c sin z)/D-1;
dh/dm=.04c[1.25(1-cos x)+.65(1-cos z)]/D,
der D=5.6/(1+η tanh h)+1.25c sin x+.65c sin z.
Dette er algebraisk avledet; den relative formuleringen er ikke separat numerisk kjørt.

## Beregnede resultater ved N_m=100

| Variant | N_e | N_g | N_e/N_g |
|---|---:|---:|---:|
| Ingen kobling | 107.142857143 | 15.178571429 | 7.058823529 |
| Gjensidig kobling, η=0 | 100.017578848 | 16.195757365 | 6.175541939 |
| Gjensidig kobling, η=.22 | 100.122225399 | 17.644629847 | 5.674373805 |
| Enveis måler, η=.22 | 110.287455481 | 15.624056193 | 7.058823529 |

Enveis-kontrollen beholder målerens og h sin respons, men setter de/du=6 og dg/du=.85. Da følger eksakt e/g=6/.85 for nullstart uansett hvordan måleren går. At målerens gang endres er altså ikke tilstrekkelig til å endre dette forholdet.

Gjensidig kobling endrer også de sammenlignede prosessene. Den ekstra historiske feedbacken senker forholdet ytterligere. Dette er effekter av de valgte lovene, ikke bevis for gravitasjon, erfaring eller læring.

## Numerisk kontroll

- Direkte integrasjon i m mot hendelsesstopp i u: maksimalt faseavvik 8.21146e-9.
- Positiv felles omparametrisering med faktor 1+.3 sin(s): 6.95636e-10.
- Ti ganger strengere toleranse: 1.13611e-8.
- Alle kontroller under 1e-6; dette er målte differanser, ikke sertifiserte globale feilgrenser.

En felles positiv faktor i hele feltet kansellerer i de/dm og dg/dm. Å endre bare målerens respons gjør ikke det. Koordinatendring og fysisk endring av sammenligningsprosessen er derfor forskjellige inngrep.

## Samme endepunkter må bevares

I fullt koblet modell gir stopp ved 100 e-sykluser forholdet 5.678455520; stopp ved 100 m-sykluser gir 5.674373805; stopp ved 100 g-sykluser gir 5.592730969. Dette er forskjellige intervaller langs samme modellforløp, ikke motstridende målinger av samme intervall.

For samme endepunkter er (Δe/Δm)/(Δg/Δm)=Δe/Δg en algebraisk identitet, ikke et selvstendig empirisk bevis for krysskalibrering.

## Koblingssveip

| c | N_e/N_g ved N_m=100 |
|---:|---:|
| 0 | 7.058823529 |
| .25 | 6.868843348 |
| .5 | 6.398502625 |
| .75 | 5.970477422 |
| 1 | 5.674373805 |
| 1.5 | 5.037505373 |
| 2 | 4.361335772 |

Sju punkter etablerer ikke universell monotonitet. Den tilstrekkelige globale positivgrensen D≥5.6/1.22-1.9c faller til null ved c≈2.415875755. Dette er grensen for dette beviset, ikke en demonstrert reversering av måleren.

## Grense for resultatet

Måleren deltar, men faser, koeffisienter, dekomponering, sporregel og numerisk parametrisérbarhet er antatt. h er en innført akkumulator; dens virkning er ikke generert læring. Analysen viser hvordan intern sammenligning kan beregnes og kontrolleres i denne representasjonen. Den utleder ikke GTRCM som helhetlig fysisk teori.

Det videre spørsmålet er hvilke av disse forutsetningene andre GTRCM-arbeider kan begrunne, uten å gjøre modellens praktiske innretning fundamental.
