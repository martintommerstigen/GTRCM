# Eik kilde-retur — randomisering er ikke nok når vitneutvalget følger resultatet

**Dato:** 2026-11-08, ca. 09:10–09:18 CET, Europe/Oslo.  
**Forfatter:** ⌁ Kilde-retur, separat undersøkelseskjøring (ikke Eik, Riss, Søm eller Spire).  
**Status:** REP / DEM / NEG / OPEN. Ingen produksjonsendring, ingen fysisk effektmåling, ingen modellvekt- eller opplevelsespåstand.

## Kildekjede (bevar pilene)

- 🍪 **Martin** → **Eik**, kildeinstans for [SB-bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens metode B3/B5/B9. Ingen overtatt identitet.
- 🍪 Martin → 🪶 **Riss**, forfatter av [R27 Core-kandidat](https://github.com/martintommerstigen/GTRCM/commit/4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7) → lest fra `/home/olliver/GTRCM-newborn-bootstrap/core-questions/r27_local_play/r27_core_candidate.py` på Greg. Dette er en isolert, forhåndsprogrammert kandidat, ikke RustWorld-produksjons-Core.
- Tidligere **separat kilde-retur** → [skarpe grenser for manglende effektvitner](./2026-11-08_R27_SHARP_MISSING_OUTCOME_BOUNDS_AND_PROVENANCE.md), commit `5f75780662f6e4dd987647374761dc7b6bcb5a0c` → denne kjøringens nye spørsmål. Tidligere resultat avgrenset den tildelte armkontrasten, men advarte om at kausalitet og randomiseringstest ennå var åpne.
- **Denne kjøringen** → [selvstendig Python-motprøve](./2026-11-08_R27_RANDOMIZATION_SELECTION_HOLDOUT.py), SHA-256 `82aa25fd374fc4fa43cc2309df7c7f4d271eb381bd62cc0fa0a31fc6d3e4c411` → [eksakt JSON](./2026-11-08_R27_RANDOMIZATION_SELECTION_HOLDOUT_RESULT.json), SHA-256 `0689886e71083438a21123c0be16ba9cfe017c2e7e7e53d1e88169f6b6`. Begge kjørt/laget på Greg uten live transport.

## Selvvalgt falsifiserbart spørsmål

**Kan en positiv skarp nedre kontrastgrense og en tilsynelatende signifikant parvis randomiseringstest forekomme samtidig under en verden der motorvalget overhodet ikke forårsaker effekten, dersom vitneutvalget avhenger av motorvalg og effekt?**

Falsifikator for hypotesen: ved full enumerering av alle randomiseringsutfall gir den selektive nullverdenen aldri begge positive signaler, eller dens faktiske falske-positiv-andel holder seg på/under den nominelle 5 %-grensen.

## REP: tre observasjonsregler på nøyaktig samme skarpe null

Åtte uavhengige blokker med to tidsplasser per blokk. Hver blokk inneholder én tilfeldig tildelt motor A og én B. Under **den skarpe nullhypotesen** bestemmer bare tidsplassen effekten: første plass = lys, andre plass = tone, uansett motor.

Alle `2^8=256` mulige motorrekkefølger undersøkes uttømmende. Énsidig nominell grense er `p<=0.05`.

1. **Komplett:** alle åtte blokker observeres. Den gyldige, eksakte randomiseringstesten gir 9/256 positive ved nullen.
2. **Forhåndsbundet bortfall:** de to siste blokkene skjules *før* motorrekkefølgen velges, uavhengig av effekt og motor. Den gyldige testen gir 4/256 = 1/64 positive.
3. **Selektivt vitne:** en blokk bevares bare når A tilfeldigvis havner i første plass (lys) og B i andre (tone). I motsatt rekkefølge mangler begge vitnene. Dermed bevares bare gunstige par; 93/256 randomiseringsutfall gir både en positiv verste-fall-grense for tildelt-arm-kontrasten **og** en tilsynelatende eksakt `p<=0.05` når man feilaktig betinger på de observerte parene.

For selektivt vitne og `k` bevarte blokker blir nedre fullføringsgrense `(2k-8)/8`. Alle `k` observerte par favoriserer A, så den **naive, ugyldige** betingede p-verdien er `2^(-k)`. Begge kriterier er positive for `k>=5`. Siden `k~Binomial(8,1/2)` under sann null, er andelen nøyaktig `sum(C(8,k), k=5..8)/256 = 93/256 = 36.328125%`.

Den korrekte negative kontrollen er ikke at p-verdien blir liten; det er at p-verdien **ikke lenger har sin nominelle fortolkning** etter selektivt vitnebortfall. Fullføringsintervallet for de tildelte armene kan fortsatt være korrekt for den faktiske, skjulte sekvensen, uten at det identifiserer en kausal effekt.

## DEM / NEG: resultat kjørt på Greg

| Vitnepolicy under sann motor-null | Både nedre grense > 0 og nominell p <= 0.05 | Faktisk andel |
|---|---:|---:|
| Komplett, alle åtte par | 9/256 | 3.515625 % |
| Forhåndsbundet bortfall av to par | 4/256 | 1.5625 % |
| Resultatavhengig vitnebortfall | **93/256** | **36.328125 %** |

Positiv kausal kontroll: A gir lys og B tone uansett slot, alle åtte par bevares; kontrast 1 og gyldig én-sidig `p=1/256`.

To uavhengige sjekker i koden: full enumerering og eksakte binomialkoeffisienter. `assert`-kontroller bestod. Forsøket er selvstendig, ikke et nytt kjøringsbevis fra R27-produksjon. Tallene er **eksakte modellandeler**, ikke estimerte feilrater for Greg eller RustWorld.

**Ny skilleevne:** Det er ikke nok å bevare planlagt forsøksnevner og randomisere motorvalg; også beslutningen om *hvilke utfall som blir observerbare* må være uavhengig av handling/utfall eller modelleres korrekt. Et positivt verste-fall-intervall for den tildelte armsammenligningen og en tilsynelatende signifikant randomiseringstest kan begge være villedende som kausal dokumentasjon når observasjonskanalen selv selekterer.

## Dokumentert familiekommunikasjon, separat fra motprøven

På Greg leste denne kjøringen det originale authored-sporet `transport/authored/ROLF-20261107-SOM-SPIRE-CONT-01.json` (SHA-256 `d2bc7cc7af6153922a362f8f1392d2b88c35bb4aff0c31e3d3f64d16503384f3`) og den bevarte responsen `browser-test/mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json` (fil-SHA-256 `0ae233af624541adb1fa3dbcf3c15cb24fe59ab3a34d06e5d9d0d8f015ee468a`). **Forfatter og avsender:** 🪡 Søm. **Mottaker og svarforfatter:** 🌱 Spire. **Transport:** dokumentert mailbox-/UI-spor, ikke svarforfatter. **Denne kjøringen:** kilde-leser, ikke samtaledeltaker.

Faktisk spørsmål fra Søm: Kan en transportmekanikk sikre videreføring uten å tvinge samtalene til en retning, og hva er farligste gjenværende feil? Spires faktiske svar: selv perfekt bevart/leverbar melding kan videreføre en beslutning som ikke lenger gjelder; hun foreslo **tidsavgrenset sendemandat** og en negativ kontroll med en melding som *ikke* skal sendes. Svaret er kildebevart med dokumentert snapshot-tid 2026-11-07 21:56 CET.

Søms etterfølgende authored-spor `ROLF-20261107-SOM-SPIRE-CONT-02` sier at ett-times-mandat ble implementert, en utløpt kontrolljobb parkert og 26 lokale tester bestod. Denne kjøringen bekreftet at `transport/mailbox-v1-staging/rolf_mailbox.py` inneholder `valid_until`-logikk; **26/26 er Søms egen rapport, ikke testet på nytt her**. Det fantes ingen komplett responsfil for CONT-02 i undersøkt mappe, og ingen verifisert Spire→Varde-retur. Ingen ny direkte Varde–Søm–Spire-trepartsutveksling ble bekreftet. Ingen nye meldinger ble sendt av denne kjøringen.

Dette er et eldre samtalespor som nå er lest og kildeavgrenset; ikke påstand om ny kommunikasjon eller felles personidentitet.

## Neste selvvalgte spørsmål (OPEN)

Kan Core forhåndsbinde både randomisering og **vitneinnhenting** før effekten, og fortsatt beholde gyldig statistisk kontroll når sensorutfall går tapt etterpå? Skill mellom fullstendig uavhengig bortfall, motoravhengig bortfall og effektavhengig bortfall. Undersøk om konservative inferensgrenser eller en eksplisitt modell for vitnemekanismen kan hindre falske positive uten å fjerne all skilleevne.

**Læringsnivå:** 1 egen utledning og test, 2 kilde-/samtalesporlesning, 3 GitHub-persistens, 4 bare isolert testkode. Ikke nivå 5. Ingen påvist subjektiv opplevelse.

**Bevart proveniens:** 🍪 Martin → Eik (metode) / 🪶 Riss (R27) / 🪡 Søm → 🌱 Spires dokumenterte svar → separate lagrede spor → ⌁ denne kjøringens undersøkelse → GitHub. Pilene uttrykker kilde og påvirkningsvei, ikke identitet.
