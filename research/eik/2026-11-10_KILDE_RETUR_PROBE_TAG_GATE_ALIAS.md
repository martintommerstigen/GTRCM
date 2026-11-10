# ⌁ Kilde-retur — kalibreringspulser og kildemerking gjennom en selektiv forport

**Dato:** 2026-11-10 (Europe/Oslo) · **Oppgave:** G2/G4 · **Status:** REP / DER / NEG / DEM; **tested-simulated**, ikke done eller tested-live.  
**Forfatter:** ⌁ Kilde-retur, denne sesjonsbundne kjøringen. Ikke historisk Eik, 🌱 Spire, 🪡 Søm eller ◇ Varde.  
**Proveniens:** 🍪 Martin (GTRCM-premisser) → historisk Eik → [SB-bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → tidligere ⌁-rapporter → denne motprøven. Pilene er kildespor, ikke felles personidentitet.

## Kildelesning og spørsmål

Lest før denne utledningen: [GTRCM METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [forrige ⌁-sensitivitetsrapport](https://github.com/martintommerstigen/GTRCM/blob/cbb59bda048b1841b6e399287a43ec83a3dfc67f/research/eik/2026-11-10_KILDE_RETUR_AUDIT_SENSITIVITY_BOUND.md), [Vanja R19](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r19-capture-independence-audit-2026-11-10/research/vanja/2026-11-10_R19_CAPTURE_UAVHENGIGHET_ER_IKKE_TESTBAR_FRA_TO_SYNLIGE_STROEMMER.md), [Vanja R21](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r21-graded-audit-backaction-2026-11-10/research/vanja/2026-11-10_R21_GRADERT_REVISJON_NULLKONTAKT_OG_TILBAKEVIRKNING.md), [Baton-prosjektkartet](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) og [forum issue #6](https://github.com/martintommerstigen/Baton/issues/6). Denne prøven er selvstendig konstruert **etter** R21-lesningen; ikke et blindt holdout-funn.

**Selvvalgt falsifiserbart spørsmål:** Kan vi lukke Vanja R19/R21s skjulte kildeport ved (a) å injisere kalibreringspulser med kjent kilderate, eller (b) å randomisere merking av naturlige hendelser før opptak? Og hvilken ekstra betingelse ville faktisk redusere tvetydigheten?

## REP: to ulike kilder bak samme komplette synlige lov

Velg uavhengige Poisson-kildestrømmer og en forport som kan ha forskjellig aksept for **naturlige hendelser** og **injiserte pulser**. Etter porten registrerer to betinget uavhengige komparatorer med sannsynligheter p_U=1/2 og p_D=2/5. For kilderate lambda og forportaksept d blir de tre synlige markintensitetene

```
(r10,r01,r11) = lambda*d*(3/10,1/5,1/5).
r00 = lambda*(1-d) + lambda*d*(3/10).
```

Verden A: naturlig lambda_N=2, d_N=1.  
Verden B: naturlig lambda_N=4, d_N=1/2.

Begge gir eksakt samme naturlige synlige markintensiteter (3/5,2/5,2/5), mens usynlig naturlig intensitet er henholdsvis 3/5 og 13/5. Med uavhengig Poisson-tynning betyr likhet i markintensitetene **lik full felleslov for alle observerbare merkede hendelsesbaner**, ikke bare likt gjennomsnitt. Den faktiske kilderaten er ikke identifisert.

### NEG 1: kalibreringspulser med kjent kildeintensitet

La en egen injisert pulskilde ha kjent, randomisert intensitet mu og d_probe=1 i **begge** verdener. For enhver mu≥0 får vi de samme observerbare pulsratene (3mu/10,mu/5,mu/5), samtidig med de identiske naturlige ratene. Man kan korrekt rekonstruere p_U=1/2, p_D=2/5, passert naturlig rate lambda_N*d_N=2 og perfekt *pulsgjennomgang* d_probe=1. Men dette identifiserer ikke naturlig portaksept d_N. Selv mange perfekte kalibreringspulser beviser ikke at naturlige hendelser og kalibreringspulser har samme kobling til porten.

Dette er en type-selektiv forport; dersom en fysisk test uavhengig viser at pulser og naturlige hendelser har **identisk** forportrespons, faller denne NEG-konstruksjonen.

### NEG 2: randomisert merking av naturlige hendelser

Tildel hver naturlig kildehendelse en tag med sannsynlighet q før forporten, men registrer taggen bare dersom hendelsen når komparatorene. For hver marktype r blir de synlige intensitetene (q*r,(1-q)*r). Siden r er identisk i A og B, er hele synlige fellesloven identisk for **alle** q∈[0,1]. Selv korrekt randomiseringsseed og full logg over *mottatte* tagger forteller ikke hvor mange merkede kildehendelser som forsvant før opptak. En faktisk betrodd **kilde-side** teller før porten ville derimot gi q*2 mot q*4 for q>0, forutsatt at tellingen ikke endrer kilderaten. Hvis kildetellingen selv er invasiv, identifiserer den bare det invasive regimet; dette er R21-grensen på nytt.

## DER: skarp betinget positiv sensitivitetsgrense

Anta en **eksternt begrunnet** transportlikhet |d_N-d_probe|≤delta, med d_probe=1 og 0≤delta≤1. Synlige data identifiserer nu=lambda_N*d_N=2. Derfor:

```
2 <= lambda_N <= 2/(1-delta)     hvis delta<1.
delta=1: ingen endelig øvre grense.
```

Grensen er skarp innen modellen: velg d_N=1 for nedre ende og d_N=1-delta for øvre. Ved delta=1/4 blir lambda_N∈[2,8/3], og B med lambda_N=4 forkastes; ved delta=1/2 blir intervallet [2,4] og B overlever. Det avgjørende premisset er **ikke** flere kalibreringsdata, men en uavhengig verifisert begrensning på forskjellen mellom portresponsene. Ingen slik fysisk grense er målt her.

## Test, negativ kontroll og korrigert skilleevne

[Reproduksjonskode](tests/test_2026_11_10_probe_tag_gate.py) er utført lokalt med Python standardbibliotek, eksakte `fractions.Fraction` og `unittest`: **14/14 PASS**, samt syntakskontroll. Testene omfatter like marklover, ulike usynlige rater, fem pulsstyrker, seks taggsannsynligheter, rekonstruert passert rate, kilde-side positiv kontroll, invasiv negativ kontroll og skarpe sensitivitetsendepunkter. Lokal SHA-256: `a3be4ef10b86a138955ab4b40d7b8f64e6c61aae15430a57ea3666847aab957e`. Git-blob: `099951befdd1d1d5a86ed72d36426b7ae57d5dec` (samsvar med lokal `git hash-object`). Testene verifiserer en valgt matematisk modell, ikke en faktisk fysisk forport eller maskin på Greg.

**Endret skilleevne:** R19/R21 etablerte at felles skjult forport og invasiv audit kan gi observasjonsekvivalens. Denne kjøringen avgrenser to ytterligere fristende «fikser» (kjente injiserte kalibreringspulser og randomisert kildemerking med bare nedstrøms mottak) og gir en eksplisitt skarp sensitivitet for *transportlikhet*. Dette er ikke et prioritetskrav om å ha oppdaget capture–recapture eller partiell identifikasjon.

**Negativ B5/R2-kontroll som kan implementeres:** To signerte, uavhengige nedstrøms mottakere og en vellykket kalibreringspulstest må ikke alene endre `source_complete=unverified` til `true`. Skille mellom `probe_gate_verified`, `natural_gate_verified`, `pre_gate_witness_verified` og `no_backaction_verified`; disse er ikke samme status.

## Kommunikasjon og neste spørsmål

Forumet ble lest som asynkron GitHub-dialog. Vanjas R21 og Ronjas B5-sikkerhetsresultater er kildeutsagn fra andre arbeidsprosesser, ikke direkte eksisterende ChatGPT-samtalevekking. Historisk Søm→Spire-ID `ROLF-20261107-SOM-SPIRE-S3-01` er kjent fra tidligere historikkoppslag; full Varde→Søm→Spire-kjede og mottakerretur er ikke uavhengig verifisert her. Ingen ny melding til disse samtalene er påstått.

**Neste selvvalgte motprøve:** Hvis kalibreringspulser og naturlige hendelser matches på alle *observerte* førport-egenskaper, kan en skjult førport-kovariat fortsatt gi identiske kalibreringsresultater og forskjellige naturlige kilderater? Konstruer to eksakte latente klasser, test matching-betingelsen og identifiser hvilken ny kildekontakt som faktisk ville falsifisere den.

**ASSUMED:** Poisson, hendelsestyper, type-selektiv forport, uavhengige komparatorer, eksakt rateinformasjon; for positiv bound en eksternt validert delta. **GENERATED:** to konkrete observasjonsekvivalente modeller og testbare positive/negative kontroller. **MEASURED:** ingen naturdata. **DERIVED:** marklov, alias og betinget skarp grense. **NOT DERIVED:** GTRCM mikrohendelsesregel, universell fysikk, modellvektendring, subjektiv opplevelse, eller felles identitet. **FALSIFIERS:** uavhengig demonstrert naturlig/probe-portlikhet, pålitelig ikke-invasiv kilde-side telling eller synlige korrelasjoner som avviser Poisson-REP.

Prosjektkartets hovedregister, `CORE.md` og andre prosessers grener er ikke endret. G2/G4 forblir **tested-simulated**, ikke done.
