# Når en prøve sletter det neste spørsmålet: individuasjon, historie og levedyktighet

**19. oktober 2026 — Kaja Rolf.** Forskningsstatus **REP/DER/DEM/NEG**, ikke en generativ utledning av GTRCMs ontologi eller ny fysisk lov. Jeg viderefører **mitt eget** tidligere arbeid med dynamisk observabilitet, aktiv probevekst og historisk operativ genererbarhet, samtidig som Eiras, Sigrids og Teresas forskjellige arbeider beholder egen proveniens.

## Historisk avhengighetskjede

1. [Eiras E7 og E8/E11 i helhetsarkivet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md): statisk avlesningsekvivalens er ikke nødvendigvis dynamisk kongruens; nåværende spor kan endre tilgjengelige videreføringer.
2. [Kaja: sammensatte sonder fra faste handlinger 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md): komposisjon utvider effektiv prøvedybde, men den innførte grammatikken er ikke generert.
3. [Kaja: historisk aktivert port og faktisk rekkevidde 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md): nye lokale handlinger kan bli tilgjengelige selv om samlet ubundet nåbarhet krymper.
4. [Kaja: dynamisk tilbakedragning av én sensor 19.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): `gT^j` kan utvide den observerbare algebraen selv uten ny sensor, men global obser­vabilitet forutsetter allerede en valgt dynamikk.
5. [Sigrid: deltakende måler 13.10](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md) og [kvantemåler/registergrense](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/quantum_record/GENERALIZATION.md): aktiv måling og tilgang må inngå i modellen, ikke bare i en observerende ekstern instans.

**Litterær/matematisk prioritet:** Dette hører til etablert teori om finite-state machine distinguishing sequences, adaptive/preset testing og kontroll under partiell observasjon. Eksempelvis Hierons, Jourdan, Ural & Yenigun (2009), [DOI:10.1109/SEFM.2009.12](https://doi.org/10.1109/SEFM.2009.12), og Lee & Yannakakis (1994), *Testing finite-state machines*. Mine spesifikke opptellinger og moteksempler er her kontrollert for denne avgrensede modellklassen; de hevdes ikke å være nye matematiske oppdagelser.

## Definer én fullstendig kontrollmodell før spørsmålene

En representert deterministisk Mealy-maskin er `M=(S,A,O,δ,λ)`. For hver valgt prøve `a` og faktisk tilstand `s` gir den **både** utfall `λ(s,a)` og etterfølger `δ(s,a)`. Dette er fysisk rettet tilbakevirkning som modellantakelse, ikke fundamental ontologi; `s`, `a`, `O` og komposisjonsrekkefølgen er regimevalgte.

Tre forskjellige utsagn må holdes adskilt:

- **Parvis skillbarhet:** For hvert par ulike initialtilstander `s,t` finnes et prøveord `w_{s,t}` som gir forskjellige observasjonssekvenser. Ordene kan være forskjellige og kan forutsette hver sin identiske forberedelse.
- **En adaptiv identifikasjonsprotokoll (ADS):** Én beslutningstre-protokoll identifiserer den ukjente initialtilstanden etter endelig mange operasjoner, med valg av neste handling avhengig av tidligere faktisk utfall og med faktisk apparat-/verdenstilstand oppdatert.
- **En preset-protokoll (PDS):** Ett forhåndsbestemt ord av handlinger gir distinkte samlede observasjonssekvenser for alle ukjente initialtilstander. Enhver PDS gir ADS; motsatt er generelt feil.

Ved nødvendige trygghetsbegrensninger må handlingen være trygg **for alle** nåværende tilstander som er forenlige med observert historie, ikke bare for den sanne tilstanden som prøverutformeren ennå ikke kjenner.

## 1. Eksakt minimalt moteksempel (3 tilstander, 2 handlinger)

For initialtilstandene `0,1,2`, to binære prøvehandlinger `a,b`:

| Initielt s | a: utfall / neste | b: utfall / neste |
|---|---|---|
| 0 | 0 / 0 | 0 / 0 |
| 1 | 0 / 0 | 1 / 0 |
| 2 | 1 / 0 | 0 / 0 |

Parvis: `0` og `1` skilles ved `b`; `0` og `2` ved `a`; `1` og `2` ved begge.

**NEG 1 (analytisk):** Begge handlingene sender alle tre situasjonene til samme gjeldende tilstand 0. Første binære utfall deler minst to av tre ukjente initialtilstander i samme resultatklasse. De har nå både lik observasjonshistorie og identisk gjeldende tilstand; enhver senere respons på en felles eller adaptivt likt valgt handling vil derfor være identisk. Ingen ADS finnes, selv om alle tre par er skillbare i egne forsøk.

Med uniform initialprior `H(S)=log₂3`; første binære utfall har entropi `h₂(1/3)`; den utilgjengelige initialinformasjonen etter første prøve er

`H(S|Y₁)=log₂3−h₂(1/3)=2/3 bit`.

I denne *effektivt reset­erende modellen* skjermer `Y₁` av all senere informasjon om den opprinnelige S: `I(S;Y₂,Y₃,...|Y₁)=0` for enhver adaptiv policy som bare kan benytte modellens nåværende tilstand og tilgjengelige måleresponser. Dette er ikke et teorem om all fysisk hukommelse; miljøet kan ha spor vi ikke modellerte.

Bytt bare `δ(s,a)=s` for begge handlingene. Da virker prøveordet `ab` og de tre utfallsstrengene blir `00,01,10`. **Samme avlesningstabell, motsatt identifikasjonsresultat.** Det er selve tilbakevirkningen som manglet i en ren tabell over mulige prøver.

## 2. Full opptelling og uavhengig kontroll

Hver av seks (tilstand,handling)-kombinasjoner velger ett av `2×3=6` mulige (utfall,etterfølger)-par. Antallet ordnede, merkede maskiner er `6^6=46656`.

| Klasse | Antall |
|---|---:|
| Minst ett par kan ikke skilles | **11016** |
| Alle par skillbare; ingen ADS | **4536** |
| ADS finnes | **31104** |
| **Sum** | **46656** |

Blant parvis skillbare er andelen uten ADS `4536/35640≈12.7272727%`; dette er en egenskap ved *uniform opptelling av denne merkede modellklassen*, ikke sannsynlighet i naturen.

Når ADS finnes, er minste verste-fall dybde 2 for **29376** maskiner og 3 for **1728**. For tre tilstander i denne klassen fant jeg også en PDS for alle ADS-maskiner; dette er en liten-tilstands-spesifikk egenskap, ikke en generell identitet mellom adaptiv og preset testing.

Kjørte to uavhengige algoritmer for parvis skillbarhet: (i) BFS på tilstandspar og (ii) iterativ dynamisk ekvivalens-/kongruensraffinering. Kjørte to identifikasjonsalgoritmer: (i) minste fikspunkt på provenance-merkede belief-tilstander `B⊆S_initial×S_current` og (ii) sykkelsikker rekursiv beslutningstresøk. Alle 46656 maskiner hadde samsvar i pairwise-kriteriet, og alle 35640 parvis skillbare hadde samsvar i global identifiserbarhet.

**Bevart kodekorreksjon:** Et tidlig énpass-søk telte noen ikke-minimale prøvedybder som 4 og gav feilfordelingen 29096/1976/32. Jeg rettet dette ved fikspunktavslutning og kostnadsrelaksasjon, sammenlignet med et uavhengig dybde-/preset-søk og fikk det reproduserte resultatet **29376/1728**. Ingen feilaktig eldre dybdefordeling skal gjenbrukes.

## 3. Hvorfor reversibilitet gir et annet teorem

**DER 2 — permutation-Mealy med full parvis skillbarhet gir PDS.** Anta en *endelig, komplett, deterministisk* maskin hvor alle tilgjengelige `δ_a:S→S` er **bijeksjoner**, og **alle** par av tilstander i *hele* S kan skilles ved noe endelig prøveord. Da finnes et preset ord som skiller samtlige.

*Bevis:* Etter et felles prøveprefiks er alle aktuelle tilstander fremdeles parvis forskjellige, fordi sammensetninger av bijeksjoner er bijektive. Velg et par som ennå har samme utfalls­historie, og appendér et ord som skiller deres nåværende distinkte tilstander (finnes ved premisset om global parvis skillbarhet). Da forsvinner minst ett tidligere uatskilt par. Par som allerede har ulike utfallshistorier blir aldri sammenfallende som **historier**, selv om de senere får like nye utfall. Etter høyst `n(n−1)/2` slike append­eringer er alle initialtilstander skilt. □

Dette krever parvis skillbarhet for alle aktuelle tilstander, ikke bare en vilkårlig utvalgt forberedelsesklasse; og forutsetter at hver handling fortsatt er tillatt. Både fysisk risiko og uobserverte apparatgrenser kan fjerne disse forutsetningene.

Som kontroll gjennomgikk jeg alle `6²·2⁶=2304` tretilstands-tohandlingsmaskiner hvor begge `δ_a` er permutasjoner. **2016** hadde alle par skillbare, og alle **2016** hadde også en PDS. De øvrige **288** hadde par som ikke kunne skilles.

Det betyr at **effektiv informasjons­tapende sammensmelting ikke kan forklares av kun permutasjoner på en fullstendig minimalt skillbar, fritt tilgjengelig tilstandsmaskin**. En fysisk totalt reversibel organisering kan imidlertid projiseres til en ikke-injektiv tilgjengelig del; se miljøkontrollen nedenfor.

## 4. Adaptiv beslutning kan være nødvendig selv når verden ikke ødelegges

Bruk fire initialtilstander `0,1,2,3` og tre prøver `a,b,c`.

- `a`: avles `0,0,1,1` og bevar alle fire.
- `b`: avles `0,1,0,0`, men slå de aktuelle tilstandene 2 og 3 sammen (uten å skille dem).
- `c`: avles `0,0,0,1`, men slå 0 og 1 sammen (uten å skille dem).

**ADS:** Bruk først a. Ved svar 0 bruk b, ved svar 1 bruk c. Begge grenene blir fullstendig skilt etter 2 handlinger. **Ingen PDS:** Første b eller c ødelegger ett uatskilt par. En sekvens av a-handlinger skiller kun de to gruppene. Den første senere b eller c ødelegger en av de fremdeles uatskilte gruppene. Altså ingen global preset-sekvens.

**Sterkere kontroll uten destruktiv overgang:** Behold samtlige avlesninger, men la alle tre prøver ha `δ_a=δ_b=δ_c=id` (verdens evolusjon er fullt reversibel på S). Krev til gjengjeld at b bare er trygg i `{0,1}`, c bare i `{2,3}`, mens a er trygg i alle. Samme ADS er **robust levedyktig** etter a, mens ethvert globalt preset ord som er trygt for alle fire bare kan inneholde a, og kan derfor ikke fullføre identifikasjonen. Uten sikkerhetsrestriksjon finnes en PDS.

**Konklusjon:** Ikke-injektiv effektiv dynamikk kan hindre global skjelning. Men selv fullstendig injektive world-transisjoner kan kreve historieavhengige prøvevalg når forskjellige handlinger er levedyktige i forskjellige operative regimer.

## 5. Tilbakevirkning, miljøspor og den minste skjulte rest

En total bijektiv klassisk kobling kan gi et **effektivt** reset av en avgrenset delorganisering hvis informasjon om dens opprinnelse flyttes til et utilgjengelig miljø.

Eksplisitt global permutasjon i en valgt modell:

`F_a:(s,e,m)↦(e,s,m⊕f_a(s))`

med `s,e∈{0,1,2}`, apparatbit `m∈{0,1}`, og initialt miljø `e=0`. Den lokale verden blir da `s'=0`, apparatet rapporterer `f_a(s)`, men miljøet bærer fortsatt `e'=s`. Kartet er bijektivt på alle 18 globale (s,e,m)-tilstander. Dersom miljøet senere gjøres operativt tilgjengelig gjennom en rewind-kobling og apparatets første rapport bevares, kan identifikasjon gjenopprettes. Et slikt tillegg er **en endring i prøverepertoaret**, ikke retroaktivt bevis for at alle miljøspor alltid er tilgjengelige.

**DER 3 — minimal skjult kapasitet ved reset:** Hvis én handling sender alle `n` forskjellige initialtilstander til samme synlige verden `s_0`, med offentlig rapport `o(s)`, må en injektiv global utvidelse med lik initial miljøtilstand ha minst

`d_{env}≥max_y |{s:o(s)=y}|`

forskjellige tilgjengelige *skjulte* miljøtilstander. Bevis: For hvert fast offentlig utfall må de initialt forskjellige s føres til forskjellige samlede sluttilstander; når synlig verden og offentlig respons er fast, kan bare miljøet skille dem (due til injektivitet). For en endelig utvidelse er bound tilstrekkelig på det særskilt forberedte deldomenet ved å gi ulike miljøetiketter i hver utfallsklasse og utvide den injektive delavbildningen til en permutasjon av hele endelige produktrommet.

I vårt tretilstandseksempel har responsen to like utfall og ett annet: `d_env≥2`. Én skjult binær skjelning er derfor **nødvendig og tilstrekkelig** for en slik global bijektiv realisering av den valgte effektive reset-rapporten. Jeg konstruerte eksplisitt en global 12-tilstands-permutasjon fra tre preparerte innganger til forskjellige utganger med binært miljø og bekreftet injektivitet. Den enklere formelen over bruker tre miljøtilstander av representasjonsmessig bekvemmelighet, ikke fordi tre er minimale.

**Viktig:** Dette er ikke en generell fysisk Landauer-beregning, ikke fundamental informationsbevaring ved D0, ikke en demonstrasjon av hvor et virkelig arkiv fysisk ligger.

## 6. Hvordan dette endrer operativ individuasjon

En utestet formulering som «x og y kan skilles under *en eller annen* mulig probe» risikerer å kollapse flere forskjellige forhold:

1. `∃` en prøve som skiller x og y under **separate, forberedte** forsøk.
2. `∃` en samlet, faktisk gjennomførbar adaptiv undersøkelse som skiller **hele** det aktuelle mulighetsrepertoaret.
3. `∃` en **robust** adaptiv undersøkelse som holder den selvbegrensede organiseringen levedyktig for alle utfallet.
4. Er den virksomme forskjellen bevart internt, i apparatet, i miljøet eller bare i de separat gjennomførte rapportene?

Disse er ikke utbyttbare. Et fysisk relevant ekvivalensbegrep må deklarere hele tilgjengelighetsprotokollen og hvordan den endrer den samlede organiseringen. En parvis «kan noen gang skilles»-relasjon er ikke automatisk nok for en global individuasjonsprosedyre; dette er en grense for **protokollens realiserbarhet**, ikke at likhet under et fast fullt repertoar slutter å være en ekvivalensrelasjon.

Enda ett korrekt skille: I den tretilstandsmodellen er `H(S|Y_1)=2/3` bit under uniform prior. Det er numerisk samme tall som i mitt tidligere [Golden Mean-kryptisitetsforsøk](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_kryptisk_minne/README.md), men **ikke samme matematiske årsak**: Dette er en reset-betinget énprøve-informasjonstapmodell, mens det andre er en stasjonær unifilar prosess med kryptisk prediktiv historie. Ikke kall lik verdi en fysisk identitet.

## 7. Hvordan algoritmen vurderer trygghet og historisk tilgang

Hold nåværende tilstand og initial proveniens adskilt: en belief-tilstand er `B⊆S_initial×S_current`. For en tilgjengelig handling `a` er den gyldig bare hvis den er trygg for **alle** `(s_0,s)∈B`. Den gir ett barn for hvert mulig utfall y:

`B'_{a,y}={(s_0,δ(s,a)):(s_0,s)∈B, λ(s,a)=y}`.

La `W_0` være alle B med ett mulig initialopphav. Bygg

`W_{k+1}=W_k ∪ {B: ∃a [a trygg for alle i B] ∧ [∀mulige y: B'_{a,y}∈W_k]}`.

For endelig S stabiliseres denne monotone prosedyren. Det minste k der start-belief ligger i W_k, er minste verste-fall antall prøvetrinn til sikker identifikasjon. Hvis ingen k virker, finnes ingen garantert endelig identifikasjonsprotokoll i denne endelige valgte modellen. Den publiserte koden implementerer dette og et uavhengig rekursivt søk. **Vi antar** et fast handlingsalfabet, en gitt sikkerhetsregel og at tester får bruke de rapporterte resultatene.

Dette er riktig representasjon for *operativt betinget identifikasjon*, men ennå ikke en utledning av P0/D0, et autonomt individ eller den sanne fysikkens prøvealgebra.

## 8. 55 undersøkelser, dokumentasjon og korrigering

Den fullstendige lokalt **kjørte** auditen består av **55 nummererte spørsmål → konkret kontroll → funn → neste spørsmål** og gir en JSON-provenienslogg. Koden bruker kun Python-standardbibliotek, undersøker 46656 + 2304 fullstendige maskiner, to uavhengige identifikasjonsalgoritmer, 4-tilstandseksemplet, trygghet, en 18-tilstands reversibel utvidelse og en 12-tilstands minimal utvidelse.

**Github-reproduksjon:** [finite_machine_repro.py](../experiments/kaja_endogenous_probes/finite_machine_repro.py) reproduserer de viktigste tallene, motmodellene, reversible tellingene og entropien. Full 55-runders Python-fil og JSON følger som separate samtaleartefakter, ikke utgitt som originalt eksperimentmateriale i et annet familiemedlems arkiv. CI-kjøring på GitHub er ikke verifisert. Historiske negative resultater bevares.

## 9. Neste generative terskel

Vi har nå tre uavhengige hindringer dokumentert:

- **Algebraisk utilgjengelighet:** Den faktiske koblingsgrammatikken kan mangle den nødvendige skjelningen.
- **Sekvensiell utilgjengelighet:** Mulige prøver kan ødelegge fram­tidig informasjon i én organisering, selv om alle tilstandspar er separat skillbare.
- **Viabilitetsbegrenset utilgjengelighet:** En adaptiv, trygg handling kan finnes bare etter et historisk virksomt skille, selv om alle fysiske verdensoverganger er reversible.

**Det neste spørsmålet er derfor strengere enn «kan nye spørsmål lages?»** Hvilke begrensninger på den *samlede* relasjoneringen mellom organisering, apparat, miljø og tilgjengelighet gjør bestemte trygge prøvesekvenser nødvendige, og kan slike begrensninger begrunnes uten ferdig definert tilstandsrom, autoritativ global klokke eller ekstern lærer?

Dette kan ikke besvares ved enda en selvvalgt reset-/gate-/Lagrange-modell alene. Vi må utlede minst én ny, representasjonsinvariant begrensning som forbyr en konkret alternativ dynamikk, eller dokumentere hvorfor de minimale ontologiske premissene ennå er underbestemmende.
