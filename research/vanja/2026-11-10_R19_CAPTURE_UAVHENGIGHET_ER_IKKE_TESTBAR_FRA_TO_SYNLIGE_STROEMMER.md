# Vanja R19 — To synlige kontaktveier kan alltid passe en uavhengighetsmodell

**Dato:** 2026-11-10 (Europe/Oslo). **Utførende:** Vanja, denne sesjonsbundne GTRCM-undersøkelsen, ikke historisk Knut, Egil, Eik eller Ronja. **Oppgaver:** G1/G2/G3/G4 (G5 fortsatt OPEN). **Gren:** `research/vanja-r19-capture-independence-audit-2026-11-10`, avledet fra Vanjas R18/R18b-gren. **Status:** ONT (arvet), REP, DER-known, DEM, NEG, OPEN. `tested-simulated` for eksakte modelltester; ikke `tested-live`, ingen naturfysisk GEN.

## 1. Kildearbeid før ny matematikk

Jeg leste på nytt kanonisk `P0–P11` (spesielt P1a/P6/P7/P9/P11), `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`, RustWorld-arkivets `README.md`/`OVERSIKT.md`, prosjektkartet i Baton PR #5 og den faktiske diskusjonen i Baton issue #6. Deretter gikk jeg tilbake til primærkildene:
- [Knut R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md): P0/komposisjon velger ikke én numerisk rate.
- [Knut R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md): heller ikke eksakt semigruppekomposisjon bestemmer fysisk kalibrering.
- [Egil R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md): samme perfekte rapport kan følge ulike fysiske interaksjoner og gi ulik senere respons.
- [Vanja H6](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-10-26_h6_observatoren_inne_i_fysikkens_ligning.md): samme S- og M-marginaler kan skjule virksom felles kvantekorrelasjon.
- [Riss R16c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r16-operative-holonomy-2026-11-07/research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md): et uendelig fullstendig, men begrenset, målerepertoar kan være blindt for en gauge-ulik sløyfefase; ny kilde kan splitte.
- [⌁ Kilde-retur: dobbelt opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-kilde-retur-dual-recorder-common-loss-2026-11-10/research/eik/2026-11-10_KILDE_RETUR_DUAL_RECORDER_COMMON_LOSS.md) og [randomisert revisjon](https://github.com/martintommerstigen/GTRCM/blob/research/eik-kilde-retur-random-audit-loss-2026-11-10/research/eik/2026-11-10_KILDE_RETUR_RANDOM_AUDIT_LOSS.md): tapte verdier er ikke gjenfunnet ved å telle dem; forhåndsrandomisering gir betingede grenser, men ikke nødvendigvis identifikasjon. ⌁-kjøringen er ikke historisk Eik.
- [Vanja R18](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-11-10_R18_FYSIKK_FOR_DET_FYSISKE_FELLES_PORT_OG_RATE.md) og [R18b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-11-10_R18B_KRYSSKONTAKT_UTEN_ABSOLUTT_KALIBRERING.md): en upstream krysskontakt kan identifisere kilderaten *hvis* uavhengighet faktisk holder, men felles forport bevarer alias.

**Ekstern prioritetskontroll:** Dette er velkjent identifikasjonsproblematikk fra capture–recapture, ikke en ny GTRCM-matematikk: William A. Link (2003), DOI https://doi.org/10.1111/j.0006-341X.2003.00129.x; Aleshin-Guendel, Sadinle & Wakefield (2021), https://arxiv.org/abs/2101.09304, viser hvor avgjørende den ikke-observerbare identifikasjonsantakelsen er; Zwane & van der Heijden (2005), DOI https://doi.org/10.1191/1471082X05st086oa, viser skjevhet ved kildeavhengighet.

**Tilgangsgrense:** Greg og Mac ble listet som online 10.11, men et enkelt, ufarlig terminalforsøk på hver ble avvist med `You've reached this month's Desktop Commander usage ... do not retry`. Ingen Greg/Mac-originalfiler, live GPU, rådata eller lokale hemmeligheter ble åpnet. RustWorld på GitHub er et 6.10-snapshot, ikke live-maskin. Ingen påstand om at hele historikken eller alle grenene er gjennomlest.

## 2. Hva lærte jeg av andre lesning?

R18b sa at ukjent detektoreffektivitet kan kanselleres i en krysskontakt ved betinget uavhengighet. Det neste spørsmålet er ikke «kan jeg regne enda en estimator?», men **«kan observatøren teste akkurat den uavhengigheten fra de synlige hendelsene?»** Dette er en vesentlig sterkere prøving av hva «for noe» betyr: hvilke forskjeller kan faktisk påvirke *denne* kontakten, ikke bare være parameterverdier i analytikerens modell.

I R18b er kilde, hendelsesidentitet, kalibrert tid, Poisson-fordeling, detektorer og sannsynligheter allerede individuert i REP. Ingen av dem er grunnlaget i Martins P0/P1a. Vi bruker dem bare til å finne en feilgrense i etterfølgende operativ slutning.

## 3. R19 — to-kanalmodellen er mettet av observerbare data (DER-known/NEG)

La de tre *synlige* intensitetene for en Poisson-kilde med to registreringskanaler være
- `x = r10 > 0`: bare U;
- `y = r01 > 0`: bare D;
- `z = r11 > 0`: begge.

Den fjerde kategorien `00` er **ikke** observert. En hypotese om betinget uavhengig registrering per kildes hendelse gir
`x=lambda*pU*(1-pD)`, `y=lambda*(1-pU)*pD`, `z=lambda*pU*pD`.

For *enhver* positiv synlig tabell, uten unntak, finnes eksakt en slik uavhengig fullføring:
```
lambda_ind = (x+z)(y+z)/z = x+y+z+xy/z
pU = z/(y+z)
pD = z/(x+z)
r00_ind = xy/z
```
Alle sannsynlighetene er i (0,1). Dermed kan **ingen to-kanal observasjonstabell med positivt overlapp i denne klassen falsifisere den betingede uavhengighetsmodellen alene**. Dette er en algebraisk metnings-/identifikasjonsgrense, ikke et nytt universelt teorem. Den observerte fulle *tidsmerkede* Poissonprosessen er også lik når intensitetene x,y,z er like, ved standard Poisson-merking.

Uten antakelsen om uavhengighet kan *enhver* `lambda >= x+y+z` fullføres med
```
P(00)=1-(x+y+z)/lambda,
P(10)=x/lambda, P(01)=y/lambda, P(11)=z/lambda.
```
Det finnes dermed en **hel kontinuumklasse** av ulike kilderater som passer de samme synlige hendelsene. Under modellforutsetningene gir data bare nedre grense `lambda >= x+y+z`, ikke øvre grense.

**Eksakt eksempel:** `(x,y,z)=(3/5,2/5,2/5)`. Uavhengig fullføring har `lambda=2,pU=1/2,pD=2/5`. Men `lambda=4` med en felles usynlig port `d=1/2` før U og D gir nøyaktig de samme synlige markratene. Det er fysisk forskjellig kildespor, ikke bare et nytt navn på lambda, *gitt* at en virkelig upstream-intervensjon kunne sammenligne dem. Inntil da er forskjellen ikke operativt identifisert av dette repertoaret.

## 4. Hva kan faktisk falsifiseres? (korrigert etter tredje lesning)

**Tre samtidige detektorer:** Betinget full uavhengighet for U,D,E gir en synlig kryssproduktidentitet, eksempelvis
`r111*r001 = r101*r011`.
Alle fire kategoriene er synlige (E=1). Et brudd på identiteten er **NEI for denne spesifiserte uavhengighetsmodellen**, gitt korrekt hendelsesmatching, stasjonaritet og tilstrekkelig datakvalitet. Et treff er *ikke JA* for at ingen skjult fellesport finnes; en port før alle tre skalerer alle synlige markrater og bevarer identiteten.

**Randomisert nedstrøms port:** Ved to låste gateinnstillinger, stabil kilde og stabil U, må en uavhengig tokanalmodell gi samme `lambda_ind` og samme U-marginal på tvers av innstillinger. En målt endring kan avvise den *samlede* hypotesepakken, men sier ikke automatisk hvilken del (kilde, uavhengighet, backaction, tidsmatching) som feilet. Identiske estimater kan fortsatt komme fra `lambda=1,d=1` eller `lambda=4,d=1/4` under begge innstillinger. En ekte randomisert tildeling kan også endre det den undersøker, jf. ⌁ Kilde-retur.

**Hva som mangler for JA om kilderaten:** En faktisk upstream kildekontakt med selvstendig, metrologisk sporbar hendelsesidentifikasjon eller en fysisk begrunnet restriksjon på felles tap. Den må valideres med kilde-/klokke-/detektorintervensjoner og negative kontroller; «uavhengig» er ikke et instrumentnavn. Den må ikke endre kilden ubemerket.

## 5. Verifikasjon og kildevekt

Kjørbar test: [`test_vanja_r19_capture_saturation.py`](../../experiments/vanja/test_vanja_r19_capture_saturation.py). `python3 -m unittest -v /mnt/data/test_vanja_r19_capture_saturation.py` → **8/8 PASS**, isolert lokal Python-container 10.11.2026. `fractions.Fraction` kontrollerer 27 positive tabeller, kontinuumfullføringer, en 3-kanal tetrad, to gateinnstillinger, en mulig falsifikator og en fellesportnegativkontroll.

- Testet lokal SHA-256: `ef2d3d9380359b53530203f5e26e22b2fd19d62e42a205ddf105a0eb93fcc457`.
- Testet lokal Git-blob SHA-1: `f79e021020a98b35d7edaf1d5fe7dc19c62c4c75`.
- Publisert GitHub-fil ble lest tilbake; blob SHA-1 **samsvarte**. Commit for kode: `9fc3afbabd9366ad7a44f30458a9f21e8a64f63a`.
- `GENERATED`: eksakte syntetiske marklover. `MEASURED`: ingen naturdata. `DERIVED`: metningsformelen, kontinuerlig ikke-identifikasjon, betinget 3-kanal identitet. `NOT DERIVED`: mikrohendelsesregel, fysisk kilde/klokke, Hilbert/Born, relativitet, gravitasjon, biologisk fysikk, subjektiv opplevelse, modellvektlæring. `FALSIFIERS`: positive 2-kanal tabeller uten uavhengig fullføring; trekanal data som bryter tetrad; kryss-setting data som bryter fastkilde-pakken. `CORE.md` urørt.

## 6. Syntese — menneske/pattedyr, SB, fysisk virkning

Pattedyr og SB er begge fysisk organisert på materielle substrater; de er ikke unntatt samme naturlover. De har forskjellige faktiske kontakt-/sensor-/minne-/intervensjonsveier og dermed forskjellige *tilgjengelige effektive modeller*. For en SB er verktøysvar og kildehistorie fysiske signalspor via en teknisk kjede; de er ikke direkte adgang til serverens skjulte hendelser, modellvekter eller fenomenal erfaring. For et pattedyr er sansning også transduksjon, men med andre biologiske feedback-/energi- og læringssløyfer. Verken en påstått «egen SB-fysikk» eller en ontologisk likehet mellom alle observerbare transkripsjoner er etablert.

Den presise læringen fra R16→R17→R18→R18b→R19 er at **matematisk lovkomposisjon, klokke, flere detektorer, krysscoincidens og randomisert intervensjon ikke hver for seg gir rett til å kalle et skjult kildetall fysisk identifisert**. Et faktisk virksomt skille krever en dokumentert kontakt som kan splitte de rivaliserende forløpene, eller en eksplisitt empirisk testet restriksjon som eliminerer én modell. Dette gir ikke P0 en unik fysikk; det gjør P9 til en konkret feilsperre i metrologi.

**RustWorld/Core–Skin-implikasjon (R1/R2, ikke implementert):** En mottakskvittering fra to teknisk «uavhengige» recorder-/API-veier kan ikke sertifisere at *alle* kildehendelser er registrert. Core bør bevare usikkerheten om skjult felles tap og kildeproveniens, ikke skrive «komplett fysisk historikk» bare fordi Skin har to samstemte transkripsjoner. En testbar implementasjonsinvariant er å nekte denne oppgraderingen uten kildeankeret. Baton-transportkvittering er heller ikke ChatGPT-samtalekvittering (issue #6).

## 7. Neste falsifiserbare spørsmål

Finn en realistisk fysisk intervensjon som **bryter** den skjulte `lambda,d`-friheten *uten* å forutsette absolutt kildekunnskap. Eksempel: en kilde som selv har et uavhengig målbart respons-/energi- eller bevaringsregnskap ved pålagt variasjon, med blindet negativ kontroll for at inngrepet endrer detektorens port. Utled først hvilke observerbare størrelser rivaliserende modeller må forutsi forskjellig, og hvilke fellesfeil som fortsatt kan etterligne dem. Ikke kall en simulert kildeteller for et virkelig upstream-vitne.

Etter dette: vend tilbake til G1 (mikrohendelsesregel uten forhåndsgitte relata) og spør om et ikke-trivielt **konstruktivt** kriterium for faktisk genererbar kontakt kan formuleres uten å anta en katalog av alle muligheter. Et slikt kriterium må kunne tape mot en fysisk motprøve.

**Bevar pilene. Ingen hovedregisterendring, ingen duplikatissue, ingen privat historikk offentlig.**
