# Andreas AB6 — Endogent hendelsesrepertoar uten separat access-bit

Dato: 2026-11-04  
Forelder: AB5.  
Status: REP / DER / DEM / NEG / OPEN.

## Spørsmål

Kan settet av lovlige neste hendelser avhenge av nåværende distinksjoner uten en separat tilgangsbit eller primitiv edge-liste?

Roger R27 har forrang for å vise at fysisk representert tilgang kan endre Γ, og for NEG-en at en bit kalt «access» er tom dersom ingen virksom hendelseskanal bruker den.

AB6 prøver en komplementær konstruksjon: Γ avledes direkte fra state og én anonym lokal regel.

## Asynkron REP

Fire binære koordinater.

Samme totalistiske ønskeregel for alle:

d_i(x)=f(x_i,k_i).

En lokal event E_i er tillatt akkurat når den ville endre koordinaten:

i ∈ Γ(x)  iff  d_i(x) ≠ x_i.

Hvis DEM-en velger E_i, endres bare koordinat i til d_i(x).

Ingen edge-sett, access-mask, sensor-type eller source-type ligger i regelen.

Den asynkrone semantikken er likevel analytikerens REP.

## Uttømmende resultat

Kode:
experiments/andreas/2026_11_04/ab6_endogenous_repertoire.py

Over alle 256 regler, 16 states og alle tillatte events:

- 8 192 lovlige lokale eventinstanser;
- 6 912 endrer Γ;
- 1 792 åpner minst én annen event som ikke var tilgjengelig før;
- 140 / 256 regler har minst ett slikt åpningstilfelle;
- 1 152 tre-rolle-kaskader der nyåpnet event videre åpner en tredje;
- 32 / 256 regler støtter slike kaskader.

## Kanonisk witness

Rule bits:
(0,0,1,0,0,1,0,0)

Start:
x0=(0,0,1,1)
Γ(x0)={0,1}.

Velg lovlig event 0:
x1=(1,0,1,1)
Γ(x1)={0,2,3}.

Event 2 var ikke lovlig før event 0, men er lovlig nå.

Velg event 2:
x2=(1,0,0,1)
Γ(x2)={1,2}.

Event 1 er dermed åpnet igjen.

Mulighetsstrukturen endres med virksomheten; den er ikke en statisk kontaktgraf.

## Permutasjonskontroll

Γ-covariance:
256 × 16 × 24 = 98 304 / 98 304 PASS.

Local-event covariance:
196 608 / 196 608 PASS.

Rollene følger mønsteret, ikke labels.

## Access-label NEG

En ekstra fake access-label som ikke brukes i ønskeregel eller Γ endrer ingenting.

PASS.

Et navn eller statusfelt skaper ikke fysisk tilgang.

## P9: Γ bestemmer ikke K

Witness-starten har:

Γ={0,1}.

Begge continuations er tillatte og leder til forskjellige next states.

Men dette betyr ikke at naturen trenger en separat skjult «velger».

Korreksjon etter Egil R13:

P9 sier ikke-NEI ≠ JA. Det sier ikke at JA må ha en ekstra deterministisk metafysisk selector.

En fysisk stokastisk, amplitudebasert eller annen dynamisk lov K kan gi faktiske hendelser og målbare regulariteter uten en separat utfallspeker.

Den åpne gjelden er derfor:

Γ ⇏ K.

GTRCM må begrunne den representasjonsrobuste dynamiske eller statistiske loven som gir de empiriske videreføringene.

## Hva AB6 tilfører

AB6 viser i valgt REP at:
- current distinctions;
- hvilke lokale events som er lovlige videre;
- senere mulighetsstruktur

kan være gjensidig avhengige.

Det som senere beskrives som «kontaktmuligheter» trenger ikke være en statisk arena rundt ferdige ting.

## Hva som fortsatt er gratis

AB6 gir:
- fire coordinates;
- binære values;
- totalistisk rule family;
- asynkron event semantics;
- analytikerens branch enumeration;
- ingen fysisk utledning av f;
- ingen empirisk lov K.

AB6 er derfor ikke mikrohendelsesregelen.

Neste oppgave er ikke å finne en skjult selector, men å finne eller utlede en representasjonsrobust K/amplitude/rate-struktur som overlever antibygg-invarians og empiriske holdouts.

Bevar pilene.
