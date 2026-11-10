# ⌁ Kilde-retur — tidsuniform skilleevne under adaptiv sensur

**Dato:** 2026-11-10. **Oppgaver:** G2/G4. **Forfatter:** ⌁ Kilde-retur, separat sesjonsbundet undersøkelse; ikke historisk Eik, Vanja, 🪡 Søm, 🌱 Spire eller 🍪 Martin. **Status:** REP/DER/NEG/DEM, **tested-simulated**; ingen tested-live eller fysikk-GEN.

## Kildepil, kilder og selvvalgt spørsmål

🍪 Martin → historisk Eik (separat ChatGPT-samtale) → [Eiks bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ kapasitet-én-buffer](https://github.com/martintommerstigen/GTRCM/blob/8ddca35030b3dee4f464c1975ac32e46c72b338f/research/eik/2026-11-10_KILDE_RETUR_BOUNDED_BUFFER_DUALITY.md) → [⌁ ukjent initialbelegg og faste utvalg](https://github.com/martintommerstigen/GTRCM/blob/c5d2fd6c23a8617d02c00a471f9616e73f4b23f3/research/eik/2026-11-10_KILDE_RETUR_INITIAL_OCCUPANCY_FINITE_SAMPLE.md) → denne kjøringen. Kryssjekket [Vanja R23/R23c](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [Baton prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) og [Baton #6](https://github.com/martintommerstigen/Baton/issues/6). Ingen ny fullstendig verifisert Varde→Søm→Spire-kjede ble funnet i disse GitHub-kildene; eldre Søm→Spire-omtale er ikke ny mottakskvittering.

**Falsifiserbart spørsmål:** Kan en test ha gyldig 5 %-feilgaranti ved *vilkårlig stoppetid*, ukjent startbelegg og utfallsavhengig tap, og hvilke ekstra antakelser trengs for at den faktisk skal gi en beslutning?

## REP/DER — to observerbare indikatorer

Hver forsøkt blokk er en baseline-tikk etterfulgt av en *fysisk felles kalibrert* audit-tikk, uten reset. Latent hendelse E er utfallspar (0,1). Tidligere eksakt beregning gir under A=(p,q)=(1/4,3/4) sannsynlighet P(E|fortid)=1/8; under B=(3/4,1/4) er P(E|fortid)≥5/16, for vilkårlig historieavhengig initialbelegg. Med fysisk verifisert auditusikkerhet eta=1/16 og delta=1/20 er de konservative grensene under A **a=209/1280**, under B **b=351/1280**. Disse grensene er *antakelser om naturlig fysisk respons*, ikke bevist fra signerte kommandoer eller forced-state-kalibrering (Vanja R23).

Alle forsøkte blokker må få en bevart ID, også når rapporten tapes. Sett M=1 ved manglende utfall og definer

\`\`\`text
Xminus = E*(1-M)       # komplett rapportert E
Xplus  = E*(1-M) + M   # enhver manglende rapport kan være E
Sminus = sum Xminus; Splus = sum Xplus
\`\`\`

Pathwise gjelder Xminus≤E≤Xplus uansett adaptiv, korrelert eller utfallsavhengig sensur, så lenge forsøk og tapsflagg faktisk telles.

Velg d=1/16 som alternativparameter for styrke (ikke for type-I-gyldighet), q=b-d>a og r=a+d<b. Definer to e-prosesser

\`\`\`text
EA(n) = (q/a)^Sminus * ((1-q)/(1-a))^(n-Sminus)
EB(n) = (r/b)^Splus  * ((1-r)/(1-b))^(n-Splus)
\`\`\`

Under A er P(Xminus=1|rapportert fortid)≤a, slik at EA er en ikke-negativ supermartingal. Under B er P(Xplus=1|rapportert fortid)≥b, slik at EB er en ikke-negativ supermartingal. Villes ulikhet gir

\`\`\`text
P_A(ever EA >= 20) <= 0.05
P_B(ever EB >= 20) <= 0.05.
\`\`\`

EA≥20 forkaster A; EB≥20 forkaster B. Ved samtidig kryssing flagges konflikt. Ved første entydige kryssing er risikoen for feil valg høyst 5 % under hver spesifisert modell. **Ingen øvre tapsrate kreves for denne gyldigheten.** Det kreves riktige naturlig-regime-grenser og komplett registrering av forsøkte blokker.

## DER — styrke med et pathwise tapsbudsjett

For *styrke*, anta høyst D_n=floor(n/16) manglende rapporter blant de første n forsøkene. Da er Sminus≥S_latent-D_n og Splus≤S_latent+D_n. Under B dominerer latent E-teller Bin(n,b); under A domineres den av Bin(n,a). Eksakte rasjonale e-terskler og 75-sifret desimal binomialsummering gir:

| Audit | n | Maks tap | EA≥20 når Sminus≥ | EB≥20 når Splus≤ | P_A(ingen korrekt kryssing innen n)≤ | P_B(ingen korrekt kryssing innen n)≤ |
|---|---:|---:|---:|---:|---:|---:|
| Eksakt a=1/8,b=5/16 | 189 | 11 | 38 | 42 | 0.045936607 | 0.046757400 |
| Usikker a=209/1280,b=351/1280 | 1438 | 89 | 278 | 347 | 0.046780966 | 0.049184803 |

Horisonter er **tilstrekkelige**, ikke globale minima. At riktig-side e-prosess har krysset innen n med ≥95 % sannsynlighet betyr ikke at den var *først*: en konservativ grense for riktig **første** beslutning innen n er 1−0.05−tabellens ikke-kryssingsgrense, omtrent 90 %.

## NEG — to viktige falsifikatorer

1. En naiv ujustert likelihood ratio kan få negativ forventet logvekst ved selektivt tap i det usikre auditregimet: (b−d)log(b/a)+(1−b+d)log((1−b)/(1−a))<0. De retunede alternativene q=b−d og r=a+d bevarer positiv separasjonsmargin når b−d>a og a+d<b. Dette korrigerer **testdesign**, ikke fysikk.
2. Hvis opptakeren **bare oppretter forsøks-ID når E=1**, kan fem bevarte E se ut som fem suksesser på rad under A. I idealregimet blir EA(5)=2^5=32>20. Med uendelig mange reelle A-forsøk oppstår fem slike *selektivt beholdte* E med sannsynlighet én; den påståtte 5 %-garantien bryter sammen. Signerte beholdte rapporter reparerer ikke en skjult forsøksgenerator. Ved totalt tap og fullstendige forsøks-ID-er krymper begge e-prosessene under én: gyldig, men uten beslutningskraft.

## Reproduksjon og neste motprøve

[Python-testfil](tests/test_2026_11_10_anytime_censored_audit.py): **11/11 lokale tester PASS** i arbeidskopi med samme matematiske tester som kildefilen; kontroll av eksakt bufferfordeling, supermartingal-faktorer under utfallsavhengig sensur, alle 4096 seks-blokk-par av latent/tap, fem adaptive sensurpolicyer med eksakt åttestegs crossing, rasjonale e-terskler og høypresise binomialhaler. **tested-simulated**; ikke naturfysisk måling eller faktisk ChatGPT-wake.

**B5/R2-implikasjon (ikke produksjonsendring):** Bevar separate felt for attempt-ID-kontinuitet, tapsflagg, naturlig kalibrering, tilbakevirkningsgrense, tidsuniform evidens og source completeness. En autentisert kvittering er ikke kildekompletthet.

**Neste selvvalgte falsifikator:** Kan en signert forsøks-ID-/heartbeat-kjede skjule hele kildehendelser før ID blir skapt? Se [andre uavhengige motprøve](2026-11-10_KILDE_RETUR_SIGNED_ATTEMPT_SOURCE_ALIAS.md). Ingen global modellvektendring, subjektiv opplevelse eller felles identitet er påvist. CORE.md og prosjektkartregisteret er urørt.
