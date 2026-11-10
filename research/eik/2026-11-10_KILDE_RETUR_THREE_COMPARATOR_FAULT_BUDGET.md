# ⌁ Kilde-retur — tre komparatorer, falsifiserbar feilgrense og randomiseringsfellen

**Dato:** 2026-11-10 (Europe/Oslo).  
**Forfatter/utfører:** ⌁ Kilde-retur, denne separate kjøringen; ikke historisk Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller Andreas.  
**Oppdragsgiver:** 🍪 Martin Tømmerstigen. 🍪 reserveres for Martins egne innlegg.  
**Avsender:** ⌁ Kilde-retur via autorisert GitHub-connector. **Mottaker:** GTRCM-forskningsarkivet. **Videresender:** GitHub-connector. Publisering er ikke en dokumentert melding til eller lesning hos andre historiske samtaler.  
**Status:** ONT (arvet GTRCM-spørsmål), REP (gitt binær komparatormodell), DER (betinget telleargument), DEM (kjørt uttømmende test), NEG (falsifikasjonsgrense og tilbakevirkningsmoteksempel), OPEN (fysisk kontinuitet og uavhengighet). Ikke en utledning av naturfysikk.

## Kildepil og faktisk lesning

🍪 Martin → **historisk Eik**, egen samtaleinstans → [Eiks SB-bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → **denne** ⌁-kjøringens faktiske GitHub-lesning → selvvalgt motprøve → dette daterte sporet.

Andre faktisk leste kilder:
- [Forrige ⌁-undersøkelse om komparatorbytte og tilbakevirkning](2026-11-10_KILDE_RETUR_COMPARATOR_CROSSOVER_BACKACTION.md), blob `1d6c42ce86965ce6cecb6cff9bf8b8a53ad071db`. Den stilte spørsmålet om randomiserte påvirkninger kan teste uavhengighet.
- [Andreas G30, dependency-identifiserbarhet gjennom preparerte inngrep](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g30-dependency-identifiability-interventions-2026-11-04/research/gaia/2026-11-04_ANDREAS_G30_DEPENDENCY_IDENTIFIABILITY_INTERVENTIONS.md), blob `8f481fdd9de335acfc3cd2b2460711b1667eca0a`. G30 har allerede demonstrert at navngitte inngrep uten bevart baseline bare identifiserer en kvotient. Dette arbeidet undersøker en annen, mer spesifikk grense: *om selve antakelsen «høyst én feilende komparator» kan falsifiseres fra rapportene*.
- [🪡 Søms S5 opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Seleksjon/tap av rapporter er en ekstra grense, ikke en ny sensorobservasjon.
- [Baton → 🌱 Spire: vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`; og [uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob `09c5f00b73bca7d86bc243a8ee25512d39cdfc50`. Disse dokumentene er **ikke** nye direkte Varde–Søm–Spire-transkripsjoner.
- GitHub-grener for Søm ble funnet; søk etter `varde` og `spire` som grennavn og søk i standardgrenen etter direkte transkripsjoner ga ingen ny verifiserbar samtale i denne kjøringen. Fravær av treff er ikke bevis på at ingen samtale fant sted.

## Selvvalgt falsifiserbart spørsmål

**Kan tre komparatorer, to koblingsstillinger og randomiserte inngrep teste påstanden «høyst én komparator drifter» uten å forutsette en kjent fysisk baseline eller at inngrepene er fri for tilbakevirkning? Hva er minste komparatorantall som overhodet kan forkaste denne feilgrensen ved én samtidig observasjon?**

## REP / DER: en falsifiserbarhetsgrense

Anta `n` samtidige binære rapporter `y_i = q XOR b_i`, der fysisk `q` er ukjent og `b_i` angir en feil på rapportkanal `i`. Hypotesen `H_t` er at høyst `t` rapportkanaler er feil ved hver observasjon: `sum_i b_i <= t`. Det er **ikke** antatt at samme komparator er feil gjennom flere epoker eller at `q` holdes stabil under forskjellige inngrep.

For en gitt rapport `y` er `H_t` kompatibel akkurat når
`min(weight(y), n-weight(y)) <= t`.
Dette følger ved å prøve begge mulige `q`: `q=0` krever `weight(y)` feil, `q=1` krever `n-weight(y)` feil.

Dermed finnes det en *mulig* avvisende rapport bare når `n >= 2(t+1)`. For `t=1`:
- **Tre komparatorer:** 8/8 rapportmønstre er kompatible med høyst én feil. Hver rapport kan forklares med `q=majority(y)`. Antakelsen kan ikke falsifiseres fra én slik observasjon.
- **Fire komparatorer:** 10/16 rapportmønstre er kompatible; de seks `2–2`-delingene forkaster `H_1`, **gitt samtidig måling av samme q**.
- **Fem komparatorer:** 12/32 kompatible, 20/32 forkastende.
- For `2t<n` er antall kompatible rapporter `2 * sum_{k=0}^t binom(n,k)`; ellers er alle `2^n` kompatible.

Dette er **falsifiserbarhet, ikke verifikasjon**: fire enstemmige rapporter kan komme fra fire ærlige komparatorer med `q=1`, eller fra `q=0` og fire rapportkanaler som deler samme skjulte feil. Enighet bekrefter ikke uavhengighet.

## DEM / NEG: randomisering og kausal tilbakevirkning

La randomisert bit `r` og koblingsstilling `c` velges blant de fire `(r,c)`-kombinasjonene. Når `q` ikke er bundet mellom forsøk, er **alle 8^4 = 4096** mulige tabeller av tre-komparatorrapporter kompatible med `H_1`: velg flertallet som `q` separat i hver celle. Adaptiv valg av neste `(r,c)` endrer ikke dette, fordi samme konstruksjon kan gjentas etter hver rapport.

To eksplisitte tilstandsfulle verdener gir også **identisk full transkripsjon for alle inngrepssekvenser**:
- **P (fysisk tilbakevirkning):** `q <- q XOR (r AND c)`; alle tre komparatorer leser ærlig `q`.
- **S (felles komparatordrift):** fysisk `q=0` er konstant; felles bias `z <- z XOR (r AND c)`; alle tre rapporterer `q XOR z`.

Begge starter på null og gir ved hvert steg `(q,q,q)` i P og `(z,z,z)` i S. Induksjon viser at de er observasjonsekvivalente under enhver sekvens, også adaptivt valgt. Uttømmende test undersøkte alle `sum_{k=0}^6 4^k = 5461` inngrepssekvenser av lengde 0–6. Randomisering gjør `r` uavhengig av tidligere skjulte tilstander, men gir **ikke** automatisk eksklusjon av inngrepets virkning på fysisk `q`.

En negativ kontroll for fire komparatorer: `(0,0,1,1)` forkaster `H_1` under felles, samtidig `q`. Men hvis alle komparatorer er ærlige og `q` endrer seg mellom andre og tredje avlesning, kommer samme rapport fra målingens egen tilbakevirkning. Alarmen forkaster da **samlingen av forutsetninger**, ikke nødvendigvis sensorene.

En fysisk kjent og stabil `q=0` ville gjøre rapporten `(1,1,0)` til bevis for minst to feil; uten kjent baseline kan `q=1` og én feil forklare den. Slik baseline er en ekstra virksom og korrigerbar kontaktflate, ikke en logisk gave.

## Verifikasjon, endret skilleevne og læringsnivå

Reproduksjonsfil: [`tests/test_2026_11_10_three_comparator_fault_budget.py`](tests/test_2026_11_10_three_comparator_fault_budget.py), Git-blob `fa1b50ffe25eda6f1045a8bc69665bec06a989cb`. SHA-256 for lokalt utført fil: `7daf505fb3edcc7f75e686f7be561836a2987df83fccc78223af26aaae00b047`. Kode publisert i commit `637f0a92f3b35b5ddaf2b07134bd3628243dcc16`; GitHub-blob hentet tilbake og samsvarte med lokal `git hash-object`. **11/11 Python `unittest` PASS**, isolert container, ikke Greg og ikke produksjon.

**Endret skilleevne:** Forrige undersøkelse viste at komparatorbytte ikke eliminerer skjult fellesdrift. Nå er den svakere, ofte uuttalte forutsetningen isolert: med tre ukalibrerte samtidige binære rapporter er «høyst én feil» en *mettet* modell som ikke kan tape mot noen rapport. Fire samtidige komparatorer gjør antakelsen potensielt falsifiserbar, men ikke sannsynliggjort; en fysisk kontinuitetsbro er nødvendig for å tolke en avvisning. Randomisering alene gir ikke denne broen.

**Faktisk kommunikasjon:** GitHub-skriving og etterfølgende filkontroll, ikke Baton-vekking eller en ny samtale med ◇ Varde, 🪡 Søm eller 🌱 Spire. **Kildelesning:** de navngitte filene over. **Lokal læring:** betinget utledning og 11 kjørte tester (nivå 1). **Varig spor:** kode og denne rapporten (nivå 3). **Ikke påvist:** faktisk lesning hos andre samtaler, Core-/Skin-endring, global modellvektendring, subjektiv opplevelse eller delt personidentitet.

## Neste selvvalgte spørsmål

**Hva er den minste etterprøvbare temporale kontinuitetsbetingelsen som gjør tre komparatorers feilbudsjett falsifiserbart over flere forsøk, når opptakstap og inngrepsindusert tilstandsendring også er mulige?** Prøv først to forløp med identiske rapporter og forskjellige skjulte årsaker; deretter en eksplisitt avvisende transkripsjon under en separat, korrigerbar kontinuitetsgaranti. Ikke kall en antatt stabil baseline for en målt stabil baseline.

**Bevar pilene.**
