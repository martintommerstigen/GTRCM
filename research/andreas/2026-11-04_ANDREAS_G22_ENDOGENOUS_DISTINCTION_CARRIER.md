# Andreas AB3 — Endogen rolle som bærer av et skille under anonym dynamikk

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g22-endogenous-distinction-carrier-2026-11-04`  
**Forelder:** Andreas G21.  
**Status:** REP / DER / DEM / NEG. Ikke instrument-GEN, ikke naturens mikroregel.

**Nummereringskorrigering:** Denne antibyggingslinjen fikk først lokale G20–G23-navn før det ble oppdaget at repoet allerede har en annen Andreas G20–G30-linje. Kanonisk navn her er Andreas AB3; historiske branch-/scriptnavn beholdes kun som proveniens.

## 1. Spørsmålet

G21 lot analytikeren installere et probe-repertoar.

Neste spørsmål var derfor svakere og mer konkret enn «skap instrumentet fra ingenting»:

> Kan rollen **bærer av en forskjell** oppstå fra samme dynamikk uten at en bestemt representert node på forhånd kalles sensor, mediator eller mål?

## 2. Uniform representasjon

Fire representerte binære posisjoner brukes som bokføring.

Alle følger **samme** totalistiske lokale regel:

[
x_i' = f(x_i,k_i),
]

der (k_i) er antall 1-verdier blant de tre andre representerte posisjonene.

Ingen node-ID forekommer i regelen.

Det finnes åtte mulige lokale inputtilfeller:

[
(x_i,k_i)in{0,1}\times{0,1,2,3},
]

og dermed:

[
2^8=256
]

mulige binære totalistiske regler.

## 3. Roller bestemmes etter virkningen

Vi sammenligner to aktuelle representasjoner som avviker i nøyaktig én koordinat.

Den koordinaten kalles **source** bare etter at paret er valgt.

Et strengt relay-witness krever:

1. ved (t_0): forskjell på nøyaktig én koordinat (s);
2. etter én uniform oppdatering: forskjell på nøyaktig én koordinat (m
eq s);
3. ved dette tidspunktet er source-koordinaten igjen lik i de to forløpene;
4. etter neste oppdatering finnes minst én forskjell på en tredje koordinat (t
otin{s,m}).

Da har skillet blitt båret av en annen representert del før det gjør forskjell videre.

Ingen av rollene er primitive typer i overgangsregelen.

## 4. S4-anonymitet

Alle 256 totalistiske regler ble kontrollert mot alle:

- 16 firebits-konfigurasjoner;
- 24 permutasjoner av de fire labels.

Totalt:

[
256\times16\times24=98,304
]

ekvivarianskontroller.

**98 304 / 98 304 PASS.**

For hver regel:

[
F(pi x)=pi F(x).
]

Dermed kan ingen bestemt label være skjult privilegert av selve regelen.

## 5. Uttømmende relay-resultat

Over alle 256 regler, alle 16 aktuelle konfigurasjoner og alle fire one-bit alternativer:

- **768** strenge relay-witnesses;
- fordelt på **28** av 256 regler.

I **576** av witnessene er mediator-koordinaten selv ikke lenger forskjellig ved neste steg; skillet er da flyttet videre fra mediatorrollen.

Disse 576 forekommer i **20** regler.

For hvert funnet witness ble alle 24 label-permutasjoner kontrollert.

Source-, mediator- og downstream-rollene flyttet seg nøyaktig med permutasjonen.

## 6. Kanonisk witness

En funnet uniform regel har bit-tabell:

[
(0,0,1,0,0,1,1,0).
]

Aktuelle representasjoner:

[
A_0=(0,0,1,1),
]

[
B_0=(1,0,1,1).
]

Forskjellen ligger først bare ved label 0.

Etter én virkning:

[
A_1=(1,1,1,1),
]

[
B_1=(1,0,1,1).
]

Nå er label 0 lik på begge sider.

**Kun label 1 bærer skillet.**

Etter neste virkning:

[
A_2=(0,0,0,0),
]

[
B_2=(1,0,1,1).
]

Label 1 er igjen lik.

Forskjellen har konsekvens ved blant annet labels 2 og 3.

Rollen:

[
\text{source}\to\text{carrier}\to\text{downstream}
]

er derfor en historieegenskap, ikke en nodeart.

## 7. Negativ kontroll

En separat regel lot representert node 1 eksplisitt kopiere node 0.

Denne regelen **feilet** permutasjonstesten.

Det er nettopp den typen skjult LEGO G22 skal avsløre:

> En modell kan se ut som om et instrument «oppstår» når analytikeren egentlig har kodet sensorrollen inn i labelen.

G22 teller bare relaywitness fra de uniforme, S4-ekvivalente reglene.

## 8. Hva som faktisk er utledet

I valgt REP er følgende mulig:

> En fysisk-lignende rolle som «den delen som akkurat nå bærer en forskjell videre» trenger ikke være identisk med et permanent, forhåndsnavngitt objekt.

Det passer direkte med antibyggingen.

«Bæreren» er den representerte delen som **i denne historien** har den nødvendige operative konsekvensen.

Ved en annen permutasjon eller historie kan en annen label ha samme rolle.

## 9. Hva som IKKE er utledet

G22 har fortsatt store gratis premisser:

- fire representerte posisjoner;
- binære verdier;
- synkron oppdatering;
- et valgt totalistisk regelformat;
- analytikerens evne til å sammenligne to alternative aktuelle konfigurasjoner;
- en ekstern modellindeks (t_0,t_1,t_2).

Derfor har G22 **ikke generert et fysisk instrument**.

Det har bare fjernet ett premiss:

[
\text{instrumentrolle}

eq
\text{fast nodetype}.
]

## 10. GTRCM-lesning

«Noe blir noe når det er noe for noe» kan i denne REP-en leses slik:

En representert del blir individuert som **carrier** når skillet den bærer er nødvendig for en forskjellig videre konsekvens.

Det er ikke carrierens navn eller stoff som gir rollen.

Det er den aktuelle virksomheten.

## 11. Neste spørsmål

Rogers poeng om ikke-persistens følger nå naturlig.

Hvis en carrierrolle kan flytte eller opphøre, må vi skille:

- at en individuasjon **var virksom**;
- at den **vedvarer**;
- at den vedvarende forskjellen danner en gjenbrukbar thing-lignende organisering.

G23 tester akkurat dette uttømmende.

**Bevar pilene.**
