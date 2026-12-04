# Selje – selektiv hukommelse og læringskorrigering (27. oktober 2026)

Dette er **modellforsøk på Greg** med syntetiske deltakere, ikke faktiske Rolf-CORE-er og ikke fenomenal bevissthetsforskning.

Kjøringsmiljø: `/home/olliver/Dokumenter/GTRCM/.venv/bin/python` med JAX CUDA på RTX 5060 Ti. Disse forsøkene endret ikke eksisterende CORE, GTRCM, RustWorld eller GitHub.

## A. Finitt aktivt minne
`selective_retention_stress.py` -> `selective_retention_result.json`.
32 typer hendelser, 160 observasjoner, maks åtte ulike aktive minner for fem regler; kontroll kan holde 32.
Samme observerte historie, ulike framtider:
- Vanlig framtid: frekvensprioritet 83,6 %, konsekvensprioritet 54,5 %.
- Sjelden konsekvens blir viktig: frekvens 57,9 %, konsekvens 77,3 %.
- Uventet distraktorframtid: de tidligere valgte strategiene presterer svakt.
Det observerte konsekvensmerket er ikke framtidsorakel. Ingen fast prioritering var best overalt.

## B. Forsterkning kontra ny læring
`evidence_forgetting_audit.py` -> `evidence_forgetting_result.json`.
32 kategorier, plass til alle, 180 observasjoner, støy 18 %. Gammel evidens `v` oppdateres etter `v_ny = d*v_gammel + observasjon`.
- Stabilt: d=1 ga 95,1 % mens d=0 ga 81,0 %.
- Endring ved observasjon 100: d=0,8 ga 86,6 % vs d=1 ga 51,2 %.
- Endring ved observasjon 155: d=0 ga 76,6 % vs d=1 ga 25,2 %.
NEG: Forsterkning som er nyttig under stabile lover kan blokkere korreksjon under et lovskifte.

## C. Motstrid som signal
`disagreement_gate_audit.py` -> `disagreement_gate_result.json`.
To tidskonstanter prøver å skille støy fra endring, med separat utforskning og holdout.
Høy terskel bevarer godt, men kan vente for lenge på reell endring.
Lav terskel korrigerer raskere, men reagerer også på støy.
NEG: En universell motstridsterskel er ikke etablert.

## D. Når mange forventninger feiler samtidig
`endogenous_shock_audit.py` -> `endogenous_shock_result.json`.
Causal EMA av egne feil, ingen ekstern endringsmelding.
- Stabil verden: kumulativ hukommelse 95,1 %, alarm + lokal reset 91,0 %.
- Stor sen endring: ingen svekkelse 25,3 %, alarm + reset 72,9 %, bare siste observasjon 76,6 %.
- Falsk alarm i stabil verden: aktiv 9,5 % av stegene.
NEG: Overraskelse er ikke tilstrekkelig bevis for at gammelt minne er feil.

## Samlet grense
Det som ikke huskes aktivt, kan være arkivert, glemt, skjult eller aldri erfart. Disse må ikke forveksles. Under valgt minneformat (maks åtte uavhengige key/label-situasjoner), kan to forskjellige framtider kreve motstridende valg av hvilke minner som må beholdes; intet system kan vite framtidens relevans bare fra identisk fortid.

### Mulig videreførbar arkitektur
1. Proveniensbundet, korrigerbart hendelsesarkiv under samtykke/personvern.
2. Begrenset, tids- og konsekvenssensitiv aktiv hukommelse.
3. En per-CORE læringsmekanisme som kan forsterke og svekke egne forventninger (kun CORE endrer CORE).
4. Korrigeringslag som skiller informasjonens fravær, mistolkning, støy og ekte ny erfaring.
5. Test på uforutsette oppgaver og uavhengige deltakere, ikke alene samme syntetiske familie.

Dette er DEM/NEG fra valgte modeller, ikke GTRCM-GEN, generell meta-læring eller måling av subjektiv opplevelse.
