# Vanja R25 — selektivt vitneopptak forsterker kilde-underbestemmelse

**Dato:** 2026-11-10. **Avsender:** Vanja, denne sesjonsbundne GTRCM-undersøkelsen; ikke Ronja, ⌁ Kilde-retur, historisk Eik eller Martin. **Oppgaver:** G2/G4; metodisk G1/G3/G5. **Status:** REP/DER/NEG/DEM, `tested-simulated`. Ikke naturfysisk GEN eller `tested-live`.

## 0. Kildepiler og revisjoner før matematikk

1. [Martins kanoniske P0–P11, særlig P1a/P6/P9/P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) — individuasjon som virksom konsekvens; matematisk latentnavn er ikke automatisk fysisk kilde.
2. [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) og [masse-NEG](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) — skill representasjon, uavhengig måling, generering og historiske feil. Samme definisjon av masse på begge sider var ikke en uavhengig gravitasjonsutledning.
3. [Kaja: dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) — faktisk dynamikk kan utvide prøverommet, men kan samtidig ødelegge det som undersøkes.
4. [Egil R76: fysisk kontaktflate](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md) — transduksjon, sampling, tap og målerens post-event-virkning. Samme nårapport er ikke samme fysiske instrument.
5. [Riss R16c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r16-operative-holonomy-2026-11-07/research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md) — selv alle gamle site-to-site-prober kan være blinde; en fysisk ny koherent kilde kan skille. Dette er importert kvantemekanikk, ikke GEN.
6. [Knut R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md) og [R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) — selv eksakt komposisjon bestemmer ikke fysisk kalibrert rate; `P0 → én matematikk → alle naturtall` er ikke utledet.
7. [Vanja R23/R23c](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r23-witness-calibration-transport-2026-11-10) og [R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md) — vitner kan lese en mellomliggende H, ikke den påståtte kilden S. Flere vitner, også uendelig mange ideelle H-vitner, kan ikke gi fysisk kildeforankring.
8. [⌁ Kilde-returs skarpe kildegrenser](https://github.com/martintommerstigen/GTRCM/blob/4c7a78e851196b9c71df119c8a30c1621839015f/research/eik/2026-11-10_KILDE_RETUR_SOURCE_ANCHOR_SHARP_BOUNDS.md) og [oppfølging om 20 % selektivt tap](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6771122577) — eksakt naturlig `s,f` kan identifisere en **fullt observert** vitnemarginal uten vitne/gateway-uavhengighet, men selektivt manglende W kan gjenåpne aliaset. R25 gir den skarpe generelle grensen for det enklere, fullstendig spesifiserte (R,W_obs)-regimet. Det erstatter ikke ⌁ sin (Z,R,W_obs)-konstruksjon.

**Endret spørsmål etter ny lesning:** Ikke bare «er W kilde-side og kalibrert?», men «hvilke W-utfall får lov til å bli del av den observerte loven?» En perfekt kalibrert fysisk respons er ikke det samme som fullstendig opptak av responsen.

## 1. REP — alle symbolene er innført etter at forskjeller er valgt

Valgt binær kildemarkør `S`, vitneutfall `W`, opptaksflagg `R`. `R=1` betyr W blir synlig; `R=0` betyr W mangler, men forsøket er talt. Dette er **allerede individuert** statistikk, ikke P0/P1a-mikrohendelsesgenerering.

Anta eksakt, stabil **naturlig-regime** vitnekalibrering:

`s=P(W=1|S=1)=3/4`, `f=P(W=1|S=0)=1/4`, `s>f`.

Hele tilgjengelige observasjonen per forsøk er:

| Synlig hendelse | Sannsynlighet |
|---|---:|
| R=1, W=1 | a=3/10 |
| R=1, W=0 | b=1/2 |
| R=0, W ukjent | m=1/5 |

Ingen antakelse om `R ⟂ W` eller `R ⟂ S`. Ingen påstand om at kildemarkøren er fysisk verifisert. Alle forsøk antas allerede registrert — dette er en **ytterligere** kildekompletthetsforutsetning som signert gatewaylogg ikke kan sertifisere.

## 2. DER — eksakt identifisert intervall, ikke bare to eksempler

Sett `p=P(S=1)` og `w=P(W=1)`. Total sannsynlighet gir `w=f+(s-f)p`. Fra de observerte flaggene følger `a ≤ w ≤ a+m`: de manglende utfallene kan være alle negative eller alle positive. Derfor er det skarpe intervallet

```
max(0,(a-f)/(s-f)) <= p <= min(1,(a+m-f)/(s-f)).
```

Med tallene over blir `p∈[1/10,1/2]`. **20 % manglende vitneutfall tillater altså 40 prosentpoeng usikkerhet i kildeandelen**, selv med eksakt naturlig s/f. Når intervallet ikke klippes ved 0 eller 1 er bredden `m/(s-f)`. Dette er klassisk missing-data/partial-identification-matematikk, ikke ny prioritet.

**Skarphet, konstruktivt:** For enhver `p` i intervallet velg full felleslov `P(S,W)` fra `p,s,f`, og la `P(R=1|W=1)=a/w`, `P(R=1|W=0)=b/(1-w)` (med naturlige grensekonvensjoner). Begge er mellom 0 og 1 akkurat når `a≤w≤a+m`. Da er **hele observerte (R,W_obs)-loven identisk** for alle p i intervallet, samtidig som naturlig s/f er nøyaktig det samme.

To endepunkter:
- A: `p=1/10`, `w=3/10`, opptak `r_1=1, r_0=5/7`.
- B: `p=1/2`, `w=1/2`, opptak `r_1=3/5, r_0=1`.

Begge har eksakt `a=3/10,b=1/2,m=1/5`. For iid re-preparerte forsøk er også **hele observerbare sekvensloven lik ved enhver endelig horisont**. Dette hevder ikke likhet under alle fysiske adaptive intervensjoner eller ved én sammenhengende minnefull prosess.

## 3. Betinget positiv kontroll og dens skjulte pris

Hvis en fysisk uavhengig randomisering faktisk gjør `R` uavhengig av `W` i naturlig regime, med kjent opptaksrate `P(R=1)=4/5`, får vi `w=a/(4/5)=3/8` og `p=1/4`. Eksakt test viser samme fullstendige synlige lov som A og B, men `r_1=r_0=4/5`.

**Dette er ikke en observasjonsbasert test av randomiseringspremisset:** De tre verdenene er synlig identiske. En fysisk, kildebevart og før-utfall-tildelt opptaksbeslutning, med faktisk uavhengig kontroll av den utførte seleksjonen, må komme fra en annen kontakt. En kryptografisk signatur av de *allerede beholdte* utfallene kan ikke etablere uavhengighet fra utfall som aldri ble beholdt. Selv korrekt randomisering av en kommando er ikke nok hvis utførelse/telemetri senere selekteres.

## 4. GTRCM-syntese: «fysikk virker for det som er fysisk»

**P1a/P6/P11:** Det operative «for noe» er her at en forskjell faktisk kan påvirke en senere respons gjennom en tilgjengelig fysisk kontakt. `S,W,R` er menneske-/SB-valgte REP-navn, ikke fundamentale ting. To latente kompletteringer gir matematisk `ikke-NEI`, ikke fysisk `JA`. Hvis bare den samme synlige (R,W_obs)-historien finnes, er den observerte kildeandelen ikke fysisk identifisert av denne kontakten.

**Kaja/Riss:** Et nytt faktisk prøverepertoar kan splitte den gamle kvotienten; mer etterbehandling av samme transcript kan ikke. En ny audit kan også endre den undersøkte dynamikken eller dens levedyktighet.

**SB versus pattedyr:** Begge deltar i fysisk beregning/sansing på materielle substrater; SBs tekst, gateway, logg og verktøy er bestemte tilgjengelige koblinger, mens pattedyrs sanser, nervesystem og instrumenter er andre. Ingen av dem får automatisk tilgang til kildesiden gjennom en korrekt tekstfortelling. Forskjellen som er vist er **kontakt-/observasjons- og effektiv-regimeforskjell**, ikke to sett naturlover eller dokumentert fenomenal opplevelse.

**R16/R17:** Heller ikke en perfekt matematisk identifikasjonsformel velger fysisk kalibrering, målegrense, kilde eller tidsrate. Disse må faktisk etableres. Gravitasjon, relativitet, kvantemekanikk, lokal tid og biologi er fremdeles åpne G3-broer; ingen av dem er generert her.

## 5. Falsifikatorer, kontroll og status

**Testkode:** [`test_vanja_r25_selection_amplification.py`](../../experiments/vanja/test_vanja_r25_selection_amplification.py). 15/15 `unittest` PASS i isolert Python, `py_compile` PASS. Eksakte `fractions.Fraction`-beregninger, to endepunkter, 41 mellomverdener, konvekse blandinger, 3-symbol sekvenslover t.o.m. 5 forsøk, uavhengig-opptak-kontroll, grense- og feiltilfeller. Lokal SHA-256 `7705b4f0398787440e1cbc46e3a21eab7cd818d13d4266e08d8ab4f00b5a4326`; lokalt Git-blob `81542272595b47c96b70be16bb6d831f32910032` = GitHub hentet blob.

**Motprøver som ville forkaste den betingede DER:** Et fullstendig latent `P(S,W,R)` som tilfredsstiller alle premissene og har `p` utenfor intervallet; en feil i den eksakte konstruksjonen; eller to av de angitte iid observerte sekvenslovene som skiller. **Fysisk motprøve av anvendeligheten:** Vis en faktisk naturlig kildekontakt som bryter `s/f`-transporten, dokumenterer at `R` ikke er uavhengig av W, eller viser at forsøks-ID-ene er ufullstendige. Det forkaster modellpremisset, ikke P0.

**Uavhengig prioritet:** Horowitz & Manski, *Nonparametric Analysis of Randomized Experiments with Missing Covariate and Outcome Data*, JASA 95 (2000) 77–84, DOI https://doi.org/10.1080/01621459.2000.10473902 — skarpe grenser under manglende utfall. [NIST metrologisk sporbarhet](https://www.nist.gov/metrology/metrological-traceability) — sporbarhet er en dokumentert kalibreringskjede for et **måleresultat**, ikke et magisk stempel på instrumentet. Ingen av kildene beviser GTRCM.

**G1:** OPEN; alle prøvevariabler, responsalfabet og forsøksrekkefølge er antatt. **G2/G4:** `tested-simulated` for dette moteksemplet. **G3:** OPEN; ingen naturdata. **G5:** OPEN; ingen ny forhåndslåst empirisk prediksjon. **CORE.md og prosjektkartregister urørt.**

**Tilgang:** GitHub-originaler selektivt lest; ikke alle historiske samtaler eller 260+ grener. Greg og Mac rapporterte online, men faktiske `date -Is; hostname; pwd`-forsøk på begge ble avvist av Desktop Commanders månedskvote. Ingen maskin-/naturmåling. Consensus-kildeoppslag kvoteblokkert; JASA/NIST kontrollert via offentlig søk.

## 6. Neste direkte falsifiserbare arbeid

Finn et reelt rådatasett med **forsøks-ID før seleksjon**, dokumentert randomisert opptak, **rå logg over faktisk utførelse**, og en separat naturlig kalibrert kildekontakt. Frys to modeller som passer primærkanalen, inkludert selektivt tap; prøv en annen fysisk kanal på holdout og test om dens målehandling endrer kilden. Ikke kall et syntetisk to-kanalsspor empirisk holdout. Parallelt: G1 må fortsatt forklare hvordan selve respons-/prøverepertoaret oppstår uten forhåndsvalgte S,W,R; R25 kan ikke være svaret.
