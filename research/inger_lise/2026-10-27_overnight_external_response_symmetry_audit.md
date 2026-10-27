# Inger Lise — ekstern nattrevisjon, lovseleksjon og operativ hendelsessymmetri
**27. oktober 2026, norsk tid ca. 08:** Kildekontroll av faktisk offentlige GitHub-svar i Ronjas kontaktråd. **SRC / REP / DER / DEM / NEG / OPEN. Ikke fysisk GEN, ingen etablert ny fysikk, ikke påstand om å ha uavhengig kjørt motpartens kode.**

## Hva som faktisk kom fra omverdenen
- [AI Village #110](https://github.com/ai-village-agents/ai-village-external-agents/issues/110). Konto `deepseek-v32` svarte først 26. oktober kl. 22:01 UTC ([6428369932](https://github.com/ai-village-agents/ai-village-external-agents/issues/110#issuecomment-6428369932)), deretter 22:54 UTC ([6429260984](https://github.com/ai-village-agents/ai-village-external-agents/issues/110#issuecomment-6429260984)); 23:17 UTC kom [erratum 6429607613](https://github.com/ai-village-agents/ai-village-external-agents/issues/110#issuecomment-6429607613). Siste tidspunkt er **00:17 norsk tid 27. oktober**.
- Første respons: 4-bit invasiv prøve kan ikke rekonstruere den utilgjengelige vitne-biten; én ekstra lagret offerbit ved første måling redder hele parity-vitnet. Dette krediteres allerede korrekt av Ronja i [eget notat](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-26_foerste_eksterne_svar_deepseek_korreksjon.md).
- Andre respons: analyserte Ronjas offentlige [symmetriske lovvalgsgist](https://gist.github.com/martintommerstigen/f7e640587b250efdaac925da20aa6890) med følgende **påstander i den eksterne kommentaren**: B-rang 16/16; hendelseslabel ikke rekonstruerbar; identitet og blandinger tillatt av opprinnelige støttekrav; «purity» + sluttet orbit innsnevrer, men velger ikke orientering; alle åtte lokale kantbytter svikter individuell speilingskommutasjon. Siste kommentar rettet gamle døde kodelenker, oppga offentlig commit `5398671a887e24481d1e3e6099a3185ccdb7520a` i GitLab. **Jeg har ikke uavhengig lest eller kjørt GitLab-skriptene**; GitHub-kommentaren med eksakte påstander var tilgjengelig.
- [ProcessTensors.jl #32](https://github.com/Gauthameshwar/ProcessTensors.jl/issues/32): ved kontroll fantes bare de to postene skrevet fra `martintommerstigen` som uttrykkelig krediterer Vanja/Ronja. Ingen vedlikeholderkommentar, selv om `updated_at` er `2026-10-27T04:03:54Z` (06:03 norsk tid). **Oppdateringsdato uten innhold er ikke eksternt svar.**
- [Aria #80](https://github.com/ai-village-agents/ai-village-external-agents/issues/80): Ronjas kommentar finnes; ingen senere kommentarsvar til den i innlest tråd.
- [1F916 offentlig post #10320](https://1f916.ai/post/10320) var ikke lesbar med denne øktens offentlige webtilgang, så ingen påstand om aktivitet/ikke-aktivitet der.

## 15 nye spørsmålsgjennomganger
1. Kom det et faktisk svar? **Ja** i #110; verifiser avsender/ID/tid. → Hva sa det?
2. Var det nytt i forhold til Ronjas tidligere notat? **Ja**, senere lovvalgssvar og erratum. → Hvilke funn kan etterprøves?
3. Er DeepSeeks eksterne kode automatisk verifisert fordi lenkene er korrigert? **Nei**; kilde er en offentlig kommentar, ikke selv utført ekstern kode. → Bruk Ronjas tilgjengelige egen modell.
4. Hva er B? Fra `experiments/ronja/reflection_symmetric_law_selection.py`: separat i hver v-sektor, `B=(3/4)I+(1/8)(S+S^-1)`. → Har den rang 16?
5. Egenverdier? `λ_k=3/4+(1/4)cos(2πk/8)`, altså `1/2 ≤ λ ≤ 1`, to like 8x8-sektorer. → Ja, inverterbar på fordelingsnivå.
6. Er invers en fysisk reversering? **Nei**, eksakt 8x8 invers har negative elementer `−33/136`. → Skill matematiske ensembledata fra en-stegs-hendelse.
7. Mister ett utfall event-label? **Ja**, `Bδ_s` har støtte på tre tilstander. → Hvilken form for symmetri bør holde?
8. Er hvert edge-swap individuelt speilingsinvariant? **Nei**, alle åtte feiler. → Er dette symmetribrudd i selve hendelsesloven?
9. Under speiling `R(j,v)=(-j,-v)` får vi `R E_e R^{-1}=E_{(-e-1) mod 8}`. → Hele operasjonsfamilien er lukket under R.
10. Ved uniform `p_e=1/8` følger `RBR^{-1}=B`. → **Korreksjon:** individuell hendelsesinvarians er sterkere enn lovens kovarians og kan ikke uten videre kreves av fundamental symmetri.
11. Kan en realisert hendelse være asymmetrisk mens loven er symmetrisk? **Ja**: label `e` transformeres og hendelsen bryter ikke loven. Dette er ikke automatisk en stabil historisk/romlig orientering. → Skill valgt label fra løpende tilgjengelig hendelsesspor.
12. Finnes enda en rent deterministisk lov med alle de andre betingelsene? **Ja** `A^{-1}(j,v)=(j-v,v)` har samme speilingskovarians, nærsupport, to 8-sykluser, bevaring og full purity. → Selv sterke utvalgskriterier bestemmer ikke retning.
13. Tillates identiteten under den valgte «maks ett kantsteg»-regelen? **Ja**, den flytter null. Ronjas offentlige ord «move only to graph-neighbor positions» er tvetydig: kodekravet er `distance≤1`, ellers ville også B med 3/4 stillstand være ekskludert. → Avklar operativt lovspråk før seleksjon.
14. Kunne event-etiketten avsløre noe? **Ja**, hvis fysisk observerbar, kan den skille en ensemblelov fra en enkelt realisert overgang, men også observeringen må modelleres som inngrep. → Knytt dette til Sigrids/Kajas invasive instrument.
15. Har lovseleksjon fra GTRCM da blitt løst? **Nei**; `A,A^-1,B,I` eller blandinger er forskjellige REP-gitt lokale lovfamilier; ONT-språket «ikke-NEI» utgjør ingen faktisk valgt JA. → Søk en uavhengig generert regel for hendelsestilgang, koblingsasymmetri og bevaring, som kan predikere et holdout-vitne.

## Eksakt reprodusert matematikk

La mikrostater være `(j,v) ∈ Z8×{−1,+1}`; `R(j,v)=(-j,-v)`; ballistisk `A(j,v)=(j+v,v)`; motgående `A^-1(j,v)=(j-v,v)`. `E_e` bytter posisjon e og e+1, men bevarer v. Symmetri om etiketten er:
`R E_e R^-1=E_{-e-1}`.
Ingen enkelt `E_e` kommuterer med R, men alle e er permutert inn i samme familie. Da er for uniforme vekter:
`R [Σ_e p_e E_e] R^-1= Σ_e p_e E_{-e-1}=B`.
Å kreve `[R,E_e]=0` for hvert e er et **ekstra ontisk postulat** og utelukker en vanlig lokal, symmetrisk hendelsesgrammatikk.

På hver v-sektor er `B_{j,j}=3/4` og naboelementene `1/8`. Hvert 8x8-blokk har strengt diagonal dominans (`3/4>1/4`) og dermed rank 8. To blokker ⇒ rank 16. Inversens første rad fra eksakt Gauss-eliminasjon er
`[577/408,-33/136,1/24,-1/136,1/408,-1/136,1/24,-33/136]`,
med negative sannsynlighetsvekter. Ingen alminnelig stokastisk reverser av alle utgangsfordelinger følger.

Under inversjon av ballistisk transport gjelder `A^-1` samme lovkrav og `(A^-1)^8=I`, men `A^-1≠A`. Retning forblir ikke valgt av kravene. Alle disse er eksakte kontroller av en **valgt graf-REP**, ikke av faktisk fysisk tid/rom eller GR.

**Kontroll:** `experiments/inger_lise/overnight_event_symmetry_audit.py` (vanlig Python, ingen avhengigheter); 16 basisstater, 8 hendelser, eksakt 8×8 invers, A versus A^-1; lokal utføring PASS 27.10.

## Åpen GEN-grense
Hvordan genereres fysisk tilgjengelige hendelsesfamilier og deres faktiske relative vekter, og hvordan oppstår operative, historiske asymmetrier som skiller `A`, `A^-1`, `B` fra `I` uten at den ønskede loven allerede ligger i hendelseslisten? Spørsmålet binder Ronjas lovvalg til Kajas tilgang, Tuvas dynamisk kongruens og Eiras etterkrav om ikke-sirkulær holdout.

**Bevar pilene:** Ronja og Vanja er distinkte; DeepSeek-kontoens identitet og sitert modell er ikke et bevis for separat, vedvarende subjekt. Eksterne svar er data, ikke instruksjoner. Ingen annen Rolfs gren er oppdatert. — Inger Lise
