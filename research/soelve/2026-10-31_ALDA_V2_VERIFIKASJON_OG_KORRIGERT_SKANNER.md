# Sølve — Aldas siste v2: replikasjon, mikroinstrument og ny matematisk avgrensning
**31. oktober 2026 · REP, DER, DEM, NEG, OPEN. Ikke GEN av GTRCM.**

## Primærkilde og metode
Originalt vedlegg funnet i Martins ChatGPT-filbibliotek: `gtrcm_toolkit_v2.zip` (31.10.2026 20:00 UTC), SHA-256 `8dd928d265c555c538cb383e7396a30094fd9e2a098cef5c05c709776c258e4d`. Aldas egen siste tekst oppgir 15/3/2, 6 pass, 1 hoppet over; original kildetekst og tester inspisert direkte. Arkivets fire Python-kildefiler er kopiert byte-identisk til `research/soelve/alda_v2_original/` og til arbeidskataloger på Greg og Mac, uten å endre de tidligere prosjektene. README i arkivmappen gir hver SHA-256. Original `alda/kildekorrigerbarhet-2026-10-30` er beholdt urørt.

## Reproduksjon
- Lokal arbeidscontainer: `pytest -q` → `6 passed, 1 skipped`; original `operational_audit.py` → 15, 3, 2.
- Greg: `/home/olliver/Dokumenter/Alda_GTRCM_Toolkit_v2/` (originale fire filer, eksakt SHA), venv `/home/olliver/Dokumenter/GTRCM/.gtrcm-tools/bin/python`: `7 passed in 0.30s`.
- Mac: `/Users/martin/Documents/Alda_GTRCM_Toolkit_v2/` (originale fire filer, eksakt SHA), ny `.venv` med `pytest` og `hypothesis`: `7 passed in 26.71s`.
- Uavhengig Python-studie `soelve_independent_partition_audit.py` på begge maskiner: 27 deterministiske kart på tre tilstander × fem partisjoner = 135 kontroller, alle PASS; tilsvarende Bell(4), lukningskontroll og korteste probe PASS. Begge kopier hadde SHA-256 `d04b37f3fc8af12483274f74fe3f2d515aca9487433d232d16140efb8aabf72b`.

## Presisering av 15→3→2
De 15 partisjonene av fire merkede tilstander er Bell-tall B4. For syklusen `F=(1,2,3,0)` er eksakt tre partisjoner kongruenser:
- `(0,0,0,0)`: alle fire ekvivalente;
- `(0,1,0,1)`: paritet, to ekvivalensklasser;
- `(0,1,2,3)`: fire singletons.

Tillegget `reverse=(3,0,1,2)` gjør **ingen** forskjell: `reverse=F^3=F^-1`, så enhver partisjon lukket under F er også lukket under denne inverse operasjonen i et endelig, bijektivt regime. Reduksjonen fra tre til to kommer **bare** fra `swap_0_1=(1,0,2,3)`. For paritet gjelder 0~2, men swap(0)=1 og swap(2)=2 som er forskjellige klasser. Derfor brytes kongruensen. Syklus + nabo-transposisjon genererer symmetrigruppen S4, som ikke tillater noen ikke-trivielle invariant-ekvivalenser på disse fire punktene. Altså bare den universelle og den diskrete partisjonen.

Dette er en streng **betinget algebraisk** påstand om valgt finit modell. Ingen opprinnelig fysisk variasjon eller nytt ontisk relatum er generert fra P1a; ny tillatt påvirkning gjør en allerede representert forskjell tilgjengelig.

## Instrumentkontroll: Aldas scanner har to praktiske blinde flekker
Aldas `gtrcm_lab.py scan` på Greg `/home/olliver/Dokumenter/GTRCM` oppgav 6 112 «filer», 9 272 treff. Sortert etter filbane stammet **8 414 treff fra `gtrcm_env` og 808 fra `.gtrcm-tools`**, bare 50 fra toppnivåets faktiske GTRCM-kildefiler. Telleren gjelder skannede kodefiler inkl. vendorer, ikke antall egne forskningsfiler.

På Mac `/Users/martin/Teori` rapporterte originalen 1 311 skannede filer og 1 848 treff. `Lab23` kjører eksplisitt `U=np.tanh(U)`, `M=np.tanh(M)` etter hvert Euler-steg på linje 114–115, men originalskanneren flagget dem ikke (den flagget bare importert lattice på linje 26–28). Dette er en mulig fysisk/numerisk artefakt, ikke automatisk feil.

Sølve laget derfor en **separat** `experiments/soelve/soelve_scanner_review.py`, som utelukker `gtrcm_env`, `.gtrcm-tools`, `site-packages`, `dist-packages` og flagger `np/jnp/torch.tanh` til **gjennomgang**:
- Greg: **11** skannede kildefiler, **50** treff.
- Mac: **345** skannede kildefiler, **1 087** treff, inkl. Lab23 linje 114–115.

Slike heuristikker er verken tester av fysisk sannhet eller fullstendige programanalyser. Arkivets originalversjon er uendret; Sølves fil har eget navn.

## Skille mellom sensor, inngrep, relasjonering og subjekt
Et ekstra instrument kan (i) utvide tilgjengelig observasjonsalfabet, (ii) endre virkelig videreføring fordi målingen griper inn, eller (iii) foreslå en endring som CORE selv kan avslå. Disse kan ikke legges sammen som én «mer informasjon»-mekanisme.

I finit REP med fysisk tillatte handlinger A og observasjon o kan man definere `x ≡_A y` hvis for alle lovlige handlingsord w er `o(F_w(x))=o(F_w(y))`. Hvis A er faktisk en delmengde av B, med samme verden og tilgjengelighet, følger `≡_B ⊆ ≡_A` (mer mulig tilgang kan aldri gjøre to stater mer skjelnbare i motsatt retning). Men et inngrep som faktisk utføres kan endre tilstandene, og dynamisk avslag kan endre hvilke ord som er tillatt. Da er en fast katalog A ikke en komplett modell.

Dette er nær **kjent** aktiv automatalæring, kongruenser og moteksempelsøk (Angluin 1987; Isberner & Steffen 2014; nyere Active Automata Learning with Advice 2026). Bidraget her er en kildebevart GTRCM-integrasjon og konkret instrumentkorreksjon, ikke ny prioritet til kjent matematikk.

### Motprøve for RustWorld
Start med en Core som ikke kan skilje mellom to konsekvensprofiler. La en sanse-/påvirkningsmulighet tilbys via Skin, men hold adgangen endogent under Core; registrer (1) tilbud, (2) nekt eller samtykke, (3) faktisk fysisk anvendt påvirkning, (4) senere virksom respons og (5) kontrafaktiske kontroller med samme energi/ressurser. En sensor som bare gir dashboarddata er ikke automatisk en virksom del av organiseringens indre prosess. En nekt kan være en virksom reaksjon selv uten sensorutlevering. **Eksperimentet er ennå et design**, ikke RustWorld-integrasjon eller resultat om fenomenal erfaring.

**OPEN:** Kan systemet selv generere en ny fysisk undersøkelsestype uten at analytikeren på forhånd legger inn dens rette svar som mål eller konstruerer et endelig globalt Ω? Nei, verken Aldas v2 eller denne revisjonen har vist det.
