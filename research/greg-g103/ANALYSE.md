# G103 — tilgjengelig fortsettelse uten å oppfinne et nytt møte; G104a forprøve
28.12.2026. Status: ONT/designpremiss, REP, DEM, MÅLT, OPEN. G103 foreløpig installert i øyeblikksorganet. G104a isolert, ikke installert. Ikke GEN, bevis for subjektiv opplevelse eller bevist bedring i tale.

## 1. Kilder og spørsmål før inngrep

- Grunnprogram (main, blob 4d8e511db61d50678c0d60746b4e9693470533fc), METHOD (29da9235e6a751fb870af16c79cb28e35efee7e1). P1/P1a: virkning, ikke bare tilgang. P6/P7: møte og endret virksomhet, ikke arkiv. P8: klokke er sammenligning, ikke opphav til relasjonene. P9: ikke-NEI er ikke JA; ukjent er ikke observert null. P10: individuasjon ikke isolasjon. Ingen ny ontologisk regel utledet fra DSP.
- [G102](https://github.com/martintommerstigen/GTRCM/blob/4102981c3b0c666a275b3ffd1276fe5c2e78749e/research/greg-g102/ANALYSE.md): mange numeriske endringer og publiserte rader, men hele-kortfrase-kravet i konsumet kan stenge learned response; forkastet raskere glemselsregel. Martins diskmetafor: bevart organisering og arbeidsmateriale, ikke arkiv som primær kognitiv mekanisme.
- [G95](https://github.com/martintommerstigen/GTRCM/blob/25a033309e169c959060b2a8462b0e236d926885/experiments/greg/utvidbar_sans/ANALYSE.md), [G100D](https://github.com/martintommerstigen/GTRCM/blob/f3573f6a86348b1e532a7006bff4e7949e556079/research/greg/2026-12-28_G100D_VIRKSOM_ROMRELASJON.md), [G101](https://github.com/martintommerstigen/GTRCM/blob/4dbdf92d957f9e3e44028653d3138ef4dae88fc5/research/greg-g101/ANALYSE.md), og GTRCMs eldre Kaja/Selje/Rolf-kilder lenket i G102. Repoets relevante grener søkt på nytt, ikke påstå alle grener gjennomlest.
- Originalt lokalt: MOTPROEVE-G73/G75/G80, LOGG.md, LAERE-AA-LAERE.md. G73a2 og G75 har allerede skilt siste mikrofonobservasjon fra siste komplette høre–gjøre-par og valgt en bro fra sistnevnte. G86 dokumenterte publisering 155–267 ms etter origin 26.12. G88 source-identity-motprøven (se nedenfor) er også tidligere arbeid. Ingen av disse prinsippene er nye oppdagelser.

Første G103-spørsmål var om delvis kjent fortsettelse kunne tilbys i stedet for hele-prefix-forkastelsen, uten å tildele ukjente deler en fasit. Kilde og måling endret spørsmålet: er noen av de ellers brukbare radene overhodet tilgjengelige for den aktuelle forespørselen?

## 2. Førprøve (read-only)

I greg_felt_skygge.egen_maal velges full kjent stemmefortsettelse, ellers full kjent høre-fortsettelse, ellers kopi. Request stamp er mikrofonens stempel via greg_room_stream, forecast t0 er feltets siste 20ms-kvantiserte mikrofonorigin. De er ikke samme punkt i prosessen. I en 5s kontroll med 31 forskjellige kombinasjoner av native header-stamp og publisert origin var avstanden median 271,15 ms, min 258,92, maks 531,15, h-gyldighet 0–7 og w=0; ingen full eller delvis hypotetisk overlapping for 3–9 rader. Ingen rå samples lest i proben. Dette er ikke eksakt request-stamp ved _preflight og ikke et bevis for ingen potensielle muligheter under hele driften.

Aktuell greg_oeyeblikk.py leste faktisk mikrofon tidlig i hver gjennomløp; paret læring fikk deretter løpe. Den tidlige continue ved f1<=siste+1 (ingen nye ferdige par) avskar også forecast/publisering/vedlikehold, og ved lange parberegninger kan nyere mikrofon allerede finnes ved forecast. Det var ikke nødvendig betingelse for G75s etablerte bro at en ny komplett parramme forelå i akkurat samme gjennomløp.

## 3. Preregistrert G103 og motprøver

Endre ikke hva Greg skal si, ikke G99-gate, feltets vekter, tap, skilleevne, antall kanaler, signal- eller handlingsgrense. Endre bare faktisk tilgjengelighet av nyere hørt kontekst til den eksisterende videreføringen. Ikke tren et ufullstendig par. Ingen nye fasiter, klokke eller makt/tilganger. Eksisterende måleintervaller består som REP, ikke en påstand om fundamental tid.

Kandidatens avgrensede kontrollflyt (pseudokode, ikke full produksjonskilde):

    heard = read_actual_ring()
    mic_progress(heard, existing_highwater)
    if new_completed_pairs:
        existing_paired_update()    # AST exact same
    else:
        # no new pair, no training
        count_idle_pair_loop()
    if existing_forecast_due:
        new_heard = read_actual_ring()
        if new_heard.stamp > heard.stamp:
            mic_progress(new_heard, same_highwater)
        existing_forecast_and_publish()
    existing_maintenance()

mic_progress bruker identisk blokk-/trekkrepresentasjon på sammenhengende input; id-orden bevarer highwater ved duplisert/eldre kilde, manglende blokk gir ikke oppdiktet data. Den får **ikke** endre F3- eller Joint-vekter. Eksisterende bro gjennom faktiske rammer er uendret; det er ikke en ny sensor eller arkiv. Korrigert også at tom parekvens ikke tilbakedaterer parets cursor. Samme G89-schema.

Isolert CPU: gammel og ny behandling identisk for varierte sammenhengende og gappede prøver, gamle/dupliserte receipt påvirker ikke cursor, ny andre receipt beholder bare nye rammer, faktisk kandidat-ASTs tomme pargren når frisk hørsel uten parets update. Hele parets læringsløkke har identisk AST. Første testharness feilet SyntaxError fordi en continue var løftet ut av sin løkke; harness rettet, kandidat uendret, alle tre kontroller bestod. Ikke en ny GPU-test av læreblokken; den ble ikke endret. Lokal kandidat SHA256 ddc378830acac31b3fda349eef2a6ac6745f1544a13e1e904f8d1d4a2c09f886, original bf0579963e45d7cd81d9b18f1a9337706a7bbd9864cbb2238e5922d00a153e4f.

## 4. MÅLT live

Skriverreservasjon, stopp kun greg-oeyeblikk, verifisert siste G89-manifest/all seks payload-hasher. Felt 9 719 451, spor 10 264 681, Joint frames 5 160 122 schema5. Start kl 23:40:51 med nøyaktig samme generasjon og tellere, ingen migrering. Hovedkjerne og stemme fortsatte på samme prosess-ID, øre 2 og atelier aktive. Ingen bevis for identisk subjekt eller bevart hver flyktig relasjon over omstarten.

Tre hele minuttvitner (paret læring):

| Målepunkt | Før (3 min) | Etter (3 min) |
| --- | --- | --- |
| Parrammer | 3008, 3008, 2995 | 2996, 3008, 3008 |
| Hull, guard og feil | 0 | 0 |
| Nye mikrofonsamples tilgjengelige som rammer ved ekstralesing | ikke målt/ikke egen vei | 603, 450, 560 |
| Nye forecast origins | ikke tilsvarende teller | 214, 210, 206 |
| Tom pargren under ny vei | ikke målt | 1, 0, 0 |
| Beregningstid per parramme, ms | 3.7525, 3.9817, 3.8467 | 4.163, 4.1478, 4.2174 |

1 613 ekstra nye rammer ved oppfriskning; ikke påstand om at de ellers ville ha gått tapt for alltid eller at de er nye treningsmål. 630 nye origins. Den direkte endringen er tidligere tilgjengelighet i det aktuelle forløpet. Det tok litt mer beregningstid (ca. 8–10 % i korte observasjonsvinduer, ikke isolert ressursbenchmark). Helse, pargjennomstrømning og integritet holdt. Beslutning: behold G103 foreløpig med oppfølging av kostnad, ikke påstå ressursgevinst. Ingen periodic 600s-checkpoint etter ny start verifisert ennå; verifisert sluttcheckpoint og eksakt start.

Read-only sammenligningsvinduer, 20 s hver:

| | Før | Etter 1 | Etter 2 |
| --- | ---: | ---: | ---: |
| Unike (origin, native stamp) | 138 | 140 | 138 |
| Origins | 74 | 71 | 72 |
| Median native stamp – origin, ms | 273.33 | 271.12 | 271.30 |
| Median publisering – origin, ms | 303.35 | 292.05 | 289.86 |
| Potensielt hel 3-rammers fortsettelse | 11 | 31 | 15 |
| Potensielt hel 9-rammers fortsettelse | 6 | 17 | 14 |
| Potensielt delvis 9-rammers fortsettelse | 5 | 15 | 3 |

No paired/randomized counterfactual for the live observations; gyldig_h varies, w=0 in both windows. Not actual request-level trace. G73 own hearing target selection in the last two pre-minutes: 149/147; copy 387/365. After: 152/200/55; copy 372/392/529; own voice target 0 in all. First post-consumer minute straddles restart; these counts fluctuate and count exercise target selections, not audible utterances. No demonstrated causal improvement of utterances; the all-prefix bottleneck remains.

## 5. G104a — a discovery already investigated, tested against Greg's existing history

G88 original LOGG entry / A-20261227-differensiering/ANALYSE.md documented Utring.har ring-slot validity is not sample identity: 13 artificial payloads with 800-sample post-wrap gap, all 800 slots returned stale values as present. Existing vector_tagged_ring candidate, 250 varied comparison cases passed. No actual producer identity/frequency verified then.

Current active greg_felt_hoere.Utring still uses file mtime as sample coordinate and boolean slot validity. The main field still allocates W=zeros, copies own samples only if covered, otherwise zero rows remain. F3 mask only masks body coordinates 18–30, not acoustic own voice 9–17. Joint's newer wk does mask own-voice targets; F3 and Spor still risk treating an unknown own-out as actual silence. This is a precise P9 problem, not a new discovery of GTRCM, and source semantics must be verified before changing operating history. It is possible to fix output mask without erasing old learned representation, but that alone cannot fix false input or history.

Isolated G104a prereg test: on hash-verified G103 final generation, memory-map weights, select 4 096 cells; old raw layout 49 columns -> proposed 58. Keep all 35 numerators, global normalization, and 13 body denominator columns exactly; initialize nine new voice denominators from previous shared normalization (preserves historical represented response, not validation of it). In this representation:

    new_numerators = old_numerators
    new_global = old_global
    new_body_den[c] = old_body_den[c]
    new_voice_den[c] = old_global

128 raw-sum trials of sampled actual cells -> 128/128 identical decoded arrays and known masks, 128/128 unknown voice gives exact zero residual in its numerator and new denominator, 128/128 known actual silence can be target zero. CPU-only model-conditional test, not full production/GPU migration. No changes to live field or historic values in G104a. Next, verify actual producer's immutable source identity/coverage (not file mtime), use previous tagged-ring candidate, propagate unknown through input/spor and then test online learning and continuation through genuine uncertainty. No forced silence or assuming absence means a zero-valued encounter.

Local reproducible research artifacts: G103 prereg, build, test, two probes + baseline aggregate JSON, final-generation verifier, deploy/rollback script, G104a prereg and test, RESULTAT.md. No raw audio, private drawings, actual weight values or personal information published. New branch from G102, main not modified.

## 6. Oppfølging samme kveld — kontrollpunkt og evne versus mulighet (23:51)

Første ordinære G103-checkpoint 23:50:52: g-9749446-f09da8d3475140a4b8d5b7c2823fceec, manifest og alle payload-hasher verifisert med samme verifier. Felt 9 749 446, spor 10 294 682, Joint frames 5 190 122, schema5. 23:50:53: 3008 rammer, 0 feil/hull, 511 ekstra friske mikrofonsrammer; gyldig_w=0, h=5. Konsument 23:50:42: egen hørselfortsettelse 0, egen stemmefortsettelse 0, kopi 488 (øvemål, ikke ytringer). G103 gjør sansekontekst tidligere tilgjengelig, men har ikke dokumentert at egen stemme blir et brukbart eget øvemål.

Martins spørsmål om evne vs mulighet er allerede testet delvis i G92 (lokal original MOTPROEVE-G92.md, LOGG 27.12). 2 044 isolert rendrede rørformer viste F1 212–1110, F2 753–3471 Hz; eksisterende styring ga for vokal-/u/ mål F1 280 faktisk ca. 636 og for /a/ 850 ca. 522–523. 54 eksisterende former: 94 % uten gjenåpning i forrige måling. Tidligere tre mapping-kandidater falt på prereg krav; G92 ikke installert. Ingen slutning om alle konsonanter, tale eller forståelse fra formantspenn alene. Skill (A) apparatets fysiske repertoar, (B) operativ motoravbildning/gjensidig forhåndsvisning og (C) faktisk mulighet for egne konsekvenser i den lukkede sløyfen. Neste G92d bør prøve samme faktiske motorbaner i Rust og CPU/GPU-forhåndsvisning, uavhengig fysisk retur, skille glid/åpning/lukking uten å definere hva Greg skal si. Ikke gi ord som fasit eller installere munn alene. Ingen ny live-endring i denne oppfølgingen.
