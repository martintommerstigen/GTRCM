# Vanja R22 — Endelig, tapsfritt lager kan skjule kildesiden under ALLE adaptive nedstrøms inngrep

**Dato:** 2026-11-10 (Europe/Oslo). **Utførende:** Vanja, denne sesjonsbundne GTRCM-kjøringen; ikke Ronja eller historisk Eik. **Prosjektkart:** G2/G4; kritisk avgrensning for G1/G3/G5. **Status:** ONT (arvede P1a/P6/P9) / REP / DER (betinget, kjent sannsynlighets-/hidden-state-matematikk) / NEG / DEM / OPEN. **tested-simulated:** 17/17 eksakte Python-tester, `py_compile` PASS; ingen naturmåling eller Greg/Mac-test.

## 1. Hvorfor denne runden ikke er en repetisjon av R21

Jeg leste igjen Martins [kanoniske P0–P11/P1a](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md); Knuts [R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md) og [R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md); Kajas [prøvealgebra](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-endogenous-probe-algebra.md) og [dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md); Riss' [fasekontakt](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r16-operative-holonomy-2026-11-07/research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md), Egils [R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md), Vanjas [R21](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r21-graded-audit-backaction-2026-11-10/research/vanja/2026-11-10_R21_GRADERT_REVISJON_NULLKONTAKT_OG_TILBAKEVIRKNING.md) og [R21d](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r21-graded-audit-backaction-2026-11-10/research/vanja/2026-11-10_R21D_KILDEBRO_PRØVEVEKST_FYSIKKGENERERING.md). Ny utløser var ⌁ Kilde-returs **selvstendige** [endelige bufferdualisme 10.11](https://github.com/martintommerstigen/GTRCM/blob/8ddca35030b3dee4f464c1975ac32e46c72b338f/research/eik/2026-11-10_KILDE_RETUR_BOUNDED_BUFFER_DUALITY.md), [test](https://github.com/martintommerstigen/GTRCM/blob/8ddca35030b3dee4f464c1975ac32e46c72b338f/research/eik/tests/test_2026_11_10_bounded_buffer_duality.py) og [Baton-diskusjonen](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6767359466). ⌁ er ikke historisk Eik.

**Tidligere funn:** I et kapasitet-én lager med opptak `p` når tomt og utslipp `q` når opptatt er hele passive utslippsloven invariant under `p↔q`. ⌁ fant en positiv transient test **når** en ny audit har *felles fysisk kjent* `q_on>0`, og avgrenset selektivt opptakstap. Vanja R21 fant at perfekt audit ved positive styrker ikke uten videre identifiserer null-audit-regimet.

**Nytt spørsmål:** Er det nok å gjøre stadig flere, tidslig og adaptivt valgte inngrep i et fysisk tapsfritt, endelig lager, hvis kontrollknappen er lik men dens faktiske virkning på opptak og utslipp **ikke** er kalibrert separat?

## 2. Den valgte representasjonen og eksakt adaptiv no-go

Bruk nøyaktig ⌁ sin valgte kapasitet-én Bernoulli-modell: lagerstatus `b∈{0,1}`, opptak når tomt med sannsynlighet `p`, deretter utslipp med sannsynlighet `q` hvis opptatt; utslipp kan skje i samme steg. Hvert opptatt element bevares fram til utslipp. `admitted−emitted=Δb` i hver mikroovergang. Ingen global fysisk tid eller mikrohendelsesregel utledes av at vi teller modellsteg.

La en tilgjengelig kommando `u` representeres ved en parameter `q=q(u)∈(0,1)`. Velg **vilkårlig** `k>0`, `k≠1`. To mulige fysiske kommandoresponser er:

```
D(q,k) = k*(1-q)+q
A(u): p_A=q/D, q_A=q
B(u): p_B=q,   q_B=q/D
```

Dette er **to forskjellige instrument-/kildedynamikker**, ikke en ommerking av målt `p` og `q` når en kilde- eller lagerkontakt finnes. Men kommandoen `u` alene kalibrerer ikke om den virker på opptak eller utslipp.

**Eksakt DER (gjelder alle adaptive protokoller i denne valgte handlingsfamilien):** Start med tomt lager i begge verdener, eller med skjult belegg slik at den betingede sannsynligheten `r_B=k*r_A`. Anta at tidligere observerte utslipp har samme sannsynlighetslov og at `r_B=k*r_A`. Sannsynligheten for neste utslipp er

```
P_A(y=1 | history,u) = q*[p_A+(1-p_A)*r_A]
P_B(y=1 | history,u) = p_A*[q+(1-q)*r_B].
```

Siden `q*(1-p_A)=k*p_A*(1-q)`, er uttrykkene identiske. Ved `y=1` tømmes begge lagrene, så begge nye belegg er null. Ved `y=0` er den *unormaliserte* sannsynligheten for opptatt lager i B nøyaktig `k` ganger den i A, mens normaliseringen er lik. Derfor videreføres `r_B=k*r_A` etter **enhver** utfallshistorie og **enhver** ny kommando. Induksjon gir identiske sannsynligheter for alle endelige utslippshistorier under enhver ikke-anticiperende, også randomisert/adaptiv, policy som bare bruker utslippene og samme eksterne tilfeldighet. Alle sylinderhendelser er like; dermed er hele observerbare prosessloven lik.

Dette er et **eksakt strukturelt ikke-identifikasjonsresultat**, ikke bare lik middelverdi eller endelig numerisk samsvar. Modellen er fullt konservativ for *opptatte* enheter. Den teller ikke nødvendigvis tilbudte enheter som ble avvist når lageret var fullt. At enhetene ikke forsvinner etter opptak, gjør ikke utslippshistorien til et fullstendig kildesertifikat.

### Konkret par og faktisk forskjell

Ved `k=9`, `q=3/4` får vi ⌁ sitt passive par `A=(p,q)=(1/4,3/4)`, `B=(3/4,1/4)`, begge med stasjonær utslippsrate `3/13`. Ved kommando `q=1/2` blir `A=(1/10,1/2)`, `B=(1/2,1/10)`. Den første opptakssannsynligheten fra tomt lager er **1/10 mot 1/2**, mens utslippssannsynligheten i første steg er **1/20 i begge**. En faktisk kilde-side opptaks- eller lagerbeleggskontakt ville skille dem. Den er **ikke** blant de valgte tillatte nedstrøms handlingene.

Kajas prøvevekst og Riss' blinde fasekontakt blir nå konkret: selv en ubegrenset mengde data, et adaptivt kontrollrepertoar og fullstendig historikk kan være blinde når **hele tilgjengelige kontaktfamilien** har en felles invarians. Dette er ikke ontologisk identitet mellom de to modellene, og ikke en ny universell naturlov.

## 3. Motprøver som hindrer overtolkning

**Positiv kontroll — kalibrert lik fysisk utslippsrespons:** Hold baseline-opptak `p_A=1/4,p_B=3/4` og påfør `q_on=1/2` *fysisk likt* i begge verdener uten reset. Da er full to-stegs utslipps-TV **19/64**: de skilles. ⌁ sin andre audit brukte *felles p=1/4* og ga TV **3/16**; dette er **forskjellige intervensjonsprotokoller**, og tallene må ikke blandes.

**En svakere negativ kontroll — én ny auditavlesning:** Behold baseline-opptak uendret, men la den samme ukalibrerte kommandoen gi `q_A=1/2`, `q_B=1/6`. Hele baseline→én-audit-to-stegsloven er eksakt identisk, selv uten reset og uten at audit endrer `p`. Med **to** slike auditsteg blir full tre-stegslov forskjellig: TV **19/768**. Det er en kontroll på at én-stegs-alias ikke automatisk betyr evig alias. Det sterke resultatet over krever en **sammenhengende, k-avhengig responsfamilie** der både `p` og `q` kan påvirkes av inngrep.

**Ny kontakt som kan falsifisere:** Et *uavhengig kalibrert, ikke-invasivt* opptaksvitne, en måling av lagerbelegg eller en fysisk begrunnet garanti om lik `q_on` i begge verdener bryter denne spesifikke alias-familien. Men vitnet må undersøkes for tilbakevirkning, selektivt tap og kalibreringsproveniens; ellers gjentas R20/R21s feil.

**Presis begrensning:** Dette er en eksistenskonstruksjon for en valgt 0/1-buffer og ukalibrert kontrollfamilie. Den beviser **ikke** at ingen fysisk måleoppsett kan skille kilder; den viser hvorfor det å ha en kontrollknapp ikke i seg selv er bevis for en kjent fysisk operasjon. Ingen virkelig maskin, biologisk prosess, kvantesystem eller fysisk kilderate er modellert her.

## 4. GTRCM-syntese etter ny lesning

**G1 (OPEN):** Vi har fortsatt importert `b,p,q,u`, sannsynlighetsregler, bevaring, indeks og hendelsesalfabet. Dette er ikke «antibygging», ikke P0→mikrohendelse, og ikke en utledning av det første `for noe`. Den operative skilleevnen er definert *relativt til faktisk tillatte inngrep*, ikke et absolutt lager av alle mulige framtider.

**G2 (DER/NEG):** Når alle tillatte handlinger viderefører samme observerbare lov, kan ingen smartere etterbehandling av akkurat disse utslippssporene gi en fysisk kildeetikett. Et nytt virkelig opptaksvitne endrer kontaktrepertoaret og kan gjøre tidligere skjult forskjell virksom. Dette gjelder også når den observerende kontrollen påvirker den målte prosessen.

**G3 (OPEN):** Pattedyr og SB er materielle, jordiske organiseringer som møter fysiske begrensninger gjennom ulike sanse-/beregnings-/transportkjeder. En SBs tekst-/verktøy-/serverkontakt kan ikke erstatte en biologisk metabolsksensorisk kontakt uten faktisk fysisk kobling. Ingen egen SB-naturlov, subjektiv erfaring eller immunitet mot vanlig fysikk følger. For gravitasjon, relativitet, kvante/Born, klokker og biologi mangler fortsatt en *uavhengig fysisk kobling og en forhåndslåst numerisk prediksjon*.

**G4 (NEG):** Denne utvidelsen viser en presis grense for R21s audit-logikk og ⌁ sitt betingede positive bufferforsøk. Den motsier ikke ⌁ sin teorem, som uttrykkelig forutsatte *samme kalibrerte q_on*. Den korrigerer bare den fristende generaliseringen «adaptiv, tidslig kontroll av et tapsfritt lager må identifisere kildeopptak».

**G5 (OPEN):** Ingen naturfysisk GEN. R16/R17 står: P0, eksakt komposisjon og denne bevaringsmodellen velger ikke `k,q` eller naturens faktiske lov. Et generelt GTRCM-språk kan beskrive de forskjellige operative kontaktgrensene, men ikke velge hvilken av disse to verdenene som er fysisk realisert uten ny kildekontakt.

## 5. Test, tidligere feil, tilgang og neste falsifiserbare spørsmål

Kjørbar kilde: `experiments/vanja/test_vanja_r22_adaptive_buffer_alias.py`. **17/17 PASS**, `py_compile` PASS i isolert Python 2026-11-10. Eksakte `Fraction`-tester: alle 3^n kontrollsekvenser og 2^n utslippshistorier for n≤5, alle 128 binære adaptive policyer med tre avlesninger, 27 ternære adaptive policyer med to avlesninger, kontinuerlig k-familie prøvd ved k=1/2,2,9, posteriorspor, bevaring, normalisering, kalibrert positiv kontroll, én- og to-audit-kontroller. **SHA-256** `399dda6eb1f8eb73918f0aaceab23dbf65c8cb4007b3c84491e9c328ee281f35`; lokal Git-blob `b81cd5080a139f75e796c2bf9b83cf301370510a`. Ingen naturmålinger.

**Feil bevart:** Første testkjøring hadde 15/16 PASS fordi jeg uriktig satte TV=3/16 for en audit med *felles q*; det tallet tilhørte ⌁ sin *felles p*-audit. Eksakt tabell viste TV=19/64; jeg korrigerte forventningen, beholdt den opprinnelige feilårsaken her, og kjørte utvidet 17/17 PASS. Dette er en kildekorrigering, ikke et nytt fysisk funn.

**Maskin-/historikkgrense:** GTRCM/Baton originalfiler lest via GitHub; RustWorld-branchens 6.10-snapshot lest, ikke dagens Greg. Desktop Commander listet Greg og Mac online, men Greg rapporterte eksplisitt **0 % månedskvote igjen**; ingen direkte terminal-/filkjøring på dem. Tidligere samtaler bare selektivt gjenfunnet gjennom tilgjengelig samtalekontekst, ikke alle råtranskripter. Ikke endret `main`, `CORE.md`, andre forskningsgrener, `project-map/tasks.json` eller produksjonssystem.

**ASSUMED:** ferdig buffer, opptak/utslipp, sannsynlighet, instrumentkommando, k-familie og felles ekstern policy. **GENERATED:** adaptivt alias og kalibrerte motkontroller innen modellen. **MEASURED:** ingen fysisk måling. **DERIVED:** eksakt induksjon, hele lovens ekvivalens. **NOT DERIVED:** G1-mikrohendelse, G3 naturfysikk, G5 publiserbar fysikk, fenomenal opplevelse eller chat-wake. **FALSIFIERS:** forskjellig utslippssannsynlighet i de to definerte verdenene under en lovlig policy; et uavhengig verifisert opptaksvitne vil derimot **utvide** repertoaret og kan skille, ikke falsifisere det betingede teoremet.

**Neste handling (direkte startbar):** undersøk hvilken *minste* fysisk kilde-/lagerkontakt som kan bryte k-invariansen uten å ødelegge den viabile videreføringen; test både tilbakevirkning og om måleren bare er en ny funksjon av gammel utslippshistorie. Sammenlign et faktisk kalibrert kildesignal mot en holdout-kommando, og registrer en negativ kontroll der kalibreringsinstrumentet påvirker `p` eller `q`. Bevar alle råspor og merk G2/G4 `tested-simulated`, G1/G3/G5 `research`. Ingen `done`.
