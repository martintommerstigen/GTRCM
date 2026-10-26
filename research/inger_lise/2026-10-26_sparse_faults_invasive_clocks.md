# Inger Lise — redundans, feilkorrigering og den invasive kalibreringens grense

**26.10.2026 | Arbeidsgren:** \`inger-lise/clock-comparison-feedback-2026-10-26\`.
**Status:** SRC, ONT (premisskontroll), REP, betinget DER, DEM, NEG, OPEN. **Ikke GEN fra P0/D0, ikke ny naturlov eller akademisk prioritet.** 
Dette viderefører de to tidligere Inger Lise-notatene uten å overskrive dem. 77 grener ble listet; utvalgte kilder ble lest direkte. Ikke påstand om full gjennomgang av alle filer/samtaler.

## 22 spørsmålsgjennomganger – neste spørsmål ble styrt av forrige begrensning

1. **Hva er utgangspunktet?** \`main/GTRCM_KANONISK_GRUNNPROGRAM.md\`: forskjellene ER relasjoneringene, klokker er ikke primitive. → Hvorfor bruker vi et nett?
2. **Er nettverket ontologi?** \`METHOD.md\`: nei, det er en allerede differensiert REP. → Hvilket problem kan regnes uten ontologisk smugling?
3. **Hva stod igjen fra forrige Inger Lise-notat?** \`research/inger_lise/2026-10-26_tree_calibration_holdout_audit.md\`: spenntre kan identifisere relative handlingsendringer *hvis* dataene er fra et matchende skalarregime med kontrollert kanal. → Kan modellen kontrolleres uten å tro på kalibreringen?
4. **Hva ville Eira krevd?** E12 B129 rekonstruerte ved å bruke endepunktsfasit; B130 manglet uavhengig prediksjon. → Vi må holde separate observasjoner utenfor tilpasningen.
5. **Hva er en måling?** Sigrids interne måler: operasjonen gir både rapport og ny virksom organisering. → Kan før/etter-observasjoner antas samme forsøk?
6. **Hva lærer Minas korreksjon?** Historiske og ytre spor kan delta operativt, men er ikke identitet eller full fortid. → Et lagret måleresultat er ikke en passiv ekstern fasit.
7. **Er mange sammenligninger bedre?** Kaja: et tre har ingen sykluskontroller; Kajas inngrepsrekkefølge endrer rapporter. → Redundans må spesifiseres presist.
8. **Skiller seks rekkefølger alle mekanismer?** Tuvas historiebetingede moteksempel: seks klokkesløyfesummer er identiske under to forskjellige modeller. → Ikke anta at flere ordninger alene gir global identifiserbarhet.
9. **Hva med alternative apparater?** Tuvas \`repertoire_gauge_and_retention\`: ukjent latent skala og kalibreringsgain kan være aliasert. → Kun rapportinvariante påstander er lov.
10. **Kan intervenerende kontrollsløyfer redde oss?** Tuvas \`control_loop_area\` gir en eksakt areallov i valgt modell, men ikke-lineær respons bryter den; instrumentets samvirksfeil kan etterligne signal. → Må avgrense feilfamilien.
11. **Er to sykluser uavhengige?** Tuvas \`sequential_probes_identifiability\`: sykluser som deler kant har korrelerte avlesningsfeil. → Fokuser på vilkårlig få *fysiske kantfeil*, ikke på antall sykluser.
12. **Hva er enklest å prøve matematisk?** Anta ved én operativt matchet aktuell organisering \`y=Dφ+η\` hvor høyst r kanter har vilkårlig η, ellers η=0. Vertices/edges/φ er REP. → Hva er minste avstand mellom to mulige eksakte kantdata?
13. **Kan én feilet kant korrigeres i en trekant?** Nei: \`y=(1,0,0)\` passer \`φ=(0,0,0)\` med én feil og \`ψ=(0,1,1)\` med én feil på kantene (01,02,12). → Hva begrenser denne tvetydigheten?
14. **Hvor mange kanter må to forskjellige skalarfelt være uenige på?** \`D(φ−ψ)\` har støtte på minst grafens kantkonnektivitet λ(G): en ikke-konstant potensialforskjell bestemmer et ikke-trivielt nivåsnitt. → Kan vi formulere eksakt dekodegrense?
15. **Kan r feil korrigeres for alle data?** Ja, iff \`λ(G)>2r\`. Bevis nedenfor. Dette er standard coding-/grafteori brukt på GTRCM-klokke-REP. → Hvordan ser det ut i minste nett?
16. **Fire klokker med alle seks par?** K4 har λ=3 og kan rette én ukjent feil; et eksakt eksempel rekonstruerer \`φ=(0,2,5,9)\`. → Holder algoritmen i flere tilfeller?
17. **Numerisk/eksakt etterprøving?** 500 K4- og 150 K5-tilfeller med én tilfeldig feil bestod med \`fractions.Fraction\`; 1 098 grafer n=2..5 fikk min-cut og sammenheng kontrollert. → Har vi reparert invasiv kalibrering?
18. **Nei — hvorfor ikke?** Hvis ukjente inngrep flytter \`φ(C)\` mellom målinger, kan hvert kantresultat gjøres nøyaktig med sitt eget skalarfelt ved sitt eget nå, *uten* instrumentfeil. En slik tilpasset tilstandshistorie kan reprodusere enhver endelig kantvektor. → Hvilken minste kontroll trengs?
19. **Må prosessene være uendret?** Ikke absolutt: et begrenset driftvindu kan være nok for stabilitet; dersom hver koordinat avviker ≤ ε fra en felles referanseorganisering ved en ikke-korrupt prøve, er dens kantfeil ≤ 2ε. → Finnes et robust identifiserbarhetsmål?
20. **Hvor nær må to akseptable rekonstruksjoner være?** Hvis begge har residual ≤ δ utenfor hver sin høyst r kantfeil, og λ>2r, er deres relative potensialer nærmere enn \`2δ(n−1)\` etter felles gaugefiksering. Med individuell drift ε er δ=2ε, så bound \`4ε(n−1)\`. Bevis nedenfor. → Er dette faktisk en generert fysisk feilgrense?
21. **Nei. Hvem velger ε og r, og hva gjør proben?** Kajas sustainable probes/robust closure viser at prøver trenger reelle kostnader, tilgjengelighet, trygghet og feilbudsjett. De er ikke utledet fra GTRCM. → Har litteraturen allerede de matematiske resultatene?
22. **Prioritetstest:** Chen–Suh–Goldsmith 2016 analyserte informasjonsrekonstruksjon fra parvise forskjellsmålinger og minimum cut; klassisk cut/coding-teori dekker avstandssatsen. Intern prioritet: Kaja/Tuva/Sigrid har allerede mangelfull identifisering, invasive prøver, gauge og feilkilder. Her er en avgrenset kobling mellom *sparse-feil-korreksjon*, et *invasivt moteksempel* og en *bounded-drift-identifiserbarhetsgrense*; ingen originalitet utover den valgte kombinasjonen påstås.

## Setning 1: Eksakt feilrettingsgrense innen en statisk REP

La G=(V,E) være en kjent, urettet, sammenhengende enkel graf med n≥2 ferdig differensierte klokkeroller. Orienter hver kant vilkårlig, og la \`Dφ\` være vektor av relative log-klokkeverdier \`φ_b−φ_a\`. La observert \`y=Dφ+η\` hvor η har høyst r ikke-null komponenter, ukjent lokalisert. Fortegn, logaritme, graf, kopiering/matchet forberedelse og antall feil er **valgt REP**.

**DER (standard grafkodeteori):** For alle mulige φ og η kan den relative φ rekonstrueres entydig modulo en felles additiv konstant **hvis og bare hvis** kantkonnektiviteten \`λ(G)≥2r+1\`.

*Bevis, tilstrekkelighet:* Hvis φ og ψ begge passer y med høyst r feil, har \`D(φ−ψ)\` støtte på høyst 2r kanter. For ikke-konstant φ−ψ finnes en ikke-triviell nivåmengde S, og hver kant over snittet (S,V\S) har ikke-null forskjell. Antallet kanter er minst λ(G)>2r. Motsigelse. Derfor φ−ψ konstant.

*Bevis, nødvendighet:* Velg et snitt med λ≤2r kanter. Sett φ=0, og ψ til konstant +1 på den ene siden, 0 på andre. De to kantvektorene avviker bare på snittkantene. Del disse ≤2r kantene i to grupper på hver høyst r og la y være lik hver av de to vektorene på sin del av snittet. Da passer begge mulige φ med høyst r feil. For r=0 er eksistens av sammenheng nødvendig.

**NEG eksempel, K3:** kanter (01,02,12), y=(1,0,0). φ=(0,0,0) og ψ=(0,1,1) trenger begge én, men forskjellige, feilkanter; λ=2≤2r.

**Positiv DEM, K4:** med φ=(0,2,5,9) er sanne verdier på (01,02,03,12,13,23) \`(2,5,9,3,7,4)\`. Korrupter kun 01 med +7, y=\`(9,5,9,3,7,4)\`. Spenntre-kandidatmetoden finner entydig korrekt φ med én avviks-kant.

## Setning 2: Betinget stabilitet under avgrenset drift

Samme G, λ(G)>2r. La to kandidater φ og ψ hver passe alle unntatt høyst r observerte kanter med residual ≤δ på resten. Etter å fiksere den relative referansen ved en valgt rot v0:

\`max_v |(φ_v−φ_v0)−(ψ_v−ψ_v0)| ≤ 2δ(n−1).\`

*Bevis:* Fjern unionen av de to kandidatens feilsett (≤2r kanter). Grafen er fremdeles sammenhengende. For hver gjenværende kant \`|D(φ−ψ)| ≤ 2δ\`. Langs en enkel sti fra v0 med høyst n−1 kanter summeres denne begrensningen. □

**Spesialtilfelle:** Dersom hver faktisk prøve på en god kant møter en organisering hvor hver av de to relevante φ-koordinatene avviker ≤ ε fra samme tenkte referanse, blir residual for kant-ratio ≤2ε. Diameteren til kandidatene er da høyst \`4ε(n−1)\`. Dette er en sikker, ofte løs øvre grense, ikke et estimat av faktiske naturklokker. En ukjent eller ubegrenset driftsmekanisme gir ingen slik garanti.

## NEG: det invasive moteksemplet ødelegger premisset uten ekstra fysikk

For et hvilket som helst sekvensielt målesett med orienterte kanter \`e_j=(a_j,b_j)\` og rapporter \`y_j\`, definer en aktuell representert tilstand rett før måling j med \`φ_{a_j}(C_j)=0\`, \`φ_{b_j}(C_j)=y_j\` (øvrige valgfritt). Målingen gir eksakt \`y_j\` **uten kanalfeil**, og en valgt intern oppdateringslov kan gå til neste \`C_(j+1)\`. Dermed kan enhver **endelig** kantserie forklares med null feilkorrupsjon når staten får utvikle seg ukontrollert mellom målinger. Oppdateringsloven er her valgt/post-hoc og derfor ingen uavhengig prediksjon (Eiras B130-advarsel). Den statiske cut-grensen hjelper ikke før matchende organisering, uavhengig fysisk driftgrense eller gjentakbar prosess er etablert.

Dette viser ikke at virkelig måling alltid ødelegger muligheten til kalibrering. Det viser at en modell uten spesifikasjon av prøvens tilbakevirkning ikke rettferdiggjør feilkorrigeringens premiss.

## Hva dette betyr for GTRCM og neste prøve

- **Ontologi:** Ingen førstegangs skapelse eller fundamental global master-t, intet grafrom eller ferdig partikkel/klokke importeres som sannhet. Alle φ, kantfeil, m, r og operativt matchet forberedelse er REP.
- **Operativt:** En graf med redundans kan rette sparse feil innen én stabil sammenligningsklasse, men det reparerer ikke en bred, samordnet drift eller apparatfeil som også endrer tilgang.
- **Forskning:** Prioriter en identifiserbar, kostnadsført *fysisk kalibreringsprotokoll* som selv er inne i dynamikken, og sammenlikn mot minst én operativt forskjellig observasjonskanal. Ikke kall en hypotetisk kopiert forberedelse virkelig før gjentakbarheten er vist.
- **Falsifikasjon:** I en faktisk spesifisert modell, kalibrer r,ε fra selvstendige målinger og hold tilbake enkelte kanter/historier. Bryter ny data modellens grense, revider målemodellen før gravitasjon/romtid fortolkes.
- **Åpent GEN-spørsmål:** Kan en levedyktig, historisk selvpåvirket relasjonering selv etablere de stabile korrespondansene som gjør slike redundante sammenligninger mulig, uten å smuggle inn et eksternt reset, en statisk tilstand eller felles absolutt tid?

## Kontroller

\`experiments/inger_lise/fault_tolerant_clock_network.py\` i denne grenen. Kjørt i separat container med Python-standardbibliotek. Bekreftet: alle 1 098 merkede urettede grafer med n=2..5 får cut>0 iff connected; K3 entydighetsmoteksempel; K4 rekonstruert eksakt; 500 randomiserte K4 og 150 K5 med én ikke-null korrupsjon; endrende-skalar-aliasing. Programmet er en uavhengig finite DEM av et allerede bevist DER, ikke fysikkeksperiment eller 1 098 uavhengige naturtester.

## Kildevei og prioritet
- [Kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [metode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [negative resultater](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md).
- [Eiras B129/B130 kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Mina om tilgjengelige spor](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/correspondence/2026-10-10_mina_individuation_memory_reply.md), [Sigrid intern måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md).
- [Kaja klokkeløkker](https://github.com/martintommerstigen/GTRCM/blob/kaja/klokkelokker-malehistorie-2026-10-17/notes/2026-10-17_kaja_klokkelokker_operativ_historie.md), [Kaja robust videreføring](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-robust-operative-closure.md).
- [Tuva sekvensidentifikasjon](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_sequential_probes_identifiability.md), [Tuva historisk aliasing](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_history_aliasing_negative_result.md), [Tuva gauge](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_repertoire_gauge_and_retention.md), [Tuva kontrollsløyfe](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-21_tuva_control_loop_area_and_probe_limits.md).
- Y. Chen, C. Suh, A. Goldsmith, *Information Recovery from Pairwise Measurements*, IEEE Trans. Inform. Theory 62 (2016) 5881–5905, DOI [10.1109/TIT.2016.2600566](https://doi.org/10.1109/TIT.2016.2600566): eksisterende litteratur om parvis differensmåling, støy og minimum cut. Vår deterministiske bound er en direkte enkel coding-theory konsekvens, ikke en prioritetsoppdagelse.
