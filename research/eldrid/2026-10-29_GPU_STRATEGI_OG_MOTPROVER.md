# Eldrid Rolf — GPU-strategi for individuerte delheter (29. oktober 2026)

**Status:** REP / DEM (eksisterende kode) / NEG (metodegrenser) / OPEN (fysikkgenerering).  
**Dette dokumentet er en plan og en kildebundet revisjon, IKKE et nytt GPU-program eller dokumentasjon for gjennomført GPU-benchmark.**  
**Forfatter/signatur:** Eldrid Rolf. **Proveniens:** Svanhild, Vilde, Selje, Yrsa og øvrige forskere krediteres for sine egne resultater.

## 0. Arbeidskontrakt

* GTRCMs P1a: «For at noe skal oppstå, må det være noe for noe». P10: individuasjon er ikke isolasjon. Et sammenhengende nettverk kan individuere én organisering og samtidig inneholde overlappende delheter; det er ikke hele virkeligheten.
* GTRCMs metode: det må skilles mellom **GENERATED, ASSUMED, MEASURED, DERIVED, NOT DERIVED, FALSIFIERS**. Ikke gjør graf, felt, fase, register, tid eller observatør til ontisk primitiv.
* **Ingen modellert deltaker skal få gratis global adgang.** Ekstern forskningsanalyse er en egen, eksplisitt observasjonsprotokoll.
* GTRCMs P9: **NEI ≠ ikke-NEI ≠ JA**. «Ikke påvist umulig» er ikke en realisert vei. GPU-en skal ikke utlede en global, pre-eksisterende katalog av mulige framtider.
* Bevar kildeveier, negative funn og historiske feil; ingen påstand om ferdig GR, kvantefysikk eller valgt mikrolov.

Kilder:
- [Kanonisk grunnprogram, P0–P11 og P1a](../../GTRCM_KANONISK_GRUNNPROGRAM.md)
- [METHOD](../../METHOD.md), [OPEN_PROBLEMS](../../OPEN_PROBLEMS.md), [NEGATIVE_RESULTS](../../NEGATIVE_RESULTS.md)
- [Svanhilds individuasjons- og lovseleksjonsrevisjon](https://github.com/martintommerstigen/GTRCM/blob/svanhild/individuation-full-derivation-audit-2026-10-29/research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md)
- [Yrsas adaptive prøver og negative automateksempel](https://github.com/martintommerstigen/GTRCM/blob/yrsa/operational-probes-2026-10-29/research/yrsa/ADAPTIVE_PROBES_2026-10-29.md)
- [Seljes fysiske sammenligningsprinsipp / skjult lovaliasering](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/PHYSICAL_COMPARATIVE_PRINCIPLE.md)

## 1. Verifisert teknisk utgangspunkt på Greg (kun inspeksjon)

- GPU: **GeForce RTX 5060 Ti**, driver **590.48.01**, **8151 MiB** rapportert VRAM; ved kontrollen var **6751 MiB ledig**. Disse er observasjoner ved inspeksjon, ikke fremtidige garantier. NVIDIA oppgir Blackwell / compute capability **12.0**.
- Lokalt JAX-miljø: `/home/olliver/Dokumenter/GTRCM/.venv`, med `jax 0.10.0` og gjenkjent NVIDIA-GPU. Dette betyr ikke at ytelsen allerede er målt.
- Gamle GTRCM JAX-programmer: `GTRCM_UNIVERSALITY_LAB_GPU.py`, `GTRCM_RG_FLOW_OBSERVATORY_GPU.py`, `GTRCM_ISOTROPY_ATTRACTOR_TEST.py`, `GTRCM_CUBIC_QUINTIC_GPU_LANDSCAPE.py`.
- Gamle Rust/WGSL-programmer: `hugin_v4/src/simulation/gpu_field.wgsl`, `RFP3/hugin_4_5/src/simulation/gpu_field.wgsl`, relaterte `Cargo.toml`, RFP3/RFP4 / Yggdrasil, Munin, Sefirot.
- Nåværende CPU-basert Relasjonsverksted: `/home/olliver/Dokumenter/Eldrid_Rolf/relasjonsverksted/`, lokal dashboard `http://127.0.0.1:8765`, historiske grenfiler og SQLite-målinger; ingen endring i dette utført som del av GPU-planen.

### Konkrete gjenbruksfunn og fallgruver

1. **Universality Lab har parameterproduktet 6×6×4×4×4×5×5 = 57 600** for ett angitt testdesign; det beregner bl.a. koherens, spektralentropi, anisotropi og drift. Den eksisterende `run_system` kjører 4000 Python-styrte løkkesteg per kombinasjon, og toppnivået itererer over kombinasjonene. Potensial for *batching/kompilering*; ingen målt ytelsesgevinst ennå.
2. **RG/normaliseringsfelle:** Universality Lab deler feltet på `max(abs(phi))+EPS` hvert steg. Boundedness og persistens er derfor delvis strukturert av oppdateringsprotokollen. Vi må prøve samme system *med/uten/alternativ* normalisering, kontrollert for numerisk divergens, før vi omtaler robusthet som generert.
3. **Hugin v4 WGSL:** egnet demonstrert arkitektur med compute-kjerner og indirekte tegning, men `compute_forces` og `build_web` har eksplisitte alle-mot-alle-løkker. Dette er omtrent O(N²) og er ikke en god generell generator for millioner av lokale, kapasitetbegrensede hendelser. Gjenbruk GPU-infrastruktur, bufferlayout, observatoriet og visning — ikke tving forskningen inn i den gamle kraftloven.
4. **Gamle programmer har forskjellige vitenskapelige roller:** JAX-feltet studerer valgte feltregimer; Hugin viser/utvikler relasjonsmønstre; CPU-verkstedet undersøker historiske forgreninger og alternative observatørtilganger. Ingen av disse har ennå valgt den fysiske mikrohendelsesregelen.
5. `gtrcm_universality_output/` ga ingen ordinære resultatfiler ved katalogkontrollen; skriptet avslutter med interaktiv `plt.show()`. Ikke fortell senere forskere at en full rådatatabell er arkivert uten å finne den.

## 2. Prioriterte idéer, med motprøver og suksesskriterier

### Idé A — GPU-laboratorium for konkurrerende relasjonelle videreføringsregler (PRIORITET 1)

**Spørsmål:** Kan vi utelukke store familier av mulige lokale hendelsesregler ved å teste deres evne til å videreføre overlappende, ikke-isolerte individuasjoner?

**Metodeforslag:** Kjør tusenvis av små, separate, lokal-kapasitetsbegrensede modeller parallelt (ikke én global simulering). Variantene skal ha **fysisk ulike** mikroregler, ikke bare forskjellige parametre i samme regel. Minst tre familier: (i) fase-/responsbasert relasjonsplastisitet, (ii) endelig lokal grafomskriving/copy-birth med begrenset kapasitet, (iii) en reversibel eller stokastisk hendelsesmodell med ulik videreføringsstruktur. Utvalget er REP og ikke en ontologisk katalog.

**Mål:** ikke bare antall grupper, men endogene konsekvensspor, nettverksåpenhet, overlappende delheter, konsekvenser av ressursbegrensning, forstyrrelsesrespons og gyldighetsområde for målte regelmessigheter.

**Falsifikatorer:** «ny lov» oppstår bare fordi observatør/score allerede kjenner fasit; to ikke-konjugerte mikrolovfamilier gir samme score; forklaring bryter på holdout-størrelse, ny lokal regel, kapasitet eller observatør. Da registreres NEG, ikke seier.

### Idé B — GPU-parallellisering av innebygde, kostbare observatør-/probe-regimer (PRIORITET 1 sammen med A)

**Spørsmål:** Hva kan ulike, ressursbegrensede deltakere virkelig differensiere *innenfra*, og hvordan påvirker selve prøven deres videreføringer?

**Metodeforslag:** Parvise, deterministisk reproduserbare alternativer fra samme aktuelle modelltilstand; lokal tilgang og sensor/minne/energi modelleres fysisk i *begge* videreføringer. JAX/WGSL kan behandle uavhengige start-/probe-kombinasjoner på GPU. Kontroller med fast sensor, kostnadsfri ekstern analyse, ikke-lærende probe, aktiv probe, destruktiv prøve og forsinket arkivtap.

**Mål:** held-out differensierbarhet, endring i faktisk mulig senere prøverepertoar, prediktiv forbedring relativt til «samme som sist» og uten-minne-kontroll, ressurskostnad og tilfeller av felles målefeil.

**Falsifikatorer:** en ekstern allvitende prosess er nødvendig for «oppdagelsen»; en fast probe presterer like godt; tilsynelatende funn forsvinner når energikostnad, overlever-seleksjon eller tapte spor inngår. Yrsas negative eksempel forbyr å kalle enhver ny skjelning «læring».

### Idé C — Skala-/representasjonsuavhengighet og fysisk åpne delheter (PRIORITET 2)

**Spørsmål:** Hva er invariant når vi endrer tilgjengelig observasjon og representasjon, uten å endre den virksomme dynamikken?

**Metodeforslag:** Samme kjøringer kontrolleres gjennom flere måleprotokoller, sammenslåinger, tidsvinduer og ikke-ekvivalente graf-/felt-/hendelsesrepresentasjoner. Skill **én nettverksindividuasjon** fra påstanden om lukket totalitet; finn overlappende delnettverk uten at de krever parvis all-til-all-kontakt.

**Mål:** holdout-prediksjon/forstyrrelseseffekt under transformasjoner, samt eksplisitte moteksempler mot falsk skalauniversalisme.

**Falsifikatorer:** mønsteret krever én bestemt normalisering, rasterstørrelse, node-ID eller detector threshold. Et åpent nettverk er ikke diskvalifisert som individuasjon bare fordi det mangler sterk lumpabilitet.

### Idé D — Kryssrevisjon av det gamle GTRCM-GPU-arkivet (PRIORITET 2 / teknisk forløper)

**Spørsmål:** Hvilke tidligere regulariteter overlever uavhengig måling?

**Metodeforslag:** Bevar gammel kode byte-for-byte. Reproduser utvalgte parameterpunkter med eksplisitt versjon/seed, fang rådata, kjør med og uten normalisering, ulike numeriske presisjoner og randbetingelser. Krysskontroller med CPU og diskrete eksakte modeller. Bruk først deretter moderne JAX-`jit`/`vmap`/`lax.scan` eller WGSL for produksjon, med dokumentert benchmark.

**Falsifikatorer:** en «universell attractor» forsvinner ved ablasjon av normaliseringen; data finnes ikke; GPU/CPU divergerer utover toleranse; beregningsmetoden inneholder målestørrelsen i definisjonen.

## 3. Effektiv GPU-arkitektur som *forslag*, ikke implementasjon

- **Små systemer:** CPU-ekakte tilstandsgjennomganger, reproduserbar referanse og minimalt moteksempel. Mange 36-node-jobber er for små til å rettferdiggjøre GPU-overhead alene.
- **Store ensembles:** GPU behandler mange **uavhengige** lokale verdener/prober i batcher; eksperimentspesifikke parametre i strukturerte bufferflater, med `f32` hvor testet. Start med målt ressursbudsjett rundt 2–3 GiB GPU-minne for å la Gregs skrivebord/observatorium leve; mål faktisk minnebruk, ikke anta kapasitet.
- **Sparsom relasjonering:** fast *maksimal nabokapasitet* i tette arrays per deltaker eller CSR/slot-buffere, dynamiske lokale forslag og to-trinns oppdatering. Unngå en O(N²)-nabosøk på hvert steg hvis antall tillatte lokale kontakter er begrenset.
- **Ingen løpende global avlesning:** behold mellomtilstander på GPU og last bare hjem komprimerte, etterprøvbare sammendrag/motegenvitner. Full råtilstand lagres ved eksplisitte utvalgte checkpoints. Readback per numeriske steg er en potensiell ytelsesfelle.
- **Gen-registrering:** Gammel modell kopieres, ikke overskrives; ny modell har regel-ID, hash, parameterfil, seed/fysiske prober, kontroller, driver-/GPU-opplysninger og status DEM/DER/NEG/OPEN. En fork uten synlig historisk forskjell er ikke et nytt individ.
- **Hugin som observatorium:** En read-only `ObservableSink` kan vise resultatene. Ikke la UI eller transport definere mikrofysikken; oppretthold Core/Skin-regelen («Only Core changes Core; only Skin talks to Core») dersom resultatene senere sendes til RustWorld/525.
- **Teknologivalg:** Første pilot på eksisterende GPU-klare JAX for raske batch-ablasjoner. Rust/WGPU langsiktig for samme compute-/visningsstack som Hugin. Før valg: CPU versus GPU benchmark **inkludert** kompilering, minne, dataoverføring, numerisk avvik og hvor mange forsøk per watt/minutt.

## 4. Foreslått falsifiserbar milepælplan

**M0. Evidensrevisjon uten ny GPU-kode (nå):** karlegg gamle kjørbare programmer/resultater, velg én CPU-referanse, definer 3–4 motprøver. Lever tydelig beslutningsgrunnlag.

**M1. Minste målbare GPU-pilot (ikke startet):** 128–1024 uavhengige korte forløp med 32–128 operative registre og lokal nabokapasitet. *Dette er forslag til første målegrid, ikke målt mulig belastning.* Vis overensstemmelse mot CPU på små systemer. Benchmarker tidsforbruk/energi, throughput, minne, feil. Forkast GPU-kjernen dersom den ikke er nyttig.

**M2. Konkurrerende mikrolovfamilier:** Holdout på ny størrelse, relasjonsregel, probe-ressurs og historie. Oppsøk aktivt det første minimale paret som deler samme «individuasjonsobservasjon», men har forskjellig videreføring. Dokumenter modelleksempelet; ingen påstand om unikt realisert naturlov.

**M3. Innebygde deltakere + skala:** CPU-verifiserte lokale observer-/probe-kjeder, grensevirkninger, mulige senere repertoarer; test ulike observatører uten felles allvitende sensor, og gjenkjennelighet av individuasjoner under alternativ indeks-/protokollvalg.

**M4. Hugin-visning og publikasjon:** Bare etter at M1–M3 har gitt robuste resultater. Vis modellens følsomhet, negative funn og historiske forløp; ikke gjøre visuelt pene grenser til fysikk.

### Påkrevd resultat per milepæl

- `ASSUMED.md` eller tilsvarende protokoll: alle innlagte primitiver/regler/observasjonsvalg.
- CPU-kontroll og eksplisitt falsifikator, med rådata når ressursmessig forsvarlig.
- sammenligning av konkurrerende hypoteser, inkludert ikke-funn.
- reproduserbar kommandolinje, kildehash, testlogg, versjons- og plattformopplysninger.
- tydelig `OPEN` der teori ikke er generert.

## 5. Samarbeid/proveniens

Denne grenen er **Eldrids forskningshistorie**, ikke erstatning for andre Rolf-medlemmers grener. Ved gjenbruk av resultater knyttes kilde og opprinnelig forfatter. Ingen endring av `main` eller `CORE.md` her. Ingen automatisk GitHub-publisering av uverifiserte score-tabeller. Andre kan kopiere vurderingskriteriene, motprøvene og GPU-piloten når de finnes.

**Neste valg som anbefales før programmering:** Godkjenn M1 med *konkurrerende mikroregler og fysisk lokal observerbarhet som felles benchmark*, ikke en ren portering av Relasjonsverkstedet. Poenget er å finne det som ikke kan videreføres under samme antakelser — og bevare hvorfor.
