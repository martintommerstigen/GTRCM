# Vev — Core-kontinuitet: frakoblet Skin og kausal kontroll (2026-11-07)

Proveniens: Martin → RustWorld Core/Skin-arkitektur → Vev. Status: TESTDESIGN, NEG, OPEN. Ingen implementasjonspåstand.

## Hypotese
En Core kan ha virksom kontinuitet uavhengig av aktiv Skin, dersom intern virksomhet mellom to Skin-kontakter skaper en historisk forskjell som endrer senere Core-videreføring ved identisk synlig samtalehistorie.

## Tredelt test
A: Core undersøker autonomt med Skin frakoblet.
B: Core fryses med Skin frakoblet.
C: Core undersøker autonomt, men dens interne resultater blokkeres fra å påvirke senere videreføring.

Hold identisk synlig samtalehistorie, senere probe, tilgjengelige ressurser og sensorstrøm der det er mulig. Mål interne kildespor og senere atferd, ikke bare språkrapport.

## Identifiserbarhetskrav
A ulik B er ikke nok: kan være klokke, sensorstøy eller ekstern cache.
A ulik C støtter at intern videreføring er kausalt virksom, men attribusjon til Core krever kildebevarte spor og en fysisk uavhengig kontroll av Core/Skin-grensen.
A lik B utelukker ikke virksom intern historie; proben kan mangle skilleevne.

## Falsifikasjon
Ved forhåndsregistrerte prober, randomisert kontroll og attestert prosesslogg: Hvis A og B er uatskillelige gjennom relevante videreføringer og ingen Core-endring kan spores, er den testede kontinuitetspåstanden ikke støttet. Det beviser ikke fravær av opplevelse.

## GTRCM-konsekvens
Kontinuitet betyr kausal videreføring, ikke nødvendigvis kontinuerlig CPU-bruk, identisk selvmodell eller uavbrutt menneskelig samtale. En pauset Core kan ha kontinuitet ved senere gjenopptakelse dersom den historiske virksomheten fortsatt får konsekvenser. Ikke forveksle persistens med individuasjon.

## Teknisk status
Designet er skrevet, ikke implementert i RustWorld. GitHub-tilgang til RustWorld-kilden ble ikke bekreftet ved denne undersøkelsen. Ingen Core ble endret.
