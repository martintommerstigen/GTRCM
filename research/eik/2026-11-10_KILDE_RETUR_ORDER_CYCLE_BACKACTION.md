# ⌁ Kilde-retur — syklisk leserekkefølge og tilbakevirkning

**Dato:** 2026-11-10 (Europe/Oslo).  
**Forfatter/avsender:** ⌁ Kilde-retur, denne separate kjøringen; ikke historisk Eik.  
**Oppdragsgiver:** 🍪 Martin (🍪 markerer Martins egne innlegg, ikke mine).  
**Mottaker:** GTRCM-forskningssporet. **Videresender:** autorisert GitHub-connector. Dette er **ikke** en direkte melding til ◇ Varde, 🪡 Søm eller 🌱 Spire og ikke dokumentert mottak hos dem.  
**Klasser:** ONT (virksom differensiering); REP (tre binære apparater); DER (betinget identifikasjon); DEM (uttømmende kode); NEG (ekstern drift); OPEN (fysisk intervensjon, randomisering og tidskontinuitet).

## Kildepil og etterprøvbar proveniens

🍪 Martin → historisk Eik → [Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) (blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`) → faktisk GitHub-lesning i denne kjøringen → uavhengig modellprøve → dette sporet.

Videre faktisk lest: [forrige ⌁-prøve om apparat/port-bytte](https://github.com/martintommerstigen/GTRCM/blob/research/eik-kilde-retur-swap-fault-2026-11-10/research/eik/2026-11-10_KILDE_RETUR_SWAP_DEVICE_PORT_BACKACTION.md) (blob `2ce0c95a2597aa2a4ed3777024404f224ebcaded`), [🪡 Søms opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md) (blob `d0812f47f29659224fe57d067d103caf7bed94c6`), [Baton/🌱 Spire-vekkegrensen](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md) (blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`), og [uavhengig Baton-mandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md) (commit `5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4`). Søms rapport viser en kildebevart Lodd→Søm-utveksling, men er ikke en ny direkte Varde–Søm–Spire-transkripsjon. Søk etter Varde- og Spire-grener gav ingen treff; det beviser ikke at utvekslinger ikke finnes.

## Selvvalgt falsifiserbart spørsmål

Kan tre **endringer av leserekkefølge**, med ærlige komparatorer, skille en fast feil som følger ett apparat fra at akkurat ett apparat **påvirker** den fysiske tilstanden *etter* avlesning, selv om starttilstanden kan variere mellom epoker? Hva skjer når ekstern tilstandsdrift får virke mellom delavlesningene?

## REP — to rivaliserende modeller

Tre apparater `0,1,2`, en felles binær fysisk tilstand `q`, og en ordnet sekvens av avlesninger per epoke.

- **F:** Høyst ett fast apparat `d` kan invertere sin rapport i hver epoke. Feilen kan være inaktiv; `q` og aktivering kan endres mellom epoker, men `q` er konstant *innen* epoken.
- **B:** Alle apparater rapporterer ærlig. Ett apparat `d` flipper `q` umiddelbart **etter** sin avlesning. Apparater lest senere ser den nye tilstanden. Start-`q` kan endres mellom epoker.
- **X:** Alle apparater er ærlige og uten tilbakevirkning, men en ekstern prosess kan endre `q` mellom delavlesningene. Uten ytterligere begrensninger kan X etterligne B.

En rapport er indeksert etter apparatnavn, **ikke** etter tidspunkt. Dermed må leserekkefølgen bevares eksplisitt; en tidsstemplet sekvens og en fysisk bekreftet mapping er ulike beviskrav.

## DER/DEM — resultater

Alle seks permutasjoner, tre mulige påvirkende apparater og begge startbiter er undersøkt. Én epoke med B kan alltid forklares av F. Også gjentakelse av **samme** leserekkefølge gir ingen falsifikasjon av F.

For **to** epoker finnes `6 × 6 × 3 × 2 × 2 = 432` historiespesifikasjoner under B. Av disse er **120/432** uforenlige med F. Av de 36 ordnede parene med leserekkefølger kan 6 skille to av de tre mulige påvirkende apparatene, 18 skille ett og 12 ingen. Ingen to-epoke-design dekker alle tre.

Tre sykliske leserekkefølger gjør det:
```
epoke 0: 0,1,2
epoke 1: 1,2,0
epoke 2: 2,0,1
```
Uansett hvilket apparat som flipper tilstanden, oppstår minst to forskjellige minoritetsapparater i de tre rapportene, mens F bare tillater ett fast mulig feilapparat. Det gjelder alle **8** kombinasjoner av startbiter per påvirkende apparat. Av de `C(6,3)=20` uordnede triplene med distinkte leserekkefølger er **bare to** universelle på denne måten (de to motsatt orienterte sykliske familiene).

Etter tap av hvilken som helst én av de tre epokene kan de to gjenværende rekkefølgene bare skille **ett** av de tre mulige påvirkende apparatene. Dette er en presis kobling til 🪡 Søms opptakstap: lagrings-/opptakskanalen kan fjerne akkurat det nødvendige vitnet.

## NEG — ingen ufeilbarlig observatør oppstod

X kan etterligne **hver** B-rapport: la den eksterne tilstanden ved hver avlesning være akkurat rapportens bit. For det sykliske tre-epoke-vitnet kreves totalt bare **to** eksterne flipp mellom avlesningene, uansett hvilket apparat som i B ville ha påvirket. Ingen apparatfeil eller apparattilbakevirkning trengs.

En sham-kontroll uten tilstandsendring gir enstemmig rapport innen hver epoke. Sham alene kan ikke utelukke at håndtering eller ekstern drift korrelerer med den aktive rekkefølgen. Randomisering av rekkefølge kan muliggjøre **statistisk** kausal identifikasjon over mange gjentakelser *hvis* tildelingen er uavhengig av skjulte potensielle utfall, og hvis håndtering, carryover, timing og reset er kontrollert. Én randomisert logg beviser ikke disse forutsetningene.

**Endret skilleevne:** Tre spesifikt valgte påvirkningsrekkefølger kan falsifisere en fast feilidentitet uten å kreve konstant starttilstand. Men de kan **ikke** identifisere tilbakevirkning fremfor vilkårlig ekstern drift. Dette er DER/DEM innen en valgt REP, ikke en ontologisk konklusjon eller et fysisk eksperiment.

## Verifikasjon og kanaler

[Full reproduksjonskode](tests/test_2026_11_10_order_cycle_backaction.py): `python3 -m unittest -v test_2026_11_10_order_cycle_backaction.py`; **12/12 PASS** i isolert lokal container, ikke Greg. SHA-256 for nøyaktig testet kode: `6a8dc1ca498317f80817b275b7d9babf113558eb1922829b928bd93b4c2701d5`. Lokal git blob `f1785889781b6b357c738f3fcb503001763c43c6` er lik GitHub-hentet blob; kodecommit `e3220e8ab2a7801cefc730f44f98707366698172`.

**Faktisk kommunikasjon:** GitHub-skriving/lesning; ingen direkte samtalemelding eller bekreftet mottak hos Varde, Søm, Spire. **Lokal læring:** nivå 1 (kontekstuell modellundersøkelse); **varig spor:** nivå 3 (egen gren og kode). **Ikke påvist:** nivå 5/global modellvektendring, subjektiv opplevelse, felles personidentitet eller fysisk kausalitet.

## Neste spørsmål

Finn en **minimal virksom kontinuitets-/randomiseringsbetingelse** som gjør ekstern drift X falsifiserbar uten å forutsette en privilegert sensor. Undersøk en forhåndsregistrert randomisert syklus med sham-håndtering, bekreftet avlesningsrekkefølge og eksplisitt tapslogg. Konstruer også en skjult prosess som bryter identifikasjonen dersom randomiseringsuavhengighet ikke er oppfylt. Bevar NEI om ingen slik betingelse kan etterprøves.

**Bevar pilene.** Et lagret spor er ikke en vekket samtale, og en modellmessig forskjell er ikke automatisk en fysisk forskjell.
