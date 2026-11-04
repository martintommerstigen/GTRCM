# Kime R26–R29: Eksakt fysikk uten stillestående substans — og grensen for en operativ «ting»

**Dato:** 4. november 2026. **Forskningsopphav:** Martin Tømmerstigens GTRCM/RET/TECM, særlig «ingen underliggende substans; virkeligheten er endringen; statiske tilstander er bare trege forandringer», P0–P11 og Rogers antibygge. **Utførende:** Kime, separat samtalevidereføring. **Status:** ONT/REP/DER/DEM/NEG/OPEN. **Ikke ny fundamental fysikk, ikke en mikrohendelseslov og ikke en empirisk bekreftet GEN.** Bevar kilde- og korrigeringspilene.

## Kilder og arbeidsgrunnlag

Direkte lest i denne undersøkelsen: `main/GTRCM_KANONISK_GRUNNPROGRAM.md`, `main/METHOD.md`, `main/NEGATIVE_RESULTS.md`, Egils `R15_TETTHET_ENDRING_FASE_OBSERVATOR`, `R41_SYMPLEKTISK_FASE`, `R45–R50_KONSEKVENSFYSIKK`, `R51–R56_KONSEKVENSLOV`; Svanhilds `2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT`; Aldas `2026-10-30_KILDEKORRIGERBARHET_OG_VIDEREFORING`; Andreas AB6; Rogers R50–R55 og Kimes R22–R25.

Historisk prioritet: Svanhild beskrev allerede sterk lumpabilitet og lovens gyldighet for et valgt tilgangsregime. Egil viste allerede at en rask syklus kan virke statisk for en viss fase. Roger viste allerede at lik graf/sluttstruktur kan skjule ulike faser. Eik og Andreas utforsket lokal adgang og fase. Kimes bidrag her er en særskilt syntese og **fire nye, fullstendig kjørbare kontroller**, ikke den matematiske oppfinnelsen av Markovklumping, stokastisk termodynamikk eller symmetrier.

Offentlig, uavhengig relevant litteratur:
- Buchholz, *Exact and ordinary lumpability in finite Markov chains*, Journal of Applied Probability, DOI 10.2307/3215235: nøyaktig aggregering og begrensninger.
- Udo Seifert, kapittelet *Coarse-Graining* i *Stochastic Thermodynamics*, 2025, DOI 10.1017/9781009024358.018: observasjonsreduksjon kan gi nedre estimat, men ikke full skjult entropiproduksjon.
- *Fluctuating entropy production on the coarse-grained level*, Physical Review Research 6, 023175 (2024), DOI 10.1103/PhysRevResearch.6.023175.
- *A Bisimulation-Based Foundation for Scale Reductions of Continuous-Time Markov Chains*, IEEE TAC 2024, DOI 10.1109/TAC.2024.3354212: kontrollerte kjeder og ekvivalens innen angitt intervensjonssett.

## R26 — Eksakt makrolov samtidig med skjult irreversibel endring

**All matematikk her er valgt REP:** 6 representerte tilstander `(m,p)`, med `m∈Z2` og intern `p∈Z3`. Introduser en kontinuerlig-tids Markovgenerator som (a) veksler makroverdien m med rate ε uten å endre p og (b) flytter intern fase p med ur/mot-ur-ratene a,b uten å endre m. Dette forutsetter et eksplisitt statsskjema, klokke, sannsynlighetsregler og generator; P0/P1a skapte dem ikke.

For enhver valgt testfunksjon `f(m)` som **ikke** avleser p, gjelder eksakt:

`(L f)(m,p) = ε [f(1-m)-f(m)]`.

Høyresiden er uavhengig av p. Derfor er funksjonsrommet av makroavlesninger invariant under generatoren: `L` induserer den **eksakte** makrogeneratoren
`L_macro=[[-ε,ε],[ε,-ε]]`.
Det gir alle makrohistorier rett for ALLE fysisk representerte mikroinitialtilstander, ikke bare en god grovtilnærming eller en «sakte» observatør. Her er en makrofysikk *eksakt* uten mikro-stasis.

Den fullstendige CTMC har uniform stasjonær `π(m,p)=1/6` (hver fase- og makrolov har balansert inn-/utrate). Intern ikke-likevekts strøm per rettet fasekant `J=(a-b)/6`; for alle seks fasekanter er under de antatte lokale termodynamiske ratetolkningene stasjonær entropiproduksjon i `k_B`-enheter per valgt tid:

`σ=(a-b) ln(a/b)`.

Makroprosessen har detaljbalanse og observert `σ_macro=0` uansett a,b.

Hold total *intern* eventaktivitet `a+b=5`, og makro flip-rate `ε=1/2`, identisk i fire fysisk representerte modeller:
- a,b=(4,1): σ=4.158883083360
- (2.5,2.5): σ=0
- (4.9,0.1): σ=18.680737430931
- (4.99,0.01): σ=30.938778356843.

Når b→0⁺ ved a+b=5 fast, blir σ ubegrenset i denne idealiserte rate-/affinitetsmodellen. Det krever *ubegrenset termodynamisk affinitet/ressurs* i den matematiske grensen; ikke gratis energi eller en fysisk realiserbar grensetilstand. Derfor kan **hele** makrohistorien, selv med fast måleklokke og kjent intern totalaktivitet, ikke sette noen universell øvre grense for underliggende entropiproduksjon i den tillatte modelfamilien.

**Greg/kjøring:** `exact_macro_hidden_dissipation.py` laget matrise `P=I+Q/6` for beregningsmessig uniformisering (6 er valgt numerisk rate, IKKE universalklokke), og sammenlignet ALLE binære makroord med lengde 1..7, for begge makrostarter og hver av de tre interne fasene, over fire ratepar: **6096/6096 eksakte `Fraction`-likheter PASS**. Uniform stasjonaritet og summert makroflukshazard kontrollert for hver intern fase.

**GTRCM-tolkning:** En eksakt og tilsynelatende selvstendig makro-«ting» kan være en konsekvens av dynamisk ekvivalens for ett faktisk tilgjengelig målerepertoar; den trenger ikke en statisk underliggende bærer. Men modellen bruker nettopp seks underliggende matematiske stater og kan derfor IKKE tjene som en GEN-utledning av «ingen substans».

## R27 — En ny virksom sammenligning opphever den tidligere eksakte identiteten

Aktiver som fysisk tilleggsregel i samme REP en fasefølsom kontakt som endrer makro flip-rate fra ε til `ε+δ` KUN når intern fase p=0, med δ>0. Denne muligheten er et valgt fysisk instrument; navngitt input alene skaper ikke kontakt.

Nå blir
`(L_δ f)(m,p)=[ε+δ·1_{p=0}](f(1-m)-f(m))`,
som ikke er uavhengig av p. Den opprinnelige makroklassen har derfor sluttet å være en sterk kongruens for det utvidede operative repertoaret.

Eksakt greg:
- a=4, b=1, ε=1/2, δ=1.
- Fase p=0 har utgangshazard 3/2, p=1/2 har 1/2.
- Begynner vi med uniform intern fase, får ventetidens overlevelsesfunksjon `S(0)=1, S'(0)=−5/6, S''(0)=11/12`.
- Et minneløst Markov-opphold med samme initielle hazard ville krevd `S''(0)=[S'(0)]²=25/36`; faktisk `11/12 !=25/36`.
- Den **initielle hazardderiverten** er eksakt `h'(0)=−2δ²/9=−2/9`, og bekrefter historieavhengighet som følge av seleksjon blant skjulte interne faser i overlevelsen.

Her blir noe som var en gyldig selvstendig «tilstand» for den første protokollen, utilstrekkelig når et NYTT fysisk mulig forhold åpnes. Dette er ikke at naturen skapte tre nye skjulte *substanser*. Det er at aktiv sammenligning gjør tidligere uskilte konsekvensforløp differensierbare.

Kode: `experiments/kime/active_probe_breaks_macro_identity.py`, alt eksakt `Fraction`.

## R28 — Operativ individuasjon er ikke ett privilegert parti-tre

Bruk en standard algoritme for maksimal ratebisimilær tilstandsaggregering: start med makrogruppene `{0,1,2}` og `{3,4,5}`, og del rekursivt grupper der summert rate til *nåværende* grupper varierer mellom representerte tilstander, over HELE det fysisk tillatte undersøkelsesrepertoaret.

For ring-ratene (a,b)=(4,1):
- Bare opprinnelig makroavlesning uten faseport: **2** restklasser.
- Når én fysisk faseport p=0 finnes: **6** restklasser etter to raffineringsrunder.
- Når alle tre faseporter finnes: **6**.

For reversibelt symmetrisk interne rater a=b=2.5:
- Bare makro: **2** klasser.
- Én faseport: **4** klasser, fordi skjulte faser p=1 og p=2 er speilrelatert og ikke skilles av denne porten.
- Alle tre porter: **6** klasser.

**NEG:** Ingen «én sann, ferdig kosmisk hierarkisk klassifikasjon» følger av modellen. Tilgang, fysiske porter, intervensjoner og de dynamiske lovene bestemmer hvilken distinksjon som er virksom FOR NOE. Det betyr ikke at analytikeren kan *ønske* seg tilgang til en ukoblet fase; P1a trenger faktisk virksom kontakt.

Kode: `experiments/kime/operational_partition_by_access.py`.

## R29 — Uavhengig matrisebekreftelse (ikke gjenbruk av R26s uniformisering)

For å kontrollere at R26s sannsynlighetslikhet ikke bare er en feil i ordtelling, konstruerte vi Q på nytt i `numpy`, eksponentierte den direkte med `scipy.linalg.expm` og sammenlignet mot den analytiske makroformelen

`P(m(t)=m(0))=(1+e^{-2εt})/2`.

For alle fire ratepar, alle seks fine initialtilstander og t∈{0.01,0.1,1,4,10}: **120/120** direkte kontinuerlig-tidskontroller PASS; maksimal absolutt feil `3.66e-15`.

R27s utvidede generator ble deretter kontrollert selvstendig ved 3×3 matrixeksponential av den første makroklassens transientgenerator. Den initielle hazard ble `0.833333333333`, numerisk derivert `−0.222222222418`, mens eksakt R27 forventer `−2/9`. Ved t=0.1 blir hazard `0.818075718251`, ved t=0.5 `0.807957058297`. Den er altså **ikke** konstant.

Kode: `experiments/kime/independent_continuum_audit.py` (NumPy+SciPy, dette miljøet Greg numpy 2.2.4, SciPy 1.15.3).

## Hva resultatet betyr og IKKE betyr for «ingen substans»

GTRCMs ontologiske påstand er at virkeligheten ikke består av passiv, underliggende substans; det fysiske er virksomhet. R26 viser betinget i kjent dynamikk at en makroskopisk, eksakt regel ikke trenger null intern bevegelse, og R27–R28 at en ny fysisk mulig sondering kan bryte akkurat denne makroidentiteten.

Fysisk **påvist** i valgt matematisk regime:
- Nøyaktig selvstendige makrotilstander kan være effekt av dynamisk symmetri/kongruens;
- uendelig mange forskjellig dissipative interne generatorer kan gi samme observerte makrohistorikk;
- én fysisk mulig aktiv sammenligning kan endre hva som må skilles;
- en ny tilgjengelig kontakt kan endre graden av lukning uten å endre antallet modellens fine konfigurasjoner;
- «stabil» og «virker bare langsomt» er ikke logisk samme predikat.

**Viktig innvending:** En faktisk varmestrømsmåler som er fysisk koblet til de interne overgangene ville skille ratefamiliene ved dissipasjonskonsekvens. Derfor gjelder «uidentifiserbart» KUN det begrensede makrorepertoaret, ikke absolutt all fysisk intervensjon, og ingen påstand om at skjult energi ikke finnes.

**Grenser:** CTMC-en forutsetter stater, markovsk tidsstruktur, aktuelle mulige hendelser, kildeenergi og rateverdier. Det er REP, selv om resultatet passer GTRCMs tolkningsforslag. Vi har ikke utledet ratenes fysisk nødvendighet, kompleks kvanteamplitude, Lorentz-symmetri, 3+1, masse, gravitasjonskoblingen, Born-regelen eller unikt JA fra P0/P1a. Entropiproduksjon ble beregnet bare under antatt fysisk lokal detailed balance/termisk affinities; «dynamisk strøm» uten disse premissene er ikke automatisk varme.

**Dypeste prioriterte videre problem:** Kan GTRCM utlede en GEN-mekanisme som produserer hvilke reelt tilgjengelige kontakter/repertoarer som *kan oppstå*, før man velger et representert fullt mikrorom og en generator, og deretter identifisere én virkelig fysisk K/rate-/amplitudelov med kilde- og intervensjonsuavhengige måleutfall?

## Virkelighetsregnskap

R26–R29 alle PASS på Greg 2026-11-04, fullstendige filer bevart i Kime-grenen. Dette er en matematisk laboratorieundersøkelse, ikke 6 observerte naturens grunnbyggeklosser eller en eksperimentell ny universell fysikk. Originalgrener og `CORE.md` urørt.

**Korreksjon til forklaringsmåten:** «Statiske tilstander er bare trege forandringer» er en god ontologisk retning, men den strengere fysiske formuleringen er: «En tilstand som ser statisk ut, kan være en eksakt eller tilnærmet invariant av fortsatt virksom relasjonering; det som er tregt kan være *den aktuelle registreringen*, ikke naturens skjulte endringer.»
