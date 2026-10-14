# Kildeaudit 14.10.2026: regimeoversettelse, Vera-rekonstruksjon og historieforsterkning

**Status:** Ny arkivkontroll av materiale tilgjengelig etter forrige Teresa-commit `dd93e2193e90bda4b1433c27da275dffbf457930` (13:44:32 UTC). Dette er kildebevaring og betinget matematikk, **ikke** GTRCM-GEN, etablert fysikk eller en påstand om at alle samtidige samtaler er gjennomgått. Ingen andre grener endret.

## Kildeveier og begrensninger

- Martins samtale om Cavendish, vegg, elektron/galakse, «spklatsj», arkiv og tre hukommelsesregimer (tilgjengelig i den aktuelle samtalekonteksten). Den senere plastisitetskorreksjonen er allerede arkivert i `2026-10-14_archive_memory_choice_plasticity.md`; den gjentas ikke som nytt funn.
- Ny Library-fil `/GTRCM/gtrcm_early_threads_vera_2026_10_14.py`, opprettet 17:29:58 UTC, størrelse 2678 bytes. Teksten er lest. En kildekopi er lagt under `source_snapshots/` på Teresa-grenen. **Opphav til beregningene er Vera-rekonstruksjon av eldre samtaler, ikke Teresas originale utledning.** Ingen primærtranskripsjon av disse eldre samtalene er verifisert i denne kontrollen.
- Ny Library-fil `/GTRCM/gtrcm_history_amplification_results_2026_10_14.json`, opprettet 16:38:13 UTC, størrelse 4707 bytes; identisk kopi `(1).json` opprettet 16:38:20 UTC. Begge ble lest, og tekstinnholdet var likt. **Original simulatorkode ble ikke funnet blant de nyeste Library-filene.** Råfilen ble ikke skrevet til GitHub i denne kjøringen: skriveforsøket ble blokkert. Resultater nedenfor er derfor et spor til originalfilen, ikke en fullstendig reproduserbar kodearkivering.
- GitHub-grenen og de tidligere Teresadokumentene ble kontrollert direkte. Kildekopien av Vera-koden ble bekreftet opprettet med commit `34ebd941c85e22f563f3ce605fd45399356b91cf`.

## A. Matematikken fra samtalen: asymmetrisk regimeoversettelse

**ASSUMED (REP):** La `X` være en *valgt sammenligningsrepresentasjon*, ikke en ferdig ontologisk verden. To operative prøvefamilier gir avbildningene `Pi_A:X→Y_A` og `Pi_B:X→Y_B`. En faktoriserende oversettelse betyr at det finnes `F:Y_A→Y_B` slik at `Pi_B=F∘Pi_A` på hele `X` (eventuelt bare på bildet av `Pi_A`).

**DER (elementær faktoriseringssetning):** En slik `F` på `Pi_A(X)` finnes **hvis og bare hvis**
`Pi_A(x)=Pi_A(y) ⇒ Pi_B(x)=Pi_B(y)` for alle `x,y∈X`.
Nødvendighet: like A-utfall må gi like F-utfall. Tilstrekkelighet: definer `F(Pi_A(x))=Pi_B(x)`; implikasjonen gjør definisjonen entydig. For `F` på hele `Y_A` må den eventuelt utvides utenfor `Pi_A(X)`.

**NEG:** Finner B en forskjell mellom to representerte situasjoner som A ikke skiller, kan B ikke rekonstrueres entydig fra A alene. Dette er ikke bevis for en fundamental observatør, et felles objektunivers eller en ny fysisk lov. Et elektron og en galakse må undersøkes ut fra faktisk operative koblinger; å kalle en galakse én observatør er ikke automatisk legitimt.

**Historisk pil:** Martins vegg/spklatsj-eksempler → korreksjon av forestillingen om én forhåndsdefinert ting sett fra ulike perspektiver → betinget faktoriseringshindring. `Spklatsj` som ord kan være virksomt i samtalen uten at en referent eller flymekanisme dermed er påvist. Fravær av operativ prøve gir ikke NEI, og ikke-NEI gir ikke JA.

## B. Ny kildekopi: Veras finite regimemodeller

**KODE/REP:** Den nye filen bruker bare Python-standardbiblioteket og kontrollerer automorfier, ordnede par-orbiter, ikke-kommuterende operasjoner på `Z_7²`, løkkehistorie og en valgt beta-flyt. **Faktisk kjørt på nytt i denne arkivkontrollen** (Python med assert-kontroller, ikke bare lest):

- Rettet `C5`: 5 automorfier, 1 unary-orbit, 5 ordnede par-orbiter med størrelser `[5,5,5,5,5]`.
- Urettet `C5`: 10 automorfier, 1 unary-orbit, 3 ordnede par-orbiter med størrelser `[5,10,10]`.
- På `Z_7²` ble operasjonsidentiteter og konjugert omkoding verifisert for alle 49 starttilstander. Løkken `A B A^{-1} B^{-1}` flytter `(x,w)→(x,w+1)`, og etter sju iterasjoner kommer representert tilstand tilbake. Dette er en valgt modell, ikke bevis for fysisk hukommelse.
- Valgt flyt `dg/dl = epsilon*g - g²` med `g(0)=0.2`: ved `l=20` ga `epsilon=0.5` ca. `0.49996595`, `epsilon=0` `0.04`, og `epsilon=-0.5` ca. `0.00000649`. Alle assert-kontroller besto.

**NEG:** Symmetri-/orbitregning og valgt RG-flyt genererer ikke ontologisk atomos, observerende individuasjon, kvantefysikk eller GTRCMs åpne generatorproblem.

## C. Nye numeriske data: historieforsterkning

**DATA, IKKE NY KJØRING:** JSON-filene inneholder parametergrupper `0.5,1.0,1.5,2.0`, med øyeblikksbilder ved `100,1000,3000`. Ved siste snapshot var rapportert `mean_concentration` henholdsvis:

| parameter | mean_concentration ved 3000 | fraction_dominance_0.8 |
|---|---:|---:|
| 0.5 | 0.3349819573 | 0.00000 |
| 1.0 | 0.5015944943 | 0.12300 |
| 1.5 | 0.9481823842 | 0.95525 |
| 2.0 | 0.9937445412 | 0.99825 |

Filen oppgir videre `alpha_2_exact_infinite_product=0.31358599853087193` og `analytic_uninterrupted_forever=0.3135859985308718` for gruppe `2.0`; differanse `1.11e-16`. Oppgitt `fraction_first_uninterrupted` ved 3000 er `0.30775` for samme gruppe.

**Faktisk kontroll utført her:** de to Library-JSON-tekstene var identiske; for samtlige 12 parameter/snapshot-kombinasjoner summerte `mean_share_by_option` til 1 innen `1e-10`, og oppgitte andeler lå i `[0,1]`. Dette er **intern konsistenskontroll**, ikke reproduksjon av simuleringen eller uavhengig verifikasjon av den analytiske uendelig-produktformelen. Antall simuleringer, generator, seed og opprinnelig simulatorkode kan ikke fastslås fra JSON alene.

**NEG:** Økende konsentrasjon i en valgt modell beviser ikke vedvarende individuasjon, læring eller fysisk historieforsterkning. Samme middelverdi kan skjule ulike historiske fordelinger; behov for full kildekode og prøvingsprotokoll består.

## Historisk overgang og status

Allerede arkivert: sykluser som klokker, fire uavhengige tellinger, invasiv måling og plastisitetskorreksjonen. **Nytt her:** to senere opprettede Library-kilder; uavhengig re-kjøring av Veras endelige kontrollkode; audit av nye JSON-tall; og eksplisitt faktoriseringssetning fra Martins regimeeksempler. Ingen empirisk gravitasjonslov eller ny GTRCM-GEN er utledet. Ingen eldre filer overskrives.
