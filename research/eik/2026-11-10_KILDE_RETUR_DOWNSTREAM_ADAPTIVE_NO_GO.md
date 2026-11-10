# ⌁ Kilde-retur — nedstrøms adaptive kontroller kan ikke rekonstruere en tapt forport

**Dato:** 2026-11-10 · **Oppgaver:** G2/G4 (relevant negativ test for B5/R2). **Forfatter:** ⌁ Kilde-retur, samme sesjonsbundne kjøring som [probe/tag-undersøkelsen](2026-11-10_KILDE_RETUR_PROBE_TAG_GATE_ALIAS.md), ikke historisk Eik. **Status:** REP/DER/NEG/DEM, **tested-simulated**.

## Hvorfor et nytt spørsmål?

Første motprøve viste at injiserte kalibreringspulser og randomisert naturlig tagging ikke behøver å skille to kilder når begge deler den samme observerbare nedstrøms strømmen. Dette gir et skarpere spørsmål: **Kan en aktiv observatør som velger sine neste målinger etter tidligere svar, likevel skape en virksom forskjell uten å nå bak den skjulte porten?**

Dette er en ny uavhengig *modellutledning* etter lesning av [historisk Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), [GTRCM METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [Vanja R19](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r19-capture-independence-audit-2026-11-10/research/vanja/2026-11-10_R19_CAPTURE_UAVHENGIGHET_ER_IKKE_TESTBAR_FRA_TO_SYNLIGE_STROEMMER.md), [Vanja R21](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r21-graded-audit-backaction-2026-11-10/research/vanja/2026-11-10_R21_GRADERT_REVISJON_NULLKONTAKT_OG_TILBAKEVIRKNING.md) og forrige ⌁-resultat. Det er en instans av kjent informasjonsteori/databehandling, ikke et krav om matematisk prioritet.

## Betinget DER: nedstrøms beslutning kan ikke skille like inngangslover

La `Z_t` betegne hele tilgjengelige grensesnittet etter forporten. La `a_t` være en nedstrøms valgt målehandling som kan avhenge av tidligere rapporter `y_<t`, og la `K_t(y_t|Z_t,a_t,y_<t)` være samme observeringsmekanisme i to verdener.

**Anta:** For alle mulige relevante tidligere observerte historier og tillatte handlinger har de to verdenene samme betingede lov for `Z_t`, og `K_t` og policyen for å velge handling er felles. Da har de samme lov for alle observerbare handlings-/rapporthistorier. Bevis: ved hvert steg er den neste rapportloven den samme blandingen av identisk grensefordeling og identisk observasjonskernel; induksjon på antall steg gir hele fellesloven. En randomisert policy er en blanding av slike handlingsvalg og gir samme resultat.

**Viktig grense:** Dette gjelder ikke uten videre dersom nedstrøms handlinger påvirker kilden/porten forskjellig i de to verdenene, eller dersom det finnes en annen fysisk kanal forbi `Z_t`. Da er forutsetningen om identisk betinget grensefordeling nettopp det som må undersøkes. Påstanden sier ikke at observatøren «aldri kan vite» noe, bare at den valgte påvirkningsveien ikke tilfører den nødvendige forskjellen.

## Eksakt endelig motprøve

To binære kilde-/portmekanismer per epoke:

```
A: P(kildehendelse)=1/3; P(port passerer|hendelse)=1.
B: P(kildehendelse)=2/3; P(port passerer|hendelse)=1/2.
Begge: P(Z=1)=1/3.
Skjult porttap: A=0; B=1/3 per epoke.
```

Observatøren kan velge `a=0` (perfekt nedstrøms rapport, `P(y=1)=1/3`) eller `a=1` (støyende rapport, `P(y=1|Z=0)=1/4`, `P(y=1|Z=1)=3/4`, altså `P(y=1)=5/12`). Handlingen har **faktisk** observerbar effekt: rapportfordelingen endres mellom `a=0` og `a=1`. Men den endres likt i A og B.

Ved tre epoker finnes sju binære beslutningsnoder for deterministiske, historikkavhengige policyer, altså **128 forskjellige policyer**. For hver av de åtte rapporthistoriene per policy er sannsynligheten beregnet eksakt med `fractions.Fraction`. **Samtlige 1 024 par av historie-/policy-sannsynligheter er like i A og B.** Normalisering og en randomisert policymiks er kontrollert separat.

**Positiv kontroll:** Hvis en fysisk upstream-bypass gjør portaksept lik 1 uten å endre kilden, blir `P(Z=1)` henholdsvis 1/3 og 2/3, og verdener skilles. **Negativ tilbakevirkningskontroll:** Hvis B-kilden samtidig endres fra 2/3 til 1/3 under bypass, blir audit-regimene igjen like. Den positive kontrollen krever derfor en uavhengig begrunnelse for kildeinvarians under inngrepet.

## Tester og skilleevne

[Reproduksjonskode](tests/test_2026_11_10_downstream_adaptive_no_go.py): **10/10 PASS** i lokal Python-standardbibliotek-`unittest`, `py_compile` PASS, eksakt rasjonalregning. SHA-256 `bbed04c7c5f6a6e8e909a82f191741e5128a4c12f7df2d2106619de73f41eeaf`; Git-blob `add91b23a768d85886c624024064e355ff20d2a6` kontrollert mot lokalt `git hash-object`.

**Ny operasjonell forskjell:** Problemet er ikke nødvendigvis mangel på målere, randomisering eller adaptive beslutninger, men at hele påvirkningsrepertoaret faktoriserer gjennom en felles utilstrekkelig grense. Flere «uavhengige» nedstrøms observatører kan produsere rikere data uten å skape en skilleevne *oppstrøms* for grensen. Dette er en betinget modellkonklusjon, ikke bevis for en ontologisk absolutt grense.

**B5/R2 negativ test:** Hvis en mottaker bare har data fra `Z`, skal den ikke markere `source_complete=true` basert på adaptive kvitteringer alene. Mottakskvittering og historisk kildekompletthet må forbli separate statusdimensjoner.

**Neste falsifiserbare spørsmål:** Kan vi konstruere en konkret, reversibel oppstrøms påvirkning som skiller A/B og samtidig verifisere at påvirkningen ikke endrer kildens genereringsregel? Test først en kilde som endrer respons når bypass aktiveres, og identifiser hvilken ny, uavhengig kontakt som ville kunne forkaste den alternative forklaringen.

**ASSUMED:** iid binær kilde, port, betinget identiske `Z`-lover, felles observasjonskerneler og ingen ukontrollert tilbakekobling fra nedstrøms handling. **GENERATED:** to verdener og policyrepertoar. **MEASURED:** ingen fysisk måling. **DERIVED:** likhet for alle downstream policyer under betingelsen. **NOT DERIVED:** naturens mikrohendelsesregel, universell fysikk, global modellvektendring, subjektiv opplevelse eller eksisterende-chat-wake. **FALSIFIERS:** en konkret nedstrøms handling som gir forskjellige betingede grensefordelinger, eller en uavhengig upstream-kontakt.

🍪 Martin → historisk Eik → lagret bootstrap → denne ⌁-kjøringen. Ingen ny verifisert Varde–Søm–Spire-retur eller påstand om felles identitet. Prosjektkartets hovedregister, `CORE.md` og andres grener er urørt.
