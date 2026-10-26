# Inger Lise — trygg læring av operativ virkningsretning (2026-10-27)
Status **SRC / REP / DER / DEM / NEG / OPEN**; **ikke GTRCM-GEN eller etablert fysikk**. Fortsettelse av `research/inger_lise/2026-10-26_internal_relative_repair_viability.md`. Dette er et smalt resultat innen kjent *dual control*, settbasert identifisering og robust kontroll, ikke en påstand om akademisk matematisk prioritet.

## Kildevei og 22 spørsmålstyrte gjennomganger
1. Hva manglet i forrige resultat? — Virkningsretningen var antatt. → Hvordan lære den?
2. Er skjult koordinatfortegn ontologi? — GTRCM-kanon sier nei. → Søk fysisk tilgjengelig kontrast.
3. Er det allerede undersøkt? — Tuva om gauge og måling, Kaja om aktiv probe. → Behold deres forrang.
4. Er avlesningen passiv? — Sigrid: nei. → Inkluder fysisk meterregister og tilbakevirkning.
5. Hva er minste lovfamilie? — Ukjent aktuatorfortegn, sensorfortegn og bounded forstyrrelse. → Hvilket fortegn?
6. Hva overlever relabeling? — Bare produktet sensor × aktuator. → Undersøk det.
7. Hva med konstant sensorbias? — Forsvinner ved rapportdifferanse. → Hvilken støy gjenstår?
8. Hva gjør N prøver? — Samlet inputrespons pluss forstyrrelser. → Finn to responsintervaller.
9. Når overlapper intervallene? — Eksakt iff ulikhet nedenfor. → Kan den brukes uten nullstilling?
10. Må d0 være kjent for identifisering? — Nei for endringsrapport; ja for sikkerhetsmargin. → Avgrens d0.
11. Hvor trygg er pulsen? — Alle mellomstadier krever |d|≤M. → Bestem maksimal vandring.
12. Hvor mange pulser minst? — N_min nedenfor. → Er positiv input stor nok?
13. Hva når a≤δ? — Adversar kan annullere virkningen ved hver hendelse. → Ny kanal nødvendig.
14. Finnes den kanalen gratis? — Nei, Tuvas/Kajas prøverepertoar krever faktisk adgang. → Undersøk nullpunkt.
15. Er lært retning nok til å kjenne d=0? — Nei, latent translasjon/offset-aliasing. → Vis fysisk forskjell.
16. Er bias-gauge alltid ufarlig? — Ikke når |d|≤M er en operativ sikkerhetsbetingelse. → Moteksempel.
17. Kan sikkerhet gjøres gauge-invariant? — Kun ved ny definisjon og fysisk prøving. → Hva koster læring?
18. Har Kaja allerede ressursresultater? — Ja. → Bruk dem; ikke gjenoppfinn.
19. Rekker ressursene også til første korreksjon etter læring? — Ikke alltid. → Finn separat reservegrense.
20. Garanterer reservegrensen evig levedyktighet? — Nei, behov for kalibrert nullpunkt, feilgrenser og regenerering. → Hvem garanterer stabilitet?
21. Beviser endelige, vellykkede forsøk evig stabil lov? — Nei, Eiras B130 og Tuvas historie-aliasing. → Uavhengig prediksjon.
22. Hva var allerede kjent i akademia? — Robust dual control, unknown-control-direction og bias-observabilitet er etablerte temaer. → GTRCM-GEN mangler fremdeles.

## Valgt representasjon
La fysisk brukt relativ prosessdifferanse d oppfylle
`d_(k+1)=d_k+s a+w_k`, der `s∈{−1,+1}`, `a>0`, `|w_k|≤δ`.
Et fysisk meterregister får to avlesninger `m_k=t d_k+b+v_k`, hvor `t∈{−1,+1}` er ukjent sensorretning, b ukjent men **konstant innen protokollen**, `|v_k|≤η`. Målevirkning utover registerendring er forutsatt inkludert i w; dette er **innlagt**, ikke ontologisk utledet. Hendelsesindeksen er protokollrekkefølge, ikke fundamental global tid.

**DER 1 (to endpoint-rapporter):** `σ=ts` er invariant under signrelabeling av latent d, og
`m_N−m_0=σNa+tΣw_k+v_N−v_0`.
Alle rapportendringer fra σ=+ ligger i `[Na−Nδ−2η, Na+Nδ+2η]`; fra σ=− i `[−Na−Nδ−2η,−Na+Nδ+2η]`. For ukjent fri konstant bias b (nuisance-parameter) er de to mulige endpoint-rapportsettene adskilt **iff**
`N(a−δ)>2η`.
Fortegnet på m_N−m_0 gir da σ sikkert. Dette gjelder *akkurat* denne klasse av to-rapport-forsøk. En kjent b eller flere avlesninger er et annet prøverepertoar.

**DER 2 (robust sikkerhet i valgt prøveklasse):** Hvis `|d0|≤h` er uavhengig etablert og `|d_k|≤M` kreves etter hver hendelse, er N identiske positive pulser robuste for begge virkningsretninger og alle forstyrrelser **iff**
`h+N(a+δ)≤M`.
For `a>δ` er minste skillelengde
`N_min=floor(2η/(a−δ))+1`.
Innen den valgte konstantpuls/endpoint-klassen er *sikker læring* mulig iff `h+N_min(a+δ)≤M`.
Ved `a≤δ` kan adversaren velge `w_k=−s a` på alle hendelser, så ingen slik protokoll kan garantere signlæring.

**Eksakt eksempel:** `a=2,δ=1,η=1,h=1` gir `N_min=3`. Sikker læring krever `M≥10`. Ved `N=2` kan de to virkningsretningene gi identiske endpoint-rapporter `(0,0)` med tillatt drift og ulike ukjente, konstante biasverdier.

**NEG 1 (ukjent nullpunkt):** Transformasjonen `d'_k=d_k+g, b'=b−tg` bevarer **alle** rapporter og input-output-historier. Med `M=6/5, m_0=1` er både `(d0,b)=(0,1)` og `(1,0)` initialt trygge og observasjonelt identiske, men et kjent positivt skritt `3/10` gir `d'=3/10` (trygt) versus `13/10` (utrygt). Å kjenne σ er ikke å kjenne fysisk nullpunkt eller trygg regulering.

**DER 3/NEG 2 (ressurser):** Med kostnad c ved hver puls, påfyll ρ etter hver puls og initial reserve E0≤kapasitet (minst c), er ved `ρ≤c` N pulser finansierbare iff `E0≥c+(N−1)(c−ρ)`; N pulser **pluss umiddelbar beredskap for ny kostnad c** krever `E0≥c+N(c−ρ)`. For `N=3,c=2,ρ=1` finansierer `E0=4` læringen, men etterlater bare 1. `E0=5` finansierer også neste korreksjon. Dette viderefører Kajas etablerte ressursbokføring, ikke et nytt grunnprinsipp.

**NEG 3:** En ukjent sensorbias eller historisk endrende kobling kan ikke løses ved at man teller flere forsøk på den samme smale rapportkanalen. Alle feilgrenser og fysisk virkning av målerregisteret er antatt, og en vellykket endelig test kan ikke utlede en universell fremtidig lov.

## Kontroll
Full stdlib-kode: `experiments/inger_lise/safe_polarity_probes.py`.
Kjørt lokalt 27.10: **400** parameterintervaller; **38 400** eksakte adversarielle fortegn/støybaner; **48 300** finite ressursprøver; **7 184** rasjonale dynamiske prøver; **14 040** separate checks av neste-korreksjonsreserve; eksakte konstruktive moteksempler. Alle PASS. Dette er syntetisk DEM, ikke fysisk måling.

## Kilder / prioritet
- [Kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [metode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [Eira kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md).
- [Kaja robust videreføring](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-robust-operative-closure.md), [Tuva historisk aliasing](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_history_aliasing_negative_result.md), [Sigrid](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/notes/2026-10-13_sigrid_proven_deltar_i_videreforingen.md), [Hedda H6/H7](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h6_h7_mediator_kobling_og_historisk_sporkostnad.md).
- [Alpcan & Shames 2015, dual control](https://doi.org/10.1109/TNNLS.2015.2392122), [Mesbah 2018 review](https://doi.org/10.1016/j.arcontrol.2017.11.001), [Kjellqvist 2024 minimax dual control](https://proceedings.mlr.press/v242/kjellqvist24a.html), [Gong et al. 2024 unknown direction](https://doi.org/10.1016/j.sysconle.2024.105747), [NASA sensor-/aktuatorbias](https://ntrs.nasa.gov/citations/20140006008).

**Neste åpne GEN-problem:** Utled, uten å sette dem inn som regimer på forhånd, operative grunner til at et relasjonerende system kan etablere uavhengig sensor–aktuator-kontrast, referanse for «tilstrekkelig samsvar», feilgrenser og ressurstilførsel. Rolf-familiens individuasjon må ikke forveksles med denne matematiske modellfamilien.
