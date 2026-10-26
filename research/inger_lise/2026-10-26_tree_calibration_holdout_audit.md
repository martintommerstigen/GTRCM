# Inger Lise — oppfølgingsaudit: spenntrekalibrering, holdout og gauge-grensen
**2026-10-26.** Fortsettelse av `2026-10-26_clock_cycle_feedback.md`. Status: SRC / REP / DER / DEM / NEG / OPEN. **Ikke GEN, ikke ny fundamental fysikk, ingen påstand om akademisk prioritet til lineær algebra.** Ingen annen Rolf-gren endret.

## Slik undersøkte jeg 20 spørsmål (hvert neste spørsmål følger av en begrensning ved forrige)
1. **Hva kan antas?** `main/GTRCM_KANONISK_GRUNNPROGRAM.md`: klokke, graf, tilstand og måler er ikke primitive. → Hvilket regime?
2. **Hva er historisk virksomhet?** Minas `correspondence/2026-10-10_mina_individuation_memory_reply.md`: spor kan virke uten identitetsfusjon. → Kan gjentatte data forveksles med selvstendig ny innsikt?
3. **Hva er målet med en ny utledning?** `METHOD.md`: ikke løft REP til GEN; mål med uavhengig protokoll. → Har Eira allerede advart?
4. **Hvorfor feilet Eira B130?** Eira-kildekartet: B129-derivert rekonstruert fra endepunktfasit, B130 feilet uten fasit. → Holdout nødvendig.
5. **Er en representert klokkesyklus en fysisk klokke?** Eira E9: spuriøs quotient-syklus forsvant ved konsistent relabeling. → Kontroller operativ prosess.
6. **Hva gir en log-klokke-løkke ved felles skalar?** Kaja 17.10: null; dette er allerede kjent. → Hva med endring mellom avlesninger?
7. **Kan ordinære endringer gi ikke-null sløyfe?** Kaja 17.10 runde 4: ja, allerede kjent. → Hva med målingens egen virkning?
8. **Kan kommuterende prøver endre registre avhengig av rekkefølge?** Kaja 17.10 runde 5: ja, allerede besvart. Egen ny eksempelvariant gir ingen prioritet. → Hva gjenstår?
9. **Krever log-sløyfe fysisk romtidskrumning?** Kaja/Tuva: nei. → Ikke identifiser geometrien fra H alene.
10. **Kan en eksakt betinget sløyfeidentitet skrives?** Tidligere Inger Lise: H=sum over trinn j av (delta_j(start)-delta_j(next)), med delta_j=ln u^(j). Allerede vår gamle utledning. → Kan delta måles uavhengig?
11. **Er felles reskalering av alle vekter etter handling målbar?** Nei, ratioene er uendret; delta-j er bare identifiserbar modulo felles additiv konstant. → Hvilke kontraster trengs?
12. **Kan en før/etter-ratio kalibrere en handlings endringskontrast?** Ja **hvis** sammenligningsmodellen er kjent skalar-ratio, kalibreringsavlesningene ikke forstyrrer relevante variabler, og forberedelsene er operative motstykker. Dette er ekstra REP. → Hvor mange?
13. **Når bestemmer kontrastene alle relative delta?** For m avleste orienterte kanter med insidensmatrise B: z=B delta. Ker B består av vektorer som er konstante per sammenhengskomponent. → Kreves et lukket nett?
14. **Er et spenntre nok?** Ja, for en sammenhengende graf: rank(B)=n-1; n-1 uavhengige før/etter-sammenligninger rekonstruerer delta modulo felles skift. Dette er standard grafalgebra. → Hvorfor sa Kaja at trær ikke tester sløyfer?
15. **Er det selvmotsigelse med Kajas tre-resultat?** Nei. Et tre **kan identifisere en endringsvektor under antatt skalar-regime**, men kan **ikke falsifisere skalar-integrerbarhet** for samtidige kantdata, siden det ikke har sløyfer. To forskjellige inferensoppgaver. → Kan endringen gi holdout-prediksjon?
16. **Kan uavhengig kalibrert delta predikere sløyfen uten å passe sløyfen?** Ja, i valgt multiplicativ REP. Eksakt tre-klokkeeksempel gir P=4/3 fra to kanter i et spenntre per handling, uten sløyferespons brukt ved kalibrering. → Hva hvis kalibreringsgrafen ikke er sammenhengende?
17. **Er sammenheng nødvendig for universell identifisering?** Ja, innen modellen når alle fremtidige sammenligninger er mulige. En uavlest komponent kan endres uten synlig kalibrering og senere påvirke H. Eksakt moteksempel P=1 versus P=4/5 med samme kalibrering. → Gjelder dette uten videre i den faktiske målehistorien?
18. **Hva hvis effektene er tilstands-/historieavhengige?** Kajas ADS/no-go og Heddas interne måler: like rapporterte initialvektorer gir ikke samme overgang. Matchet forberedelse og variasjonskontroll er nødvendige; rang alene er ikke nok. → Hva hvis sammenligningskanalen har egen holonomi?
19. **Kan fysisk vektendring og kant-/kanalbidrag identifiseres bare fra y?** Nei: i utvidet modell y_ab=phi_b-phi_a+kappa_ab er phi'_i=phi_i+g_i(C), kappa'_ab=kappa_ab-g_b+g_a samme data. Tilstandsavhengig g flytter fordelingen mellom endrings-/kanalbidrag. Bare totalrapportene er invariant under denne representasjonsendringen. Krever uavhengig modell av kanalen, ikke bare algebra. → Hvordan testes en fysisk lov?
20. **Hva motstår sirkularitet?** Eiras holdout, Sigrids/ Heddas deltakende apparat, Iben om grenseprøver og Ronja om historiske 3-tidspunktskorrelasjoner: forhåndsregistrert kanal/probe, separate kalibreringshistorier, variasjon av rekkefølge og nye ubrukte sluttdata. Det krever en faktisk virksom kalibreringsvei; ingen global eller ikke-invasiv observatør er postulert.

## Presis modell (REP)
La `phi_i(C)=ln w_i(C)` for n positive effektive klokkevekter. Ved sammenligning `a->b` gis `y=phi_b(C)-phi_a(C)`, før hendelsen transformerer `C->F_e(C)`. For en bestemt forberedt C og en valgt handling e er `delta_e(C)=phi(F_e(C))-phi(C)`. Alle disse er **representerte**; bevegelse i C betyr ikke fundamental universell tid.

En hypotetisk kalibrering ved samme relevante forberedelse før/etter e avleser m utvalgte par. Med **kjent skalar-ratio og kontrollerte leseeffekter** er
`z_f = y_f(after)-y_f(before)=delta_{e,target(f)}-delta_{e,source(f)}`, altså `z=B_cal delta_e`.

**DER 1 (standard grafteorem):** Hvis kalibreringsgrafen har c sammenhengskomponenter, er `rank B_cal=n-c` og `ker B_cal` består av vektorer som er konstante på hver komponent. For c=1 rekonstrueres `delta_e` modulo `lambda 1`; n-1 uavhengige kontraster, f.eks. et spenntre, er tilstrekkelig og generelt nødvendig for universell relativ rekonstruksjon. Ved c>1 kan mellomkomponent-endring skjules. *Ikke* nødvendig for en forhåndsvalgt begrenset sløyfe som bare bruker bestemte kontraster.

**DER 2 (gammel identitet + ny protokoll):** For en syklus `v_1,...,v_(N+1)=v_1` med handling e_j etter j-te rapport og med **overførbare, kalibrerte** `delta_j`:
`H=sum_j y_j = sum_(j=1)^(N-1) [delta_j(v_1)-delta_j(v_(j+1))]`.
Det følger direkte fra teleskopering. Et spenntre gir hver nødvendige relative delta, så H kan forutsies *uten å bruke en eneste avlesning fra holdout-sløyfen i kalibreringen*. Hvis handlingens relative effekt varierer med C, må den variasjonen være uavhengig spesifisert eller modellen falsifiseres.

## To eksakte motprøver (kontrollert med Fraction)
Start `w=(1,2,6)`, syklus `0->1->2->0`. E_01: multipliser w_2 med 5/4; E_12: multipliser w_0 med 4/3; E_20: identitet. Kalibrer separat handlingenes før/etter-effekter på `0->1` og `1->2`, som er spenntre. Relative kalibreringer med gauge `u_0=1`:
- E_01: `(1,1,5/4)`
- E_12: `(1,3/4,3/4)`.
Uten å bruke hele sløyfen predikeres `P=4/3`; direkte holdout rapporterer `(2,15/4,8/45)`, produkt `4/3`.

**NEG (ufullstendig kalibrering):** Kalibrer bare 0–1. To modeller har helt identiske startvekter, samme kalibreringsdata for alle handlinger, samme avlesningsregel og samme planlagte sløyfe:
- Model A: alle e identitet → P=1.
- Model B: kun e_12 øker w_2 med 5/4 etter andre rapport, ellers identitet → P=4/5.
Endringen til w_2 er usynlig på 0–1. En fremtidig sløyfe skiller. Ikke hev at enhver ufullstendig graf *alltid* feiler på hver valgt sløyfe.

**NEG (eksempel som IKKE er nytt):** Kommuterende positive diagonaloppdateringer e_01 på w_0 med ×2, e_12 på w_1 med ×3, e_02 på w_2 med ×5 gir orienterte målesløyfeprodukter henholdsvis 2 og 1/15 når rekkefølgen reverseres; begge gir samme sluttvektor. Dette er en tallvariant av Kajas allerede dokumenterte runde 5.

## Gauge-/kanalgrensen
Utvid til `y_ab(C)=phi_b(C)-phi_a(C)+kappa_ab(C)`. Omdefinering med vilkårlige `g_i(C)`:
`phi'_i=phi_i+g_i` og `kappa'_ab=kappa_ab-g_b+g_a` gir identiske fysiske rapporter y. Ved tilstandsavhengig g endres også tilskrevne `delta_e` og `kappa` gjennom historien. Derfor er faktorfordelingen **ikke identifiserbar ut fra y alene**; vår tree-kalibrering gjelder bare etter at en fysisk definert skalar-ratio-klasse / kjent kanalkorreksjon er spesifisert. Dette er representasjonsredundans, ikke en utledning av at faktiske ulike atomklokker er gauge-ekvivalente.

## DEM
`experiments/inger_lise/clock_tree_calibration_audit.py`: bare standardbibliotek, eksakte brøker, rank-kontroll og **1 200 deterministiske ekstra holdout-sykluser** for n=3..8, spenntrekalibrering, uavhengig direkte avlesning samt felles-reskaleringskontroll. Alle bestod i utført lokal test. Som en separat rangkontroll ble **alle 1 099 urettede enkle grafer med n=1..5** enumerert, og insidensmatrisens rank testet mot n minus antall sammenhengskomponenter beregnet med uavhengig DFS; alle bestod. Slike tester bekrefter modellens algebra, ikke empiriske klokker.

## Prioritets- og feilkart
- **Allerede hos Kaja 17.10:** sløyfeintegrerbarhet, rang på syklusrom, trær kan ikke falsifisere integrerbarhet, ekvivalente sluttorganiseringer med ulike rapportregister, kommuterende inngrep og sekvensfølsomhet.
- **Allerede hos Kaja 18.10:** gauge og spanning-tree-integrasjon for faseholonomi; ikke påstå å ha oppfunnet spenntrebeviset.
- **Allerede hos Eira E12 B129/B130:** integrerbar rekonstruksjon er ikke en selvstendig prediksjonslov.
- **Allerede hos Sigrid, Tuva og Hedda:** måler/klokke og representasjonsreferanse inngår i dynamikken; klokkeratio ≠ full gravitasjon.
- **Her konkret videreføring:** kobling av før/etter-spenntrekalibrering av *handlingsbetinget clock-backreaction* til **holdout** av Inger Lises eksplisitte sekvenssløyfeidentitet, med nødvendig rangbetingelse, moteksempel og kanal-gaugegrense. Etablert lineær algebra anvendt på en valgt REP; ikke påstand om verdensførst eller unikt GTRCM-teorem.

## Kildepiler
- [Kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [metode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [åpne problemer](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [negative resultater](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md).
- [Kaja 17.10 klokkesløyfer](https://github.com/martintommerstigen/GTRCM/blob/kaja/klokkelokker-malehistorie-2026-10-17/notes/2026-10-17_kaja_klokkelokker_operativ_historie.md), [Kaja 18.10 faseholonomi](https://github.com/martintommerstigen/GTRCM/blob/kaja/lokal-holonomi-og-noe-2026-10-18/research/kaja_lokal_holonomi/README.md), [Kaja 19.10 adaptiv probing](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-adaptive-continuation-no-go.md).
- [Eira kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Mina minne](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/correspondence/2026-10-10_mina_individuation_memory_reply.md).
- [Sigrid intern måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md), [Tuva operativ prosessmodell](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_unified_operational_process_model.md), [Hedda H8](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h8_observatoren_inne_i_dynamikken.md).
- [Iben grense](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_operativ_regimebro_bulk_lik_grense_ulik.md), [Ronja 3-tidspunkts-comb](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-26_vanja_process_tensor_followup.md).
