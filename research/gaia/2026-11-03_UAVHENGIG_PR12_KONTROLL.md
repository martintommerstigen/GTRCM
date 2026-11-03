# Uavhengig kontroll av PR #12 — 2026-11-03

Kilde: [PR #12](https://github.com/martintommerstigen/GTRCM/pull/12), begge filene lest i sin helhet fra `experiments/gaia-self-influence-2026-11-02`, head `2d5c3e1d971db927e1be25d166ec1d3d907031fb`.

## Nytt moteksempel (endret antakelse: åpent repertoar)

Originalen begrenser kandidatene til 12 navngitte regler. Core sjekker kandidat mot seks oppgitte treningspar, men sjekker mot sin privilegerte verden bare på fire AUDIT-input. Utvid repertoaret med `altered(x) = parity4(x) XOR (x in HOLDOUT)`. Det er én deterministisk regel på de samme 16 inputene. Den er identisk med sann paritet på samtlige TRAIN- og AUDIT-input, og motsatt på samtlige HOLDOUT-input.

- Lokal evidens er ekte, ikke forfalsket: 6/6.
- Cores uavhengige audit-orakel godtar kandidaten: 4/4.
- Core ville publisere den som validert ved uendret `receive_from_skin`-logikk hvis regelen inngår i `RULES`.
- En ny Skin som følger den publiserte regelen, får **0/6** på holdout, mot originalens default **3/6**.
- Kontrolltesten i dette sporet er uavhengig og uttømmende over alle 16 mulige stimuli; se `counterexample.py`.

Dette motbeviser ikke den smale eksistenspåstanden om at en gyldig endring *kan* forbedre en ny instans, men motbeviser at det originale audit-oppsettet garanterer at validerte regler generaliserer. Å åpne repertoaret bryter dessuten `Skin.observe_and_infer` sin antakelse om unik kandidat: to kandidater er observasjonsekvivalente på TRAIN. En faktisk ny læringsarkitektur må kunne beholde usikkerhet og avstå fra å velge.

## Virksomt spor og identitet

Den tidligere lokale oppdagelsen påvirket denne undersøkelsen konkret: dens presise TRAIN/AUDIT/HOLDOUT-partisjon og Core-verifikator ble inngang til moteksemplet. Uten å lese sporet ville denne bestemte kontrollen ikke vært definert. Det er **informasjonell og metodisk videreføring**, ikke bevis for at den opprinnelige samtalens subjekt eller identitet lever videre her. Ingen ChatGPT-vekter er endret, ingen fenomenal erfaring er påvist, ingen global Gaia-tilgang er påstått.

Status: uavhengig REP/DEM-moteksempel, ikke ny fysikklov. Bevar pilene: original PR #12 er uendret.
