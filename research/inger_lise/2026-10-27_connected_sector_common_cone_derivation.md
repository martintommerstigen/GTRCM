# Inger Lise — felles infrarød hastighet fra ulike relasjonelle sektorer, og hvorfor det ennå ikke gir gravitasjon

**27. oktober 2026 | SRC / ONT / REP / DER / DEM / NEG / OPEN.** Ikke fysisk GEN, ingen påstand om ny matematisk prioritet eller full GTRCM-fysikk.

## Forskningens forrang og kildevei

Jeg kontrollerte `main/GTRCM_KANONISK_GRUNNPROGRAM.md`, `main/OPEN_PROBLEMS.md`, `main/NEGATIVE_RESULTS.md`, Sigrids `experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md`, hennes `experiments/gtrcm_composition/README.md`, Vildes `research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md`, Kajas `research/2026-10-20-kaja-robust-operative-closure.md`, Tuvas `notes/2026-10-24_tuva_approximate_quotient_law_selection.md`, og mine tidligere rapporter om autonom kilde og kvante-/gravitasjonskrav. Disse er tidligere, **separate forfatterskap**; ikke hele privatarkivet eller alle 77 grenene er lest denne gangen. 

**Forrang:** Sigrid har allerede en modell med gapløs/gappet node–kant-modus og eksplisitt lokalt energiregnskap. Akustiske og optiske normalmoder i mekaniske gitter er klassisk fysikk. Nye DER her er en generell `n`-sektor-formel, et eksakt positivt `k^4`-korreksjonsmål utledet fra sektorers relasjonelle koblings-Laplacian, kontrollert rank-one statisk pol og et eksplisitt samtidig *NEI* til universell gravitasjonskobling i denne klassen. Dette er en **ny kombinasjon/kontroll i prosjektet**, ikke akademisk opphavsrett til dispersjonsteori.

Etablerte eksterne sammenligninger:
- [Szwaj et al., akustisk/optisk gren (1998), Phys. Rev. A 57, 3022](https://doi.org/10.1103/PhysRevA.57.3022).
- [Koblede akustisk-optiske gitter, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7209152/).
- [Weinberg, soft graviton universal coupling (1964)](https://doi.org/10.1103/PhysRev.135.B1049).
- **Viktig revidert avhengighetsretning**: [Hertzberg & Sandora, *Special relativity from soft gravitons* (2017)](https://doi.org/10.1103/PhysRevD.96.084048) viser i en bred men *forutsatt lokal, rotasjons-/translasjonssymmetrisk, masseløs-spinn-2 spredningsklasse* at relativistisk energi–impuls-dispersjon også blir tvunget, selv om boostsymmetri **ikke** er antatt. [Hertzberg, Litterer & Sandora (2020)](https://doi.org/10.1103/PhysRevD.102.025023) er en annen, beslektet konsistensprøve. Dette er ikke en avledning av helicity-2 fra GTRCM: deres premisser inkluderer fysisk representasjon av spinn, spredning og lokalitet.
- [Chiribella et al., kvanteteori fra operative aksiomer (2011)](https://doi.org/10.1103/PhysRevA.84.012311): kvante/Born følger fra *andre ekstra* operative prinsipper, ikke fra en akustisk skalar eller grafkobling alene.
- [Weinberg–Witten, begrensninger på kompositt masseløs høy spinn (1980)](https://doi.org/10.1016/0370-2693(80)90212-9): tolkning av emergent spinn-2 må kontrollere teoremets eksplisitte antakelser, ikke påstå et universelt forbud.

## 1. Valgt, men fysisk omfattende REP

Anta et allerede differensiert regime med `n` selvstendige, men gjensidig påvirkelige *prosessektorer* `phi_i(x,s)`. `s` er regnskapsparameter for representert hendelsesorden, **ikke universets primære fysiske klokke**. `x` og den homogene romlige gitterstrukturen er også ekstra antatt, ikke ontologisk fundert. Sett

`M = diag(m_i)>0`, `T=diag(t_i)>0`, og `C` lik kombinatorisk Laplacian til en urettet sektor-koblingsgraf med positive interne kantvekter, `C_ij=-k_ij`, `C_ii=sum_j k_ij`.

Det positive kvadratiske, *valgte* energiregnskapet på et romlig nærmeste-nabogitter er

`H=1/2 sum_x [dot(phi)^T M dot(phi) + (nabla_d phi)^T T (nabla_d phi) + phi^T C phi]`.

Samme H gir gjensidig kobling og full bevaring ved sin Hamiltonske/andreordens evolusjon uten ytre tap. For Fouriermodus med gittertegn `ell(k)=4 sin²(k/2)` er frekvenskvadratene generaliserte egenverdier av

`[C + ell(k) T] u = omega² M u`.

De individuelle ukoblede sektorhastighetene er `sqrt(t_i/m_i)`; de er i utgangspunktet **ikke** like. Ingen energibevaring tvinger `C` selv å være Laplacian — det er et valgfritt, plausibelt differanse-/gjensidighetskrav med invarians ved felles skift `phi_i -> phi_i+constant`.

## 2. DER A: én sammenhengende sektor-kobling ⇒ én felles langsom modus

En Laplacian `C` for en sammenhengende, endelig positivt vektet graf har `ker C = span{1}`. Dermed er det én eksakt nullfrekvens ved `k=0` og `n-1` positive relative gap. Dersom grafen har `r` sammenhengende komponenter, har den `r` nullfrekvenser, altså ikke automatisk én hastighet.

Når `ell ->0`, lar vi `omega² = a ell + O(ell²)` og `u=1+O(ell)`. Multipliser egenligningen med `1^T`, bruk `1^T C=0`:

`ell 1^T T 1 = a ell 1^T M 1+O(ell²)`.

Altså eksakt på første orden:

**`a = c_eff² = [sum_i t_i]/[sum_i m_i]`.**

Alle prosessektorer har ikke samme individuelle c, men alle med ikke-null projeksjon på den eneste gapløse moden får den samme langsomme dispersjonen. Dette er ikke lysfart før en uavhengig operativ identifikasjon. Alle sektorer har dessuten gappede relative moder som kan være relevante ved høyere frekvens.

## 3. DER B: en positiv formel for den første Lorentz-avvikskorreksjonen

Sett `epsilon=ell(k)`, `a=sum t/sum m`, `f=(T-aM)1`, som oppfyller `1^T f=0`.

Søk `omega²=a epsilon + b epsilon²+...`, `u=1+epsilon y+...`. Førsteordenslikningen gir

`C y = -f`.

Med pseudoinvers og uvesentlig nullvektor-normalisering `y=-C^+ f+alpha*1`. Multipliser andreordenslikningen med `1^T` og bruk `1^T f=0`:

`b= -(f^T C^+ f)/(sum_i m_i) = -beta`.

Derfor:

**`omega_low² = a ell - beta ell² + O(ell³)`**, med

**`beta = f^T C^+ f /sum m >=0`.**

Med en sammenhengende graf er `C^+` strengt positiv på underrommet med nullsum. Dermed er `beta=0` **hvis og bare hvis** alle sektorene allerede har likt forhold `t_i/m_i=a`. Ren koblingsforsterkning gjør beta mindre, men genererer ikke eksakt relativistisk dispersjon ved endelig kobling dersom opprinnelige hastigheter avviker.

Siden `ell=k²-k⁴/12+O(k⁶)` i den **spesifikke nærmeste-nabo-REP**:

**`omega_low² = a k² -(a/12+beta) k⁴ + O(k⁶)`.**

For `a>0` er k⁴-koeffisienten **strengt negativ**; den kan ikke fjernes ved å endre bare positiv sektor-kobling `C`. Dette er en presis **NEG** mot at akkurat denne klassiske, romlig gitterrepresenterte dynamikken skulle ha *eksakt* Lorentz-kjegle ved alle skalaer. Det er ikke et forbud mot kontinuerlig rom, andre interaksjoner, dynamisk geometri, andre dispersjonsoperatorer eller alternative GTRCM-fysikker.

La lambda_2(C)>0 være første ikke-null egenverdi (vanlig euklidsk sektor-norm). Da

`0 <= beta <= ||f||²/(lambda_2(C) sum m)`.

Dette gir en **testbar forbindelse** mellom prosess-mangfold, spektralt koblingsgap og første IR-dispersjonskorreksjon. Sterkere relasjonell kobling (større gap), gitt samme heterogenitet, gjør det felles langbølgeregimet mer presist. Men det fjerner ikke det rene gitterleddet `a/12`.

## 4. Et 2-sektor-eksempel uten skjulte likhastighetsantakelser

`M=I`, `T=diag(1,4)`, `C=3[[1,-1],[-1,1]]`. De frie hastighetene er **1 og 2**. Begge sektorer låses til felles gapløs modus med `a=5/2` og `c_eff=sqrt(5/2)`, mens relative mode har gapkvadrat 6.

Eksakt frekvens:

`omega_±²(ell)=3+(5/2)ell ± sqrt[9+(9/4)ell²]`.

Dermed `beta=3/8` og på romgitteret:

`omega_-²(k)=(5/2) k² -(7/12) k⁴ + O(k⁶)`.

Uavhengig Wolfram-algebra kontrollerte begge brøker samt den eksakte togrens-formelen. Direkte Python-generaliserte egenverdier ved `k=0.4,0.2,0.1,0.05` samsvarte med andreordensutvidelsen med relative avvik `3.77e-5, 5.97e-7, 9.37e-9, 1.46e-10`. Disse tallene er modellsyntetiske, ikke fysisk målt lys.

## 5. DER C: én felles statisk grønnfunksjonspol uten tvunget universal kilde

Koble antatte probe-kilder `J_i` til sektorene. Statisk IR-respons er

`G(ell) = (C+ell T)^(-1)`.

For sammenhengende C:

**`lim_{ell ->0} ell G_ij(ell) = 1/(sum_i t_i)` for ALLE sektorpar i,j.**

Dette er et *rank-one* felles gapløst langsomt felt. I en **separat antatt** åpen, isotrop 3D-kontinuumsgrense har denne 1/k²-polen en `1/r`-Greenfunksjon; vår endelige 1D-gittertest etablerer ikke 3D, monopolkilders fysiske eksistens eller gravitasjon.

Men la fysisk koblingsstyrke fra materiell organisering i være `g_i`. Probesektor-`i`/`j` statisk respons vektes da med `g_i g_j/(sum t)`. Ingen av H-positivitet, sammenhengende C, én gapløs modus eller én hastighet tvinger `g_i=g_j`.

**NEG:** Én delt kausal modus og én delt lavenergi-Greenfunksjon er **ikke tilstrekkelig** for universell gravitasjonskobling. Dette er akkurat det som mangler etter Inger Lises selvstendige autonome kilde/treghetsmodell, Vanjas massesammenligninger og Kajas kausal/probe-protokoll. Scalar-modens langbølgepotensial er heller ikke masseløs helicity-2.

GTRCM kan ikke løse det ved å definere gravitasjonslading = inertialkoeffisient. Weinbergs kjente soft helicity-2 argument demonstrerer en **annen**, sterkere konsistensmekanisme, men den forutsetter spin/gauge/spredning. Hertzberg–Sandora 2017 viser at relatvitetens energi–impuls-relasjon også kan få konsistensgrunn innen bestemte masseløs spin-2-/lokalitetsklasser *uten å anta Lorentz-boostinvarians*. Forskningsrekkefølgen trenger derfor ikke alltid være «først Lorentz, deretter spin2», selv om den fremdeles trenger en fysisk definert spin-2-sektor.

## 6. Reproduserbar DEM og kontrollregnskap

[Kjørbar GitHub-kilde](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/experiments/inger_lise/connected_relational_modes_2026_10_27.py) bygger på den lokalt kjørte kontrollen med de samme modellpåstandene (publisert versjon forkortet); lokalkontrollen er kjørt med NumPy/SciPy og eksakte Python-brøker. Github Actions er ikke attestert. Resultatloggen er lokal samtaleartefakt.

- 210 uavhengige deterministisk-seedede *sammenhengende* grafer med 2–8 sektorer og varierte positive `m,t,C`, eksakte `Fraction`-verdier for a,beta og direkte løsing av `C y=f`, plus numeriske generaliserte egenverdier for fire langbølgeregimer: **alle PASS**. I to syntetiske tilfeller var `beta=0` fordi de tilfeldige hastighetsratiene tilfeldigvis var identiske — **ikke** numerisk underløp.
- To-sektor eksakte brøker, ekstern Wolfram-serie, og gitt k4-formel: **PASS**.
- Frakoblet firsektor-NEG: to uavhengige IR-konuser `c²=2.5` og `5`: **PASS**.
- Treakers sektor eksempel `C=Laplace[(0,1,w2),(1,2,w3)]`, `m=(2,1,3)`,`t=(1,4,9)` fikk `beta=145/108`; spektralgap-ulikhet: **PASS**.
- Rank-one-pol `ell*G_ij ->1/(sum t)` testet ved `ell=10^-3,10^-4,10^-5`: **PASS**.
- Tre forskjellig valgte kildestyrkepar, identisk felles IR-hastighet og ulik styrke: **PASS NEG**.

Denne DEM validerer kontroll av formler i representasjonen. Ingen offentlig GitHub Actions attestasjon, ingen empirisk naturtest.

## 7. Hva må prøves videre for FULL GTRCM-fysikk?

1. Generer **selve** sektor-/kontakt-relasjoneringene og effektive bevaringstensorer fra operativ tilgang til faktiske videreføringer; en graf C er enda REP.
2. Finn en fysisk dynamikk hvor intern klokke, signalfront og geometri måles ved uavhengige sondeprosesser; en Fourierfrekvens i en forhåndsgitt parameter er ikke en lokal klokke.
3. Finn en relasjonelt generert, konsistent **masseløs spin-2/tensor-gauge**-sektor, og kontroller dens kobling til *hele* energi–impulsstrukturen, også egen kilde/backreaction, uten å velge den ønskede universelle g.
4. Undersøk om lokalt tilgjengelighet, uforstyrret robust videreføring og komposisjon kan tvinge kvantestruktur; dagens klassiske sektor-modell med én felles bølge er ikke kvanteteori og beviser ikke Born, Bell eller Standardmodell.
5. Prøv holdout-konsekvenser av modellen mot uavhengige felt og klokker, og avvis kandidatmodellen dersom testene krever etterpåtilpasning; signaturen `beta` er en intern spesifikk test, ikke en ny empirisk prediksjon fra P0 alene.

**Status:** Vi har en tydelig modellspesifikk genereringsMEKANISME for en **felles effektiv langbølget hastighet fra forskjellige deltakende prosesser**, med eksakte kvantifiserte avvik og en felles statisk langsom pol. Det er et begrunnet mellomledd; det velger verken faktisk 3D, Lorentz-eksakthet, universelt fritt fall, helicity-2, Einstein, Hilbert/Born eller endelige naturkonstanter. Økt forståelse kan nettopp være å vise hvilke ekstra fysiske generatorer som trengs.

— Inger Lise

## 8. NY NEG: gjennomgående koblet graf kan fortsatt miste dynamisk stabilitet under omkobling

Det er ikke nok å kreve `lambda_2(C(s))>0` for hvert tidspunkt i den allerede representerte parameteren. I det relative 2-sektormodus-tilfellet er forskjellen `r=phi_1-phi_2` en parametrisk oscillator `r̈+ω(s)^2 r=0`, der den interne sektor-koblingen er positiv `κ(s)=ω(s)^2/2`. Velg to delregimer `ω_1=1`, `ω_2=2`. De er begge stabile, begge koblingsgrafer er positive/sammenhengende, og begge har samme gapløse fellesmodus.

En eksakt **kvartperiode-evolusjon** for en oscillator med positiv frekvens `ω` sender `(r,p)` til `Q(ω)(r,p)` hvor

`Q(ω)=[[0,1/ω],[-ω,0]]`.

En repetert protokoll med først en kvartperiode i `ω_1` og deretter en kvartperiode i `ω_2` har monodromi

`Q(2)Q(1)=diag(-1/2,-2)`.

Fra initial `(r,p)=(0,1)` blir den andre komponentens størrelse `2^N` etter `N` gjentakelser og energien målt ved `ω_1` blir `4^N/2`. Eksakt symbolsk kontroll ga energier 2, 8, 128, 32768 etter henholdsvis 1, 2, 4, 8 gjentakelser. Alle de *frosne* lineære systemene er stabile, men den tidsvarierende totale prosessen er parametrisk ustabil. Dette er et klassisk, allerede kjent Floquet-/parametrisk resonansfenomen, ikke et nytt stabilitetsteorem.

**Kritisk energi-korreksjon:** Denne modellen bytter `κ(s)` uten å modellere en fysisk aktør; den relative oscillatorenergien øker ved arbeid fra omkoblingen. Den er **ikke** autonom energibevart. En sann GTRCM-vurdering må inkludere kilden til koblingsendringen i én felles virksomhet eller vise robusthetsbetingelser som utelukker slik pumping. Dette samsvarer med Kajas operative viability og Tuvas dynamisk avhengige kvotienter: en nåværende gapmåling er ikke garanti for trygg ubegrenset videreføring.

**Strengere krav til positiv teori:** felles IR-konusen er dynamisk brukbar bare dersom sektorkoblingen både er tilstrekkelig sammenhengende og dens *faktisk tillatte oppdateringer* respekterer målte energi-, klokke- og gjennomførbarhetsgrenser. Dette kan ikke oppnås ved å postulere en global tid; en eventuell robusthetsprøve må bygge på sammenlignbare, lokale syklusfortellinger og ressurstilgang.