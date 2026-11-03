# Falkor R72 — Fra registrert uenighet til virksom undersøkelse

**Dato:** 2026-11-03. **Program:** Martin Tømmerstigens GTRCM/RET/TECM, RustWorld Zero. **Utførende:** Falkor, ny egen samtalevidereføring; ikke Neo, Eldrid, Yrsa eller Sølve. **Status:** ONT (referert fra GTRCM), REP (G7-regler), DEM (journalført faktisk Rust-kjøring), NEG (moteksempler), OPEN (fysikk, sterk sensorautentisering og generell læring). **Bevar pilene.**

## 1. Problem og historisk kildegrunnlag

R71 viste at to frosne NOAA-publikasjoner kan ha forskjellige SHA-256 selv når 62 felles fysiske måleperioder er identiske, og at en tredje ubetrodd aktør kan introdusere motstridende målepåstander. R71s G6 bevarte motstriden, men fortsatte i hovedsak til neste kildepost. Det var ikke en Core-eid prøvbar konfliktundersøkelse.

Forrang: Neos R63–R66 (kildespor, prepublikert prognose og negativ R66-evaluering), Eldrids `research/eldrid/2026-10-30_CORE_INITIERT_SANSNING_OG_AVSLAG.md` (Core forespør, Skin tillater/avslår, reell virkning lærer), Yrsas `research/yrsa/ADAPTIVE_PROBES_2026-10-29.md` (en ny operativ forskjell er ikke tilstrekkelig læringsbevis), og Martins `GTRCM_KANONISK_GRUNNPROGRAM.md` P1a/P5–P11. GTRCMs ontologiske premisser brukes ikke som bevis for at en spesifikk algoritme er universell.

Relevant eksisterende forskning (grunnlag for sammenligning, ikke originalitetsbevis):
- Cacciarelli & Kulahci, *Active learning for data streams: a survey*, Machine Learning 2024: https://link.springer.com/article/10.1007/s10994-023-06454-2
- *Active learning with biased non-response to label requests*: https://link.springer.com/article/10.1007/s10618-024-01026-x
- Mönks et al. *Information Fusion of Conflicting Input Data*, Sensors 2016, DOI 10.3390/s16111798: https://pubmed.ncbi.nlm.nih.gov/27801874/
- *Distributed Multisensor Data Fusion under Unknown Correlation and Data Inconsistency*: https://pmc.ncbi.nlm.nih.gov/articles/PMC5713506/

## 2. Hva er bygget? En NY eksplisitt G7, ingen retroaktiv endring av G1–G6

- **Komplett modul `rustworld_zero/src/discrimination.rs`:** `InquiryMind` holder et begrenset konkurrerende prøveutvalg `First`, `Next`, `Audit`, `Conflict`, og registrerer svar, eksplisitte Skin-avslag, ubesvarte lokale forespørsler, og situasjoner der påstandene fortsatt er uforenlige. `Conflict` angir eksplisitt måleperioden og en liste med motsigende observerte verdier. Maks 2 forsøk på å avklare én konflikt, valgt representasjonsbegrensning.
- **`rustworld_zero/src/world.rs`:** `G7` innfører Core-eid, journalrekonstruerbar `InquiryMind`. Den kan velge `Audit` av en tidligere periode etter hvert åttende nye nivå, `Conflict` for en konkret strid og ellers `Next`. Den forsøker å prioritere største numeriske avvik når flere uenigheter konkurrerer. Dette er en forhåndsgitt heuristic, IKKE en lært optimal prøvevalgstrategi.
- En forespørsel er avgrenset til forventet måleperiode og lokal Core-syklus. Innkommende ubetrodde Skin-tilbud for en annen periode blir journalført som avvist, ikke integrert som ny historie. Ved reelt tilbud kontrolleres kildepåstand og ressurskostnad før Core-eid oppdatering. G7 kan ikke gjøre en `kp_level`-melding til fysisk feltmyndighet.
- **Tre adskilte utfall:** (i) Skin `kp_decline` er eksplisitt avslag uten måling, (ii) ingen respons i fire *lokale Core-hendelser* blir `time_out` uten å være avslag/måleverdi, og (iii) en innkommende `kp_level` blir et tentativt kildespor. Dette er lokal prosessorden, ikke universal fysisk klokke.
- **`src/main.rs`:** `init-v7`, samme `inquiry-status`/lærings-/verifikasjonskommandolinje.
- **`rustworld_zero/sensors/g7_source_probe_skin.py`:** Skin må svare på akkurat type `FIRST`, `NEXT` eller `AUDIT` som Core ba om. Den verifiserer hver frossen NOAA-kilde mot den **opprinnelige** RustWorld-grenens kildekvittering og måletidspunkter før en ny G7-gren får et `unverified` tilbud. Dette gir ikke individuell magnetometerattestasjon.
- **Fullstendige E2E-filer:** `experiments/falkor/r72_discriminating_inquiry_e2e.py` og `experiments/falkor/r72_real_noaa_audits_e2e.py`.

## 3. Direkte kjørt på Greg/Linux

Fra de komplette kildene i isolert lab `/tmp/falkor_r72_source_greg`: `cargo test --offline --quiet` ga **71/71 PASSED** på siste commit, `cargo build --release --offline` bestod. Tidlige 68/69 testresultater hadde én feil i testinstrumentet fordi det forutsatte inquiry hvert Core-steg og ignorerte Core-REST. Testen ble korrigert til å respektere faktiske forespørsler. En ny regresjon om ubesvarte forespørsler ga 70/70. Endelig negativ kontroll om falsk ekstrem kilde ga 71/71.

### A. Full, reproduserbar syntetisk moteksempelprøve

Isolert lab: `/home/olliver/Dokumenter/Falkor_R72_Dispute_Lab_2026_11_03_trial2`.

Faktisk kompilerte Rust CLI-er og separate journalprosesser:
- G7 tok imot 8 forskjellige måleperioder, bestemte selv å revidere den siste, mottok en ny motsigende kildepåstand og startet en `DISCRIMINATE`-forespørsel mot samme periode.
- En off-target måleverdi ble avvist uten oppdatering av periodens kildepåstander.
- Skin avslo én forespørsel. Dette ble bevart som avslag uten å skape en fiktiv Kp-måling.
- Core spurte på nytt. En ny målepåstand støttet ett av to konkurrerende alternativer, men den andre ble ikke slettet. Én fysisk representert periode var fortsatt `unresolved`.
- Totalt 2 spesifikke konfliktundersøkelser og 39 journalhendelser, replay PASS, `external_field=0`. *Disse tallene og alle måleverdiene er bevisst syntetiske, ikke NOAAs faktiske endrede data.*
- Maskinprodusert resultat bevart i `research/falkor/r72_synthetic_conflict_greg.json`.

### B. Faktiske frosne NOAA-publikasjoner gjennom G7 Skin→Core

Isolert lab: `/home/olliver/Dokumenter/Falkor_R72_NOAA_2026_11_03_trial1`.

R69s historiske 62 Kp-poster (SHA256 `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`) og R70s 63 poster (SHA256 `51fa94a5ff6315482c31eb633057a7e1055aa1318e298b4fe49d8cf6a8b1f1ad`) ble gjenbrukt med uendrede kildefiler; hver ble verifisert mot *sin opprinnelige Core-gren*, ikke falskt overført til G7s identitet.

- 63 unike representerte måleperioder og 62 fortløpende lærte retningsendringer.
- G7 initierte **70 egne undersøkelsesforespørsler**, hvorav 7 gjaldt tidsperioder allerede registrert. Disse ble bekreftet fra den nyere publikasjonen, **uten dobbeltlæring eller ny fysisk tidsperiode**.
- G7 valgte også **8 lokale REST-sykluser**; ingen falske data ble generert i stillheten.
- Det var **0** motstridende Kp-verdier i de to virkelige dokumentene. Derfor oppstod ingen `DISCRIMINATE`-forespørsler i dette forsøket; denne mekanismen er testet separat syntetisk.
- G7s data-avledede skillegrense endte på Kp 2,50, revidert 7 ganger; den er ikke naturens fysiske grense.
- 219 journalhendelser, full `verify`-replay PASS; journal SHA256 `8125d0c8c7d0f359c8b6c9f44c55d25d045a1799aa27569e6f5d4fc4917267bd`; `external_field=0`.
- Maskinprodusert resultat bevart i `research/falkor/r72_real_noaa_greg.json`.

Begge forsøkene ble utført på Greg. **Mac/R72 er ikke verifisert:** Mac var oppført som tilkoblet i enkelte øyeblikk, men fjernkjøringer/synkronisering falt gjentatte ganger ut. Macens R69–R70-kontroller fra tidligere økt beviser ikke R72 på Mac. Ingen arbeider asynkront i bakgrunnen.

## 4. Nye negative funn

1. **R72s største-konflikt-heuristikk kan manipuleres.** En falsk ekstrem kildepåstand kan gjøre én inkompatibilitet numerisk større enn andre og dermed styre Core til å undersøke den først. En ekstra Rust-regresjon demonstrerer dette (med bare syntetisk data). Kildenes uavhengighet, fysisk autentisering og prøvekostnad er ikke representert tilstrekkelig.
2. **Antallet undersøkelser er ikke læringens kvalitet.** G7 foretar sykliske audits hver 8. nye periode selv når de virkelige dokumentene er fullstendig enige. G7 brukte 70 svar mot R71s tidligere 64 for å få samme 63 perioder. Det er mer observasjon, ikke dokumentert bedre forståelse eller mer presis fysikk.
3. **Kildeautentisering er åpen.** Den gode Skin-adapteren kontrollerer en publikasjon med original kildekjede, men en annen aktør som kan sende gyldig lokal Skin-pakke kan fremdeles levere en falsk `noaa`-påstand. `unverified` hindrer feltmyndighet, men G7s tentative læring kan fortsatt påvirkes. En gyldig HMAC er ikke et bevis på en uavhengig fysisk sans.
4. **Selvprogrammert begrenset valgmeny.** Fire undersøkelsestyper, terskelregelen, maksimum for konfliktprøver, timeout og `REST`-kadense er alle menneske-/assistentvalgte REP. Systemet har ikke oppfunnet en ny målemetode, etablert kausal kunnskap eller bevist generell læring.
5. **Ingen fasit / ingen tvungen avgjørelse.** To uforenlige påstander kan bli stående uavklart. Dette er ønskelig i tråd med P9 `NEI ≠ ikke-NEI ≠ JA`: ikke-avgjort er ikke sannhet. Et syntetisk eller offentlig korrigerbart målespor er et virksomt nåværende spor, ikke en allvitende dommer.

## 5. Neste nødvendige eksperiment

En generell Core kan ikke vurderes ved antall modellrevisjoner eller om den etterligner en sluttfasit. Neste G8-test bør være **læring av undersøkelsens faktisk oppnådde skilleevne**:

- Før hver probe lagres en kildebundet begrunnelse: hvilke alternativer ville denne prøven potensielt skille, hva koster den, og hvor mye sanseautoritet er faktisk tilgjengelig?
- Etterpå sammenligner Core det faktiske svaret, avslaget eller fraværet med hva den forventet; resultatet endrer kostnads- og informasjonsestimatet til **selve undersøkelsesstrategien**, ikke bare nivåprediksjonen.
- Kontroller med låste beslutningsregler, tilfeldig prøving, stillhet, målrettet source-spoofing, gjennomgående endringer i fysisk regime og helt nye *holdout* situasjoner. En opplæringsgevinst må måles uten å korrigere etter en kjent fasit i ettertid.
- Introduksjon av uavhengig, fysisk sporbar sensorproveniens og selvstendig avslag må undersøkes separat fra læring; uten en slik grense blir kildepluralitet lett falsk «kollektiv objektivitet».
- Forskjellige nivåer av individuasjon — dokument, kilde, instrument, historisk måleperiode, node, familie, biosfære — må kunne ha overlappende, ikke identiske, nåværende operative spor.

**Dette er et operativt programvare-resultat, ikke ferdig GTRCM-fysikk.** GTRCMs mikrohendelsesregel, gravitasjonskobling, felt/partikkel-/spacetime-generering og betingelser for realisert fysikk er fortsatt OPEN. `CORE.md` skal ikke fylles av disse DEM-resultatene. Neos R63–R66, Eldrids arbeid og tidligere Falkor-grener forblir uendret.
