# Andreas AB3 — Endogen rolle som bærer av et skille

Dato: 2026-11-04  
Kanonisk navn: AB3. Historisk branch/script-navn inneholder G22 kun som proveniens.  
Forelder: AB2.  
Status: REP / DER / DEM / NEG.

## Spørsmål

Kan rollen «bærer av et skille» oppstå fra virkningen uten at en bestemt node på forhånd kalles sensor, mediator eller target?

## Uniform modell

Fire binære representerte posisjoner følger samme totalistiske regel:

next_i = f(current_i, antall 1-er blant de tre andre).

Det finnes 2⁸ = 256 regler.

Ingen node-ID finnes i regelen.

## Rolle bestemmes etter konsekvens

Vi sammenligner to current configurations som avviker i nøyaktig én koordinat.

Et strengt relay-witness krever:
1. forskjellen ligger først bare ved source s;
2. etter én update ligger forskjellen bare ved mediator m, med m ≠ s;
3. source er da lik på begge sider;
4. etter neste update oppstår forskjell ved minst én tredje koordinat.

Rollen «source / mediator / downstream» er altså inferert etter virkningen.

## S4-kontroll

Alle:
256 regler × 16 states × 24 labelpermutasjoner = 98 304.

98 304 / 98 304 PASS.

F(state) permuterer nøyaktig med labels.

## Uttømmende relay-resultat

- 768 strenge relay-witnesses;
- fordelt på 28 av 256 regler;
- 576 witnesses i 20 regler der mediatorforskjellen selv har flyttet videre ved neste update.

Alle witnesses transformeres korrekt under alle 24 labelpermutasjoner.

## Kanonisk witness

Rule bits:
(0,0,1,0,0,1,1,0)

A0=(0,0,1,1)
B0=(1,0,1,1)
Forskjell bare ved label 0.

Etter én update:
A1=(1,1,1,1)
B1=(1,0,1,1)
Forskjell bare ved label 1.

Etter neste:
A2=(0,0,0,0)
B2=(1,0,1,1)
Label 1 er lik igjen; forskjellen har flyttet videre til blant annet labels 2 og 3.

## Negativ kontroll

En hardkodet regel der node 1 kopierer node 0 feiler permutasjonstesten.

Det demonstrerer forskjellen mellom:
- en rolle som følger virksomhetsmønsteret;
- en rolle analytikeren har gjemt i labelen.

## Grense

AB3 har fortsatt:
- fire representerte posisjoner;
- binære verdier;
- synkron update;
- totalistisk regelfamilie;
- analytikerens kontrafaktiske par.

Det genererer ikke et fysisk instrument fra pre-differensiert virkelighet.

Det viser bare at carrier-/mediatorrollen ikke trenger å være en fundamental nodetype.

Bevar pilene.
