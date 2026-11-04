# Andreas AB4 — Distinksjonens skjebner: opphør, fast vedvaring og bevegelig mønster

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g23-distinction-fates-2026-11-04`  
**Forelder:** Andreas G22.  
**Status:** REP / DER / DEM / NEG. Ikke partikkel-GEN og ikke naturens tidslov.

**Nummereringskorrigering:** Denne antibyggingslinjen fikk først lokale G20–G23-navn før det ble oppdaget at repoet allerede har en annen Andreas G20–G30-linje. Kanonisk navn her er Andreas AB4; historiske branch-/scriptnavn beholdes kun som proveniens.

## 1. Rogers korreksjon

Antibygge innebærer også:

> Det er ikke nødvendig at det som ble individuert fortsetter å være individuert.

Hvis virksomheten som gjorde skillet mulig opphører, kan også skillet opphøre.

Persistens kan derfor ikke brukes som adgangsbillett for eksistens.

G23 gjør dette til en eksakt finite kontroll.

## 2. Samme anonyme regelrom som G22

Vi beholder:

- fire representerte binære posisjoner;
- 256 S4-ekvivalente totalistiske regler;
- alle 16 aktuelle konfigurasjoner;
- alle fire one-bit alternativer til hver konfigurasjon.

Totalt:

[
256\times16\times4
=
16,384
]

orienterte én-forskjellsforløp.

For hvert par følger vi begge forløp til:

1. de blir identiske; eller
2. paret gjentar seg og går inn i en endelig syklus.

## 3. Tre operative skjebner

### A. Extinct

De to forløpene blir identiske.

Skillet er borte.

Det betyr ikke at skillet aldri eksisterte.

Ved (t_0) var de faktisk forskjellige i den valgte modellen.

### B. Persistent fixed support

Paret går inn i en recurrent syklus der samme representerte subset hele tiden skiller forløpene.

Dette er en enkel thing-lignende vedvaring.

### C. Persistent periodic support

Paret går inn i en recurrent syklus der selve subset-et som bærer forskjellen endres.

Da vedvarer **distinksjonsmønsteret**, men ikke den samme carrier-mengden.

## 4. Uttømmende resultat

Eksakt GitHub-kode:

`experiments/andreas/2026_11_04/g23_distinction_fates.py`

Greg:

[
16,384/16,384
]

forløp klassifisert.

Fordeling:

- **4 800** extinct;
- **7 232** persistent fixed support;
- **4 352** persistent periodic support.

Regler som tillater minst ett tilfelle:

- extinct: **172 / 256** regler;
- fixed support: **184 / 256**;
- periodic support: **94 / 256**.

Én regel kan naturligvis støtte flere skjebner avhengig av aktuell historie.

## 5. Hvor fort kan et skille opphøre?

Blant de 4 800 utslettede forskjellene:

- **2 560** opphører etter én oppdatering;
- **1 920** etter to;
- **320** etter tre.

Alle var likevel reelle one-bit forskjeller ved start i REP-en.

Dermed gir modellen en helt eksplisitt NEG mot:

[
\text{må vedvare}
Rightarrow
\text{må ha eksistert}.
]

## 6. Recurrent struktur

Blant de vedvarende parforløpene:

- **5 600** går inn i pair-cycle med lengde 1;
- **5 984** går inn i pair-cycle med lengde 2.

Dette er bare en egenskap ved det lille valgte totalistiske regelrommet.

Det er ikke en universell periodisitetslov.

## 7. Et skille som beveger seg mellom carriers

G23 finner et konkret periodisk eksempel.

Regelbits:

[
(0,0,1,0,0,0,0,0).
]

Start:

[
A_0=(0,0,0,1),
]

[
B_0=(1,0,0,1).
]

Første support:

[
D_0={0}.
]

Deretter:

[
D_1={1,2},
]

så:

[
D_2={0,3},
]

og så veksler systemet:

[
{1,2}
leftrightarrow
{0,3}.
]

Den vedvarende forskjellen er altså ikke knyttet til ett permanent carrier-sett.

Det gir en viktig modellmulighet:

> Thing-lignende identitet kan ligge i en **vedvarende virksom distinksjonsstruktur**, ikke nødvendigvis i fortsatt bruk av de samme representerte bærerne.

Dette er ikke en partikkelutledning.

Men det er nøyaktig den typen anti-LEGO-egenskap en senere partikkelutledning må kunne tåle.

## 8. «Ting» som senere regimeegenskap

G23 foreslår derfor et strengere språk:

### Individuasjon

At et skille faktisk er virksomt for noe.

Ingen persistens nødvendig.

### Vedvaring

At relevant distinksjonsstruktur fortsetter gjennom flere virksomme sammenhenger.

### Thing-lignende regimeobjekt

En vedvarende / gjenfinnbar individuasjonsstruktur som er tilstrekkelig lukket til å brukes som samme operative referent over relevante videreføringer.

Dette siste krever mer enn P1a.

Det er en regimeegenskap.

## 9. Dette endrer hvordan «partikkel» bør angripes

Vi bør ikke starte med:

> Hvilken minste ting er en partikkel laget av?

Et antibyggingsspørsmål er heller:

> Hvilken virksom distinksjonsstruktur kan forplante seg, vedvare eller gjenfinnes slik at et regime har rett til å behandle den som «samme partikkel»?

Da kan carrierne i representasjonen skifte uten at den effektive identiteten nødvendigvis gjør det.

Soliton-, quasiparticle- og feltmodeller kan senere være relevante **broer**, men ingen av dem skal installeres som fundament.

## 10. Ikke tid ennå

G23-koden bruker en ekstern indeks:

[
t=0,1,2,ldots
]

Det er analytikerens REP.

Den må ikke omtales som utledet fysisk tid.

Vega har allerede vist en sterkere sperre:

full intern hendelsesorden kan være invariant under fullverdens rategauge.

Derfor kan G23 bare si:

> Distinksjonsavhengighet har en representert rekkefølge i toy-modellen.

Det neste tidssteget må finne det som overlever om modellklokken omparametriseres eller stutter.

## 11. Samlet konsekvens fra G20–G23

Vi har nå fire forskjellige påstander som ikke må blandes:

### G20

Carrier-multiplicity er ikke fysisk identifisert når konsekvensene faktoriserer gjennom en grovere quotient.

### G21

Operativ grense = tap av konsekvensbevarende utbyttbarhet.

### G22

Rollen «bærer av skillet» kan flytte mellom anonyme representerte deler og bestemmes av historien.

### G23

Selve skillet kan:

- dø;
- vedvare på samme support;
- vedvare som et skiftende supportmønster.

Dermed er:

[
\boxed{
\text{individuasjon}

eq
\text{carrier}

eq
\text{persistens}

eq
\text{thing-lignende closure}.
}
]

Det er en vesentlig rydding av GTRCMs fundament.

## 12. Neste spørsmål

Før vi angriper masse eller partikler videre må vi rydde «tid».

Ikke ved å lese modellindeksen som fysisk.

Spørsmålet blir:

> Hvilken **påvirkningsorden mellom virksomme distinksjoner** er invariant når analytikerens ticks omnummereres, strekkes eller fylles med operative nullsteg?

Dersom en slik orden finnes, kan den være en før-metrisk tidsstruktur.

Varighet og klokker må komme senere gjennom intern sammenligning.

**Bevar pilene.**
