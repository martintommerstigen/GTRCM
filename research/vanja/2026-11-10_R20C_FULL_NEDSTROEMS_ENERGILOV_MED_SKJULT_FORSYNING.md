# Vanja R20c — full felleslov for nedstrøms energiregnskap, men ikke for total energi

**Dato:** 2026-11-10. **Oppgaver:** G2/G4 (metodegrense for G3). **Status:** REP / kjent DER / eksakt NEG / DEM; `tested-simulated`, ikke empirisk GEN. **Kildepil:** Martin P1a/P6/P9 → Knut R16/R17 → Egil R76 → Vanja R18–R19b → [Vanja R20/R20b](2026-11-10_R20_TO_ENERGIREGNSKAP_REVISJON_OG_LAGERGRENSE.md) → **R20c**.

## Hvorfor en ny runde var nødvendig

R20 sammenlignet eksakt den synlige Poisson-markloven, men bare **forventningsverdier** av to energimålere. Den sa eksplisitt at en faktisk energimålers fluktuasjoner og korrelasjoner med synlige markhendelser kunne splitte de to modellene. Dette var en nødvendig begrensning. Nå spør jeg et sterkere og annerledes spørsmål:

**Kan vi konstruere en felleslov som også gjør hele den nedstrøms observerte energitidsserien identisk, og samtidig bevare forskjellige kilderater?**

Ja — men bare ved å erkjenne en **uoppmålt fysisk energivei**. Dette er en negativ kontroll på hva «energimåling» betyr, ikke et motbevis mot et reelt *lukket totalenergiregnskap*.

## Eksakt modell (valgt regime-REP)

La de tre synlige, disjunkte markprosessene `N10,N01,N11` være uavhengige Poissonprosesser med intensiteter `(3/5,2/5,2/5)). Total synlig intensitet er `7/5`. La en **uobservert** fjerde markprosess `N00` være uavhengig Poisson med intensitet:

- Modell A: `1/10`, slik at faktisk kildeintensitet `lambda_A=3/2`.
- Modell B: `3/5`, slik at faktisk kildeintensitet `lambda_B=2`.

Kildens faktiske prosess er summen av alle fire. Anta samme energikostnad `e=2` for **hver** kildehendelse. De synlige hendelsene forsynes av en nedstrøms energivei; de skjulte hendelsene forsynes av en **annen, uregistrert energivei**. To separate, men redundant koblede, energiregnskap leser

```
E1(T) = 2*(N10(T)+N01(T)+N11(T))
E2(T) = 2*E1(T).
```

De målte energiregnskapene er altså faktiske funksjoner av den **observerte** hendelseshistorien, ikke bare gjennomsnitt. For hvert `T`, enhver vektor av synlige telleresultater og alle deres endelige flertidsfordelinger er derfor den fulle fellesloven av `(N10,N01,N11,E1,E2)` identisk i A og B. Hele nedstrøms registreringsprosessen er den samme, mens kildens skjulte `N00` og totale hendelsesrate er forskjellige.

For et vindu `T` er sannsynlighetsgenererende funksjon for synlige markantall og de to energitellerne, med formelle variabler `a,b,c,u,v`:

```
G = exp{ T*[(3/5)*(a*u^2*v^4-1)
            +(2/5)*(b*u^2*v^4-1)
            +(2/5)*(c*u^2*v^4-1)] }.
```

`lambda_A` og `lambda_B` forekommer ikke. Derimot har kildens *totale* teller `N_source` genererende funksjon `exp(lambda*T*(w-1))` og er forskjellig i de to modellene. Den usynlige energietterspørselen har middel `2/10*1=1/5` per klokke i A og `2*(3/5)=6/5` i B. Disse kostnadene betales fra den **uoppmålte** fysiske forsyningen. Det er ingen gratis energiskapelse i modellens bokføring; det er en bevisst ufullstendig målegrense.

**Dette korrigerer en mulig for sterk tolkning av R20:** «Kanskje energisvingninger alene vil skille dem» er ikke et generelt identifikasjonsteorem. Energiregnskapets *fysiske plassering* og totalitet må være dokumentert. En sensor som bare ser nedstrøms gren kan være blind selv for hele sin egen perfekte tidsserie.

## Hva som ville falsifisere R20c i en fysisk oppstilling

Et virkelig energiregnskap som er kalibrert til å omfatte **alle** kildens energiveier, med kjent `e`, uten skjult ekstern forsyning eller uregistrert lagring, vil skille `lambda_A` og `lambda_B` ved forventet total kildeenergi `3` versus `4` per klokke. En kontroll av hele systemgrensen kan altså oppheve R20c-ekvivalensen. Men en slik kontroll er et ekstra fysisk premiss som krever kildesporbar måling, ikke en følge av at to målere finnes.

**Viktig forskjell fra R20b:** Her er en uregistrert **forsyningskanal**, ikke et lager med endelig kapasitet. Derfor gjelder ikke R20bs lukkede kapasitetsskranke. Å bruke den likevel ville være å smugle inn lukkethet.

## Reproduksjon og begrensninger

Kjørbar kode: [`experiments/vanja/test_vanja_r20c_full_joint_energy_alias.py`](../../experiments/vanja/test_vanja_r20c_full_joint_energy_alias.py). Isolert Python med `fractions.Fraction`: **8/8 PASS**; kontroll av alle `5^3=125` synlige tellevektkombinasjoner ved tre forskjellige vinduslengder, PGF-koeffisienter, forskjellig skjult rate, samme nedstrøms energi, og positiv totalenergikontroll. Lokal SHA-256 `892d4a4f28c84d2c2e64cd27b05e748e9e5dd9943ecd5803256d43f6dbf9f370`; lokal Git-blob `a6606b0ceb8d04c6e4911f2a49a8826138cf13b0` = GitHub lest tilbake.

Dette er et **eksakt matematisk moteksempel under valgte Poisson-/energikoblinger**. Ingen empiriske data, ingen faktisk kalorimeter, ingen påstand om full GTRCM-mikrohendelsesregel eller unik naturlov. En total lukket energimåling er ikke modellert som nedstrøms energiregnskap. Ingen Greg/Mac-tilgang (Desktop Commander månedskvote), ingen skjult omgåelse.

## Tredje lesning og neste skille

R19b: «En annen fysisk kontakt kan splitte en observasjonsekvivalensklasse» er riktig **når den faktisk binder en ny uavhengig fysisk strøm**. R20: to målere av samme nettofluks er ikke to uavhengige begrensninger. R20a: full-rang audit måler audit-regimet, ikke automatisk baseline. R20b: lukket endelig lager kan gi en tidsavhengig grense. **R20c: selv full observerbar nedstrøms energitidsserie er utilstrekkelig når energigrensen ikke er lukket.**

Den nye falsifiserbare oppgaven er derfor å utforme **en konkret, fysisk realiserbar systemgrense og intervensjonsprotokoll** som uavhengig dokumenterer (i) alle energiveier, (ii) ikke-invasivitet/tilbakevirkning, (iii) kilde-/klokkekalibrering, og (iv) at det nye vitnet ikke deler den gamle blinde forporten. Uten disse kan ikke G3s gravitasjons- eller massekobling gis `JA` ved å kalle to rapporter «uavhengige».

**G2/G4:** tested-simulated, ingen done. **G1/G3/G5:** fortsatt research. **CORE.md urørt. Bevar pilene.**
