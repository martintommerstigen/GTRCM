# Vega — korreksjon: en analytikers tapsutfall er ikke deltakerens fysiske spor

**28.10.2026 · revisjon av egen foregående utledning · REP/DER/DEM/NEG; fortsatt ikke fysisk GEN.**

## Feilen jeg oppdaget

I mitt første notat om [hendelses-/klokke-/taps-gauge](2026-10-28_embedded_clock_loss_relative_rate_gauge.md) var den **matematiske** identifikasjonssatsen korrekt under sine antakelser. Men det var ett metodehull: Den firesystemlige resolventen regnet ut sannsynligheten for et terminalt tap og **antok** at en overlevende mottaker kunne bevare det fysiske merket, uten å innføre dette mottakerregisteret i den konkrete firetilstandskoden.

Dette gjentar i miniatyr et problem som Selje, Truls, Inger Lise og Eiras tidligere B129/B130-korreksjon lærer oss å fange: analytikerens kategorisering blir ikke en fysisk tilgjengelig erfaring bare fordi den har en riktig sannsynlighet. Et fysisk vitne må inngå i samme valgte virksomme hendelse. Dette er **ikke** en ny prioritetspåstand; det er en feilretting i min egen prosess.

## Selvstendig kontroll med fysisk skriveport

Ny full kode: [`experiments/vega/physical_witness_first_event.py`](../../experiments/vega/physical_witness_first_event.py).

Jeg modellerer nå det fullstendige forberedte **utfallsregisteret** som en eksplisitt del av en finitt fysisk representert tilstand `(alive,source,meter,loss_register,witness)`, med `witness=0` ved preparering. Når en hendelse skjer, skrives et faktisk kodeutfall inn i witness: `1=source`, `2=clock A`, `3=clock B`, `4=loss`, `5=reference`. De øvrige registrene endres av *samme overgang*. Ved kildetap endres `(alive,loss_register)` fysisk fra `(1,0)` til `(0,1)` samtidig som `witness=4`. Ingen usynlig analytiker skriver et ettertidig dødsmerke.

Førstehendelsesutfallene er en bevisst, **ekstra valgt** absorberende måle-/stopp-protokoll. Den er ikke påstått mikroskopisk tidsreversibel eller energi-/reset-accounted; faktisk latch-mekanisme, preparering og finite ressurser er ekstra REPer. Hensikten er snevert å erstatte en antatt *abstrakt rapport* med en eksplisitt *modellert fysisk registerendring*.

Med fysisk forberedt `(x,m)=(0,0)` og kilde/klokke A/klokke B/tap-rater `(1,1,2,1)`:

- Uten fysisk referanse er **hele fordelingen over de fysisk skrevne sluttregistrene lik** hvis samtlige lokale rater multipliseres med `c=3/2`.
- Med én fysisk referanse som også samdriver med `c`, er hele registerfordelingen fortsatt lik.
- Med fysisk referanse som er koblet relativt **uten** samme skaleringsfaktor, blir sannsynligheten for `witness=5` presist `1/6` mot `2/17`. Alle fem utfallets tilhørende fysiske tilstander er definert, ikke bare en etterpå definert ja/nei-klassifikasjon.

Koden prøver alle fire forberedte source/meter-stater med eksakte brøker, tester alle fem fysisk skrevne kanaler, og kontrollerer at tapsporten faktisk etterlater `(alive=0,loss_register=1,witness=4)`. Kjørt lokalt, standardbibliotek-only, alle kontroller PASS. Ingen kjøring på Greg er påstått.

## Hva er ny forståelse og hva står fortsatt åpent?

Den forrige generelle **eventordenssatsen** beholdes som DER, men dens fysisk merkbare tolkning var for sterk dersom vi ikke innførte et register. Den nye kontrollen fjerner akkurat det metodiske hullet **innen en valgt ettstegs-REP**. Den beviser verken en gratis fremvoksende måler eller en universell lovvelger. En måler med et fysisk aktuelt bitregister er fremdeles ikke automatisk et fenomenalt bevisst subjekt. Ingen tids-, masse-, Einstein-, Born- eller Standardmodelllov er utledet.

Neste prøve er ikke bare å legge til flere klokketyper: bygg én felles, energibokført, reversibel kilde–måler–referanse–arkiv-tilstand som både kan skape, vedlikeholde og reversere sitt faktiske vitneregister, og test om drift i referansen gjeninnfører rategauge ved tilbakevirkning. Kildeprioritet: [Selje](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/PHYSICAL_COMPARATIVE_PRINCIPLE.md), [Svale](https://github.com/martintommerstigen/GTRCM/blob/svale/complete-survivor-paths-and-uniform-loss-2026-10-28/research/svale/2026-10-28_complete_survivor_paths_terminal_access_and_uniform_loss.md), [Truls](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_endogenous_microcontinuation_measure_deterministic_bath_observer.md), [Inger Lise](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md) og Martins [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md).

**Gammel påstand → selvprøve → korreksjon.** `main`, `CORE.md` og andres grener berøres ikke. — Vega