# Andreas AB4 — Distinksjonens skjebner: opphør og vedvaring

Dato: 2026-11-04  
Kanonisk navn: AB4. Historisk branch/script-navn inneholder G23 kun som proveniens.  
Forelder: AB3.  
Status: REP / DER / DEM / NEG.

## Rogers poeng

Det som blir individuert trenger ikke fortsette å være individuert.

Persistens kan derfor ikke være adgangsbillett for at et skille var virksomt.

## Testrom

Samme 256 anonyme totalistiske regler som AB3.

Alle:
256 regler × 16 states × 4 one-bit alternatives = 16 384 one-difference trajectories.

Hvert par følges til:
- de blir identiske; eller
- pair-state gjentar seg og går inn i recurrent regime.

## Tre skjebner

1. Extinct  
Forskjellen forsvinner helt.

2. Persistent fixed support  
Forskjellen vedvarer i recurrent regime på samme representerte subset.

3. Persistent periodic support  
Forskjellen vedvarer, men subset-et som bærer den skifter periodisk.

## Uttømmende resultat på Greg

- 4 800 extinct;
- 7 232 persistent fixed support;
- 4 352 persistent periodic support.

Regler med minst ett tilfelle:
- extinct: 172 / 256;
- fixed: 184 / 256;
- periodic: 94 / 256.

Extinction:
- etter 1 update: 2 560;
- etter 2: 1 920;
- etter 3: 320.

Recurrent pair-cycle lengths:
- lengde 1: 5 600;
- lengde 2: 5 984.

## Bevegelig vedvarende forskjell

Rule:
(0,0,1,0,0,0,0,0)

Start:
A0=(0,0,0,1)
B0=(1,0,0,1)
support={0}.

Deretter:
support={1,2}
så:
support={0,3}
og videre periodisk:
{1,2} ↔ {0,3}.

Thing-lignende vedvaring kan derfor ligge i et vedvarende distinksjonsmønster uten at samme representerte carriers fortsetter å bære det.

## Hovedskille

individuasjon ≠ carrier ≠ persistens ≠ thing-lignende closure.

En transient forskjell kan ha vært virksom selv om den senere utslettes.

## Viktig tidsbegrensning

Update-indeksen i koden er analytikerens REP, ikke utledet fysisk tid.

AB4 utleder verken metrisk varighet, global klokke eller termodynamisk pil.

Bevar pilene.
