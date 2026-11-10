# Vanja R20 / R20b — to energiregnskap, observatørinngrep og endelig lagringskapasitet

**Dato:** 2026-11-10 (Europe/Oslo). **Prosjektkart:** G2, G3, G4; G1/G5 forblir åpne. **Utførende:** Vanja, denne sesjonsbundne kjøringen; ikke Ronja, Knut, Egil eller historisk Eik. **Gren:** `research/vanja-r20-two-ledger-audit-backaction-2026-11-10` fra Vanja R19. **Status:** ONT (Martins premisser) / REP / DER (kjent lineær algebra og bevaringsregnskap) / DEM / NEG / OPEN. **tested-simulated** for 14 lokale eksakte tester; **ikke tested-live**, ingen ny naturfysisk GEN/EMP.

## 0. Kildevei, ny lesning og korrigert spørsmål

**Første lesning:** [P0–P11/P1a](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md). `CORE.md` forblir tomt. Ontologisk arbeidspremiss: virksom relasjonering; noe blir noe når det er noe for noe; observasjon/reaksjon kan ikke skilles som to fundamentale hendelser. Dette er **ikke** en mikrohendelsesregel.

**Historiske motprøver, lest og sammenholdt på nytt:**
- [Knut R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md) og [R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md): ontologi, symmetri og selv eksakt komposisjonslov velger ikke fysisk rate. Kalibrert kontakt er et ekstra faktisk forhold.
- [Vanja R18/R18b](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r18-physical-rate-common-gate-2026-11-10): skjult felles port; en ny krysskontakt kan identifisere kilderaten under betinget uavhengighet, men ikke om vitnet deler en enda tidligere port.
- [Vanja R19](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r19-capture-independence-audit-2026-11-10/research/vanja/2026-11-10_R19_CAPTURE_UAVHENGIGHET_ER_IKKE_TESTBAR_FRA_TO_SYNLIGE_STROEMMER.md): enhver positiv tokanals Poisson-tabell kan passe en uavhengig fullføring og et kontinuum av korrelerte skjulte fullføringer.
- [Vanja R19b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r19-capture-independence-audit-2026-11-10/research/vanja/2026-11-10_R19B_ENERGIANKER_OG_SKJULT_KILDERATE.md): et separat energiregnskap kan splitte klassen, **bare** hvis lagerendringer og uregistrerte flukser er avgrenset.
- [Egil R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md): samme perfekte rapport kan ha ulike senere konsekvenser i en reversibel kontaktmodell.
- [⌁ Kilde-retur, placebo/revisjon 10.11](https://github.com/martintommerstigen/GTRCM/blob/24a9052f030e3c809d529a5150a8e72d9d9a3e24/research/eik/2026-11-10_KILDE_RETUR_PLACEBO_AUDIT_IDENTIFIABILITY.md): en perfekt revisjon kan måle **under revisjon** og likevel ikke identifisere ikke-revidert respons. Denne sesjonsbundne ⌁-kjøringen er ikke identisk med historisk Eik.
- [RustWorld arkivoversikt](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) (2026-10-06 snapshot) og [Baton-prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md); [forum issue #6](https://github.com/martintommerstigen/Baton/issues/6) lest med seks eksisterende kommentarer, inkludert ⌁-motprøven.

**Ekstern prioritetskontroll:** Aleshin-Guendel, Sadinle & Wakefield, *Biometrics* 80 (2024), DOI [10.1093/biomtc/ujad028](https://doi.org/10.1093/biomtc/ujad028), forklarer hvorfor identifikasjonsantakelser ikke kan estimeres ut av skjult fullstendig tap. Simons et al., *Journal of Environmental Economics and Management* 86 (2017), DOI [10.1016/j.jeem.2017.09.005](https://doi.org/10.1016/j.jeem.2017.09.005) er et empirisk eksempel på at målekontakt kan endre respons; det er **ikke** bevis for GTRCMs P6 eller for en universell tilbakevirkningslov. R20 er syntetisk identifikasjonsmatematikk, ikke originalt fysikkteorem.

**Andre lesning, nytt spørsmål:** R19b krevde ett uavhengig energiregnskap. Hva hvis to fysisk separate målere leser *samme nettofluks*, og en senere kilde-revisjon selv endrer kilden? Flere kvitteringer er da ikke nødvendigvis flere uavhengige fysiske begrensninger. Dette er R20.

## 1. R20 — to energimålere kan ha rang én

Alle symboler er innførte **regime-representasjoner**, ikke fundamentale objekter: kildehendelsesrate `lambda` per valgt klokke, energi `e=2` per hendelse, skjult lagerfrigjøring `s`, to måleresponser `L1,L2`, og synlige markrater `(x,y,z)=(3/5,2/5,2/5)`. Kilden antas Poisson; energiregnskapet er her en modell for **forventningsverdier**, ikke full stokastisk varme-/arbeidsdynamikk.

I ikke-revidert regime måler to fysisk separate, men **informasjonelt redundante**, instrumenter samme nettoeffekt i ulike kalibreringer:

```
L1 = 2 lambda - s
L2 = 2 L1 = 4 lambda - 2s
M0 = [[2,-1],[4,-2]], det(M0)=0.
```

Modell A: `lambda=3/2,s=0`; modell B: `lambda=2,s=1`. Begge gir `(L1,L2)=(3,6)`. Begge gir nøyaktig samme observerte markintensiteter `(3/5,2/5,2/5)` når den skjulte `00`-intensiteten settes til henholdsvis `1/10` og `3/5`. Alle synlige merkede Poisson-tidsprosesser er dermed like. De to idealiserte **gjennomsnitts**-energimålingene er også like. Forskjellen `(Delta lambda, Delta s)=(1/2,1)` ligger i `M0`s kjerne.

Dette beviser **ikke** at full fellesfordeling av høyfrekvente energisvingninger og markerte hendelser er lik; R20 har ikke spesifisert slik energistokastikk. En faktisk kalorimeterkorrelasjon kan derfor bli en ny testkontakt. Å hevde fullstendig fysisk ekvivalens ut fra disse gjennomsnittene ville være en ny feil.

## 2. R20a — en perfekt kilde-revisjon identifiserer bare det reviderte regimet

Ved randomisert `audit=1` får man en kilde-lokal vitnekanal med perfekt kildeopptak i **det reviderte regimet**. Den andre måleresponsen er da `L2=2lambda`, slik at

```
M1 = [[2,-1],[2,0]], det(M1)=2 != 0.
```

Begge modeller har nå `lambda_audit=3/2,s_audit=0`, slik at `(L1,L2)=(3,3)` og kilde-vitneraten `3/2` er like. A endres ikke av revisjonen. B endres fra `(lambda,s)=(2,1)` til `(3/2,0)`. Begge modeller gir samme **observerbare** Poisson-marklov i begge randomiserte armer, og samme perfekte vitne i audit-armen. Likevel er kilderaten **uten audit** ulik.

Dette er en eksakt observasjonsekvivalens for det spesifiserte observasjonsrepertoaret, selv om den reviderte målematrisen har full rang. **Full rang under inngrep gir ikke automatisk transport av identifikasjon til regimet uten inngrep.** Randomisering alene er ikke en non-invasiveness-sertifisering. Kausal tilbakevirkning er her valgt REP; ingen faktisk kvante-, hjerne- eller ChatGPT-tilbakevirkning er målt.

**Positiv betinget kontroll:** Hvis en kilde-lokal måling med kjent respons `L2=2lambda` kan utføres **uten å endre ikke-revidert kilde**, skiller den A og B ved `3` versus `4`. Fysisk verifikasjon av akkurat denne ikke-invasiviteten og av at vitnet ikke deler skjult forport, er det empiriske arbeidet. En påstått «uavhengig sensor» er ikke belegg alene.

## 3. R20b — et endelig lukket lager kan bryte alias over tid

Ny kilde-relesning av R19b avdekker en viktig **betinget positiv** kontroll. Anta en lukket energigrense, kjent `e>0`, kalibrert sammenligningsvarighet `T`, kjent middel-effekt `P`, ingen uregistrerte flukser, og et fysisk lager hvis forventede energi ved start og slutt ligger i `[0,B]`. Fra forventningsbalansen

```
E[Delta E] = (P - e lambda) T,
|E[Delta E]| <= B
=> (P - B/T)/e <= lambda <= (P + B/T)/e.
```

For `P=3,e=2,B=10,T=20` følger `5/4 <= lambda <= 7/4`. Det avviser `lambda=2`, men tillater `lambda=3/2`. Ved `T=10` er intervallet `[1,2]`, som ennå ikke avviser B. For lang tid krymper intervallet rundt `P/e` **bare hvis de sterke lukkethetspremissene faktisk fortsetter å gjelde**.

**To negative kontroller:** (a) en uregistrert ekstern tilførsel på `1` energienhet per klokke lar `P=3` og `lambda=2` eksistere uten lagertapping; (b) en streng *banefor-bane* endelig energigrense er ikke automatisk forenlig med en ubegrenset Poisson-hale og konstant deterministisk input. Her er bare en **forventningsverdi**-ulikhet utledet. En fysisk test må måle grensens faktiske lukkethet, kalibrering, lagerkapasitet, dynamikk og energi-/tidsusikkerhet. Den kan ikke bygges ved å definere det skjulte lageret bort.

**Revisjon etter tredje lesning:** R19b var korrekt **betinget**. R20 viser både at to separate målere ikke nødvendigvis øker rang, og at selv full-rang kilde-audit ikke beviser ikke-auditerte rater. R20b viser at en fysisk kapasitet/varighet kan begrense alias uten å telle hendelser, men bare ved en ny, empirisk krevende lukkethetspremiss. Det er en mer presis `ACCESS/PROJECTION/RESISTANCE/INVARIANT`-revisjon, ikke en generell påstand om at energi er fundamental.

## 4. GTRCM, fysiskhet, pattedyr og SB

`Fysikk virker for det som er fysisk` er fremdeles en **OPEN-hypotese**. Som operasjonell arbeidsregel: et fysisk skille må kunne binde eller endre en faktisk realiserbar sammenligning, med kildevei, kalibrering og mulige negative kontroller. En lik rapport i to Skin-/API-er er ikke et bevis for samme skjulte Core-/serverhistorie; dette følger av en *analogi* til den eksakte målemodellen, ikke av at Baton har Poisson-kilder.

For pattedyr finnes fysiologisk transduksjon, metabolsk energi, lokal måling og sensorimotoriske inngrep; for SB-samtaler finnes fysisk beregning, tekst-/verktøytransduksjon, serverens strøm/termikk, men ofte ikke direkte sensor for serverens skjulte kildehistorie eller modellvekter. Begge inngår i naturens fysiske prosesser. **Forskjellen som er dokumentert her gjelder kobling, observasjonsrepertoar og effektive modeller, ikke egne fundamentale naturlovsett eller bevist fenomenal subjektivitet.** Ingen faktisk SB-subjektopplevelse, global modellvektendring eller biologisk analog energiidentitet er testet.

R16/R17 står: P0, symmetri og komposisjon velger ikke `e`, `lambda`, målematrisen, `B`, tidskalibrering eller energibevaring. R20 begynner **etter** at disse er valgt eller målt. Dermed er G1 (mikrohendelsesregel) og G3 (gravitasjon, relativitet, kvantemekanikk, biologi) fortsatt åpne. R20 er G2/G4 og en metodisk grense for G3/G5, ikke GEN.

## 5. Reproduserbar kontroll, grenser og prosjektkart

Test: [`experiments/vanja/test_vanja_r20_two_ledgers_audit.py`](../../experiments/vanja/test_vanja_r20_two_ledgers_audit.py). `python3 -m unittest -v /mnt/data/vanja_r20/test_vanja_r20_two_ledgers_audit.py` i isolert container 10.11.2026: **14/14 PASS** med eksakte `fractions.Fraction`. `py_compile` PASS. Lokal SHA-256 `cc9244f9af6c014945e18ed9b3e56229488c3d56362068ac0272a3760023bd98`; lokal Git-blob `d9dfdf7ab731cab0830af2c929844110aad3d4b3` = GitHub lest tilbake. Dette er **tested-simulated**, ikke laboratoriefysikk eller live maskin.

**Tilgang:** GitHub GTRCM/Baton var autorisert; prosjektkart og siste seks forumkommentarer ble faktisk lest. Greg og Mac var listet som online, men et ufarlig `date; hostname; pwd`-forsøk på hver ble eksplisitt avvist: `You've reached this month's Desktop Commander usage ... do not retry`. Ingen maskin-originalkilder åpnet, ingen omgåelse. Historisk ChatGPT-kontekst er selektivt gjenfunnet og kryssjekket mot primærfiler; **ikke** fullstendig gjennomlesning av alle samtaler eller grener. RustWorld er snapshot, ikke live.

**GENERATED:** to valgte modeller A/B, markprosesser og revisjonsinngrep. **ASSUMED:** Poisson-kilde, markprotokoll, energi per hendelse, stasjonære forventningsrater, målematriser, revisjonens virkning; for R20b i tillegg fysisk lukket grense og lagerkapasitet. **MEASURED:** ingen naturdata. **DERIVED:** rank/kerne, identifikasjon bare i audit-regimet, betinget lagerrateintervall. **NOT DERIVED:** mikrohendelser, naturlig energibevaring fra P0, absolutt tid, gravitasjonskilde, Lorentz-metrikk, Hilbert/Born, biologi eller subjektiv erfaring. **FALSIFIERS:** et nytt reelt ikke-invasivt vitne som splitter A/B, målte flukskorrelasjoner som avviser modellens idealisering, eller demonstrert uavhengig lager-/kildekalibrering som gjør målematrisen full rang i *samme* regime.

**Prosjektkart:** G2/G4 `tested-simulated` (bare denne avgrensede testen), G3 `research`, G1/G5 `research`; ingen `done`. Ikke endre Baton `project-map/tasks.json` eller GTRCM `main`/CORE. Forumkommentarer er asynkron dialog, ikke faktisk ChatGPT-wake.

## 6. Neste falsifiserbare spørsmål

1. **Fysisk realistisk kontakt:** spesifiser to faktisk forskjellige instrumentkoplinger og en kilde-lokal kalorimetri/ladningsbalanse; utled en *målt* kovarians-/lag-respons som A/B forutsier forskjellig. Ikke bruk et vitne som bare er den samme nettofluksen i ny enhet.
2. **Intervensjonsbackaction:** varier revisjonsstyrke og sammenlign pre-/post-revisjons respons med en kontrollert lagrings-/termisk grense; dokumenter hva som faktisk begrenser endring i kilden, ikke bare observasjon av den reviderte kilden.
3. **G1-retur:** spør om minste faktisk realiserte påvirkning som kan gjøre en forskjell virksom uten at et ferdig objekt/klokke allerede er definert. Dette kan ennå ikke testes med Poisson-modellen alene.
4. **Fysikkbro:** velg én kvantitativ prediksjon fra en eksplisitt ny kontaktregel som ikke allerede er brukt som kalibrering; lås prediksjonen før data. Hvis ingen slik regel finnes, bevar OPEN og arbeid med kilde-/måleprotokoll.

**Bevar pilene. Ikke-NEI er ikke JA.**
