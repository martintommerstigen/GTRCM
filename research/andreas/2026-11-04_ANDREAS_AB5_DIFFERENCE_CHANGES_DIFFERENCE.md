# Andreas AB5 — Et skille kan endre virkningen av et annet skille

Dato: 2026-11-04  
Forelder: Antibuild Core / AB1–AB4.  
Proveniens: Martin → Roger → Egil R0–R14 → Andreas AB-serien.  
Status: REP / DER / DEM / NEG / OPEN.

## Rogers spørsmål

Når en virksom forskjell finnes: kan den selv være med på å bestemme hvilke andre forskjeller som får konsekvens videre?

Roger R27 har forrang for å vise at en representert fysisk tilgangsmekanisme kan endre Γ.

AB5 fjerner den separate grafen og access-biten og spør bare etter state-avhengig sensitivitet i samme anonyme regel.

## Modell

Fire bits følger samme totalistiske regel:

F_i(x)=f(x_i,k_i),

der k_i er antall 1-er blant de tre andre koordinatene.

Ingen primitive edges finnes.

## Førstederivert

Definer en representert counterfactual effekt:

D_j F_i(x) = F_i(x) XOR F_i(x med bit j flippet).

D_j F_i(x)=1 betyr at one-bit-distinksjonen j ville endre neste konsekvens i.

En avledet influence graph kan tegnes etterpå med edge j→i akkurat når derivatet er 1.

Grafen er diagnostikk, ikke ontologisk fundament.

## Mixed andrederivert

D_j D_k F_i(x) er XOR av de fire target-outputene ved:
- x;
- flip j;
- flip k;
- flip både j og k.

Hvis dette er 1, endrer distinksjon j virkningen som distinksjon k har på konsekvens i.

Kortform:

ett skille endrer hvilken virkning et annet skille har.

## Uttømmende resultat

Kode:
experiments/andreas/2026_11_04/ab5_difference_changes_difference.py

Testrom:
256 regler × 16 states × 4 valg j × 3 valg k × 4 targets = 196 608.

Greg:
- 196 608 tester;
- 98 304 mixed derivatives ikke-null;
- 49 152 har target utenfor både j og k;
- 248 / 256 regler har minst én context-dependent distinction effect;
- 8 / 256 har ingen mixed interaction.

De åtte unntakene er nøyaktig den permutasjonsekvivalente affine familien:

F_i = c XOR a·x_i XOR b·parity(other three),

med a,b,c i {0,1}.

## Derived graph-kontroll

16 384 one-bit contexts.

- 14 592 endrer den avledede influence graph;
- alle 14 592 endrer også minst én relation som ikke er incident til context-biten.

For alle 196 608 tilfeller:

mixed derivative = 1 iff den tilsvarende influence-edge toggles.

S4-covariance:
98 304 / 98 304 PASS.

## Witness

Rule bits:
(0,0,0,0,0,0,0,1)

State:
(0,0,1,1)

Derived influence graph er tom.

Flip bit 0:
(1,0,1,1)

Da blir bit 1 sensitiv for alle fire targets.

Særlig:
effekten 1→2 går fra 0 til 1.

Forskjell 0 har dermed endret om forskjell 1 kan gjøre forskjell for konsekvens 2.

## Kritisk grense

AB5 bruker analytikerens counterfactual flips.

Den har ikke vist at disse alternative prepareringene er fysisk tilgjengelige.

Derfor er derived influence graph ikke automatisk den faktiske fysiske kontaktgrafen.

AB5 viser strukturell context-dependence, ikke fysisk tilgang.

Neste steg er AB6: la Γ av lovlige lokale hendelser selv avhenge av current state uten separat access-bit.

Bevar pilene.
