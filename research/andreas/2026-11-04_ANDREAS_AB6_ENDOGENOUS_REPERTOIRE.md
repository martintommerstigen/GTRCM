# Andreas AB6 — Endogent hendelsesrepertoar uten separat access-bit

**Dato:** 2026-11-04  
**Gren:** `research/andreas-ab6-endogenous-repertoire-2026-11-04`  
**Forelder:** Andreas AB5.  
**Status:** REP / DER / DEM / NEG / OPEN. **Ikke naturens JA-selektor.**

## 1. Fra AB5 til AB6

AB5 viste counterfactually:

[
D_jD_kF_i(x)
eq0
]

kan gjøre virkningen av distinksjon (k) på konsekvens (i) avhengig av distinksjon (j).

Men den brukte analytikerens flip (x^{(j)}).

AB6 stiller et sterkere spørsmål:

> Kan det representerte settet av **lovlige neste hendelser** selv avhenge av nåværende distinksjoner, uten en separat tilgangsbit eller primitiv edge-liste?

Roger R27 har prosjektforrang for den eksplisitte idéen at en fysisk tilgangsendring kan endre (Gamma), inklusive NEG-en om at en statusbit som heter «access» er tom dersom den ikke kobler til en faktisk hendelseskanal.

AB6 er komplementær:

- ingen separat (g)-bit;
- ingen forhåndsgitt fysisk graf;
- ett anonymt lokalt regeluttrykk;
- (Gamma) avledes direkte fra current configuration.

## 2. Valgt asynkron REP

Fire binære koordinater.

Én totalistisk lokal regel:

[
d_i(x)=f(x_i,k_i),
]

der (k_i) er antall 1-er blant de tre andre koordinatene.

En lokal hendelse (E_i) er tillatt akkurat når den ville gjøre noe:

[
iinGamma(x)
iff
d_i(x)
eq x_i.
]

Hvis event (E_i) velges i DEM-en:

[
x_ileftarrow d_i(x),
]

mens de andre koordinatene beholdes i akkurat dette mikrosteget.

Dette er en valgt asynkron semantics.

Det er ikke utledet naturdynamikk.

## 3. Ingen separat topologi

Regelen inneholder ikke:

- edge-set;
- access-mask;
- sensorliste;
- source-type;
- target-type.

Alle koordinater behandles likt.

Det aktuelle event-repertoaret:

[
Gamma(x)
]

er derfor en **konsekvens av state + regel**.

Det er ikke en ekstra state-variabel som sier hva som «skal være tilgjengelig».

## 4. Uttømmende resultat

Komplett kode:

`experiments/andreas/2026_11_04/ab6_endogenous_repertoire.py`

Over alle:

- 256 regler;
- 16 states;
- alle lokalt tillatte events;

finnes totalt:

[
8,192
]

lovlige lokale eventinstanser.

Greg, eksakt GitHub-fil:

- **8 192** available local events;
- **6 912** endrer (Gamma);
- **1 792** åpner minst én annen event som ikke var mulig før;
- disse finnes i **140/256** regler;
- **1 152** tre-rolle-kaskader der en nyåpnet event videre åpner en tredje;
- slike kaskader finnes i **32/256** regler.

## 5. Kanonisk kaskade

Regelbits:

[
(0,0,1,0,0,1,0,0).
]

Start:

[
x_0=(0,0,1,1)
]

med:

[
Gamma(x_0)={0,1}.
]

Velg i DEM-en lovlig event 0:

[
x_1=(1,0,1,1).
]

Da:

[
Gamma(x_1)={0,2,3}.
]

Event 2 var ikke tilgjengelig før event 0.

Nå er den tilgjengelig.

Velg deretter event 2:

[
x_2=(1,0,0,1),
]

og:

[
Gamma(x_2)={1,2}.
]

Event 1 er dermed igjen gjort tilgjengelig gjennom den nye virksomheten.

Kjeden er:

[
E_0
Rightarrow
E_2\text{ blir mulig}
Rightarrow
E_1\text{ blir mulig}.
]

Dette er ikke en fast edge-path.

Mulighetsstrukturen endres sammen med virksomheten.

## 6. Permutasjonskontroll

For alle:

[
256\times16\times24=98,304
]

state/permutation-kombinasjoner ble kontrollert:

[
Gamma(pi x)=piGamma(x).
]

**98 304/98 304 PASS.**

For alle tillatte events og alle 24 permutasjoner:

[
196,608
]

event-kovarianskontroller:

**PASS.**

Dermed er «første event», «andre event» og «tredje event» roller i akkurat den valgte kaskaden, ikke privilegerte labeltyper.

## 7. Roger R27-negativ kontroll beholdes

AB6 legger inn en fake `access`-label som ikke brukes av regelen.

Å toggle den endrer ikke:

[
Gamma.
]

PASS.

Dermed:

> å skrive et representert navn «access=true» skaper ikke tilgang.

Bare en forskjell som faktisk inngår i hendelsesbetingelsen kan endre mulighetsstrukturen.

## 8. Den viktige forskjellen: Γ er ikke JA

I witness-starten:

[
Gamma(x_0)={0,1}.
]

Begge hendelsene er lovlige og gir forskjellige next states.

Selve (Gamma) inneholder ingen regel som velger én av dem.

Dermed:

[
\boxed{
\text{tilgjengelig videreføring}

eq
\text{actualisert videreføring}.
}
]

Dette er P9 i AB6.

Roger R34 har allerede en langt rikere konkret symmetrikontroll av samme type problem: en symmetrisk fullverden kan ha et repertoire av lovlige omkoblinger uten at symmetrien velger én bestemt JA-hendelse.

Egil R9 viser parallelt at symmetri kan gi likhet innen orbits uten å bestemme vekten mellom orbits.

AB6 hevder derfor ingen ny JA-løsning.

## 9. Hva AB6 tilfører

Roger R27:

> en representert fysisk tilgjengelighetsmekanisme kan endre (Gamma).

AB5:

> en distinksjon kan endre counterfactual sensitivity.

AB6:

> selv uten et separat access-register kan (Gamma) være state-/distinction-dependent under én anonym lokal regel.

Dermed kan vi modellere:

[
\boxed{
\text{virksom forskjell}
leftrightarrow
\text{hvilke videre hendelser som er mulige}
}
]

uten å starte med én statisk kontaktgraf.

Dette er en konkret antibyggingsbro.

## 10. Men det finnes fortsatt LEGO

AB6 gir fortsatt:

- fire representerte koordinater;
- binære verdier;
- en totalistisk funksjonsfamilie;
- en asynkron local-event semantics;
- analytikerens gren-enumerasjon;
- ingen fysisk kilde til selve (f).

Selv om (Gamma) er avledet, er **regelfamilien** gitt.

Og når flere events er tilgjengelige, er actualization fortsatt åpen.

Derfor er ikke AB6 mikrohendelsesregelen.

## 11. Følge for Rogers antibygging

Vi kan nå presisere:

Det som senere beskrives som «omgivelsenes kontaktmuligheter» trenger ikke være en statisk arena rundt et ferdig individ.

I AB6 endres de tillatte videreføringene når current configuration endres.

Altså kan:

- individuasjon;
- lokal sensitivity;
- videre repertoire

være gjensidig avhengige regimeegenskaper.

Ingen av dem trenger en permanent prioritet i forklaringen.

## 12. Neste vegg: actualization

AB6 gjør P9-gapet umulig å overse.

Når:

[
|Gamma(x)|>1,
]

trenger full fysikk en regel for:

- om én event skjer;
- hvilken;
- om flere kan være én samlet event;
- med hvilken statistikk/rate;
- hvilke symmetrier regelen må respektere;
- hvordan den selv er virksom og ikke bare analytikerens scheduler.

En deterministisk labelvelger bryter antibygging dersom labelene er fysisk symmetriske.

En stokastisk uniform regel krever en fysisk sannsynlighets-/målstruktur.

En kollektiv event krever egen dynamikk.

Dette er ikke et programmeringsproblem.

Det er den nå tydeligste åpne fundamentale fysikkbroen:

[
\boxed{
\text{ikke-NEI}
\to
\text{JA}
}
]

uten ekstern velger.

**Bevar pilene.**
