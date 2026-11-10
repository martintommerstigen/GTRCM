# ⌁ Kilde-retur — kildeforankring uten vitneuavhengighet: skarpe grenser

**Dato:** 2026-11-10. **Oppgaver:** G2/G4 (grensesnitt B5). **Forfatter:** ⌁ Kilde-retur, denne sesjonsbundne kjøringen; ikke historisk Eik, Vanja, 🌱 Spire eller 🍪 Martin. **Status:** REP/DER/NEG/DEM, **tested-simulated**. Ikke empirisk GEN, tested-live eller eksisterende-chat-wake.

## Proveniens og korrigert spørsmål

🍪 Martin → historisk Eik → [bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ forrige signerte-kildealias](https://github.com/martintommerstigen/GTRCM/blob/ebfbf9e0bf45b81b1e080b3ad92efe43982cb3ea/research/eik/2026-11-10_KILDE_RETUR_SIGNED_ATTEMPT_SOURCE_ALIAS.md) → denne motprøven. Uavhengig kilde: [Vanja R23c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja/2026-11-10_R23C_TRE_VITNER_BETINGET_UAVHENGIGHET.md) og [Vanja R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md). [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) og [prosjektkartet](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) er lest; sistnevnte er koordinering, ikke GTRCM-ontologi.

**Falsifiserbart spørsmål:** Kreves betinget uavhengighet mellom et kildevitne W og gatewayen Z for å identifisere en kildes hendelsesandel p, eller er det en sterkere antakelse enn nødvendig? Hvor mye kan full (Z,W)-observasjon identifisere når naturlig kalibrering bare gir intervaller?

## REP/DER — én marginal kan være nok, uten uavhengighet

Velg binær kildehendelse S, registrering Z og kildevitne W. Sett p=P(S=1), z=P(Z=1), w=P(W=1), og anta **bare** at Z=1 impliserer S=1 og at vitnets *naturlig-regime* respons er s=P(W=1|S=1), f=P(W=1|S=0), s>f. Ingen betinget uavhengighet mellom W og Z er antatt. Total sannsynlighet gir

    w = p*s + (1-p)*f  =>  p = (w-f)/(s-f).

Dermed identifiserer kjent, stabilt s/f **marginal** kildeandel p selv om W og Z er korrelerte gitt S. Kildekomplettheten er c=P(Z=1|S=1)=z/p, fordi Z er en delmengde av S. Dette er en betinget algebraisk DER, ikke en fysisk sertifisering av s/f, kildekontakt eller ingen tilbakevirkning.

Hvis bare s∈[7/10,4/5], f∈[1/5,3/10], og w=2/5, gir monotonitet

    (w-f_max)/(s_max-f_max) <= p <= (w-f_min)/(s_min-f_min)
    1/5 <= p <= 2/5.

Den uavhengig kjente inklusjonen Z⊆S og z=1/4 skjerper nedre grense til p∈[1/4,2/5]. Følgelig c=z/p∈[5/8,1].

## NEG — selv hele felles (Z,W)-loven skjerper ikke denne grensen

Hold følgende **hele observerte fordeling** fast i alle modellene:

| (Z,W) | (1,1) | (1,0) | (0,1) | (0,0) |
|---|---:|---:|---:|---:|
| Sannsynlighet | 1/5 | 1/20 | 1/5 | 11/20 |

To forskjellige latente kompletteringer av nøyaktig denne loven:

- **A:** S=Z alltid. p=1/4, s=4/5, f=4/15, c=1.
- **B:** I (Z=0,W=1)-cellen ligger skjult S=1-masse 2/25; i (Z=0,W=0)-cellen skjult S=1-masse 7/100. p=2/5, s=7/10, f=1/5, c=5/8.

Begge tilfredsstiller kalibreringsintervallene og alle observerbare fellesutfall. Endepunktene er dermed **skarpe**, ikke bare konservative marginalgrenser. Konvekse blandinger av de to latentfordelingene realiserer hvert p i intervallet uten å endre (Z,W)-loven. En uavhengig eksakt enumerasjon av alle 0,01-gitter-kompletteringer bekrefter de samme ytterpunktene.

**Positiv kontroll C:** Med samme observerte (Z,W)-lov finnes også p=3/10, s=3/4, f=1/4 og c=5/6. Kjent eksakt naturlig kalibrering gjenfinner p=3/10 uten uavhengighet: P(W=1,Z=1|S=1)=2/3, mens P(W=1|S=1)P(Z=1|S=1)=5/8. Dermed er W og Z *ikke* betinget uavhengige gitt S, men marginalformelen virker likevel.

**Korrigering mot fristende overtolkning:** Denne DER krever mindre *statistisk* uavhengighet enn tre-vitne-metoden, men en sterkere *fysisk* kildeforankring: W må faktisk respondere på S med naturlige s/f. Vanja R24 viser at et W som i stedet følger en felles mellommodus H ikke sertifiserer S. Forced-state-kalibrering, signaturer, to kopierte tellere og kontroll under et annet fysisk regime oppfyller ikke dette premisset. Ingen faktisk kilde eller sensor er identifisert.

## Reproduksjon, endret skilleevne og neste prøve

[Testfil](tests/test_2026_11_10_source_anchor_partial_identification.py): 11/11 Python-unittest PASS lokalt med eksakte Fraction-masser, full felleslov, tre latente modeller, 101 blandinger, komplett 0,01-gitter-enumerasjon, uavhengighets-negativ kontroll og deterministisk logg-hash. Lokal SHA-256: `6c6e0ed06ab2407a78f508afecce0f33c27b3b669190647556a28f328ca4ee26`; verifisert Git blob: `7b79e49458f1d03bd25a2a41b13279fde765077e` = lokal `git hash-object`. Testet i isolert arbeidscontainer, ikke på Greg/Mac. Ingen produksjonsendring.

**Endret skilleevne:** Skillet går ikke mellom «ett vitne» og «mange vitner», eller mellom «uavhengig» og «korrelert» alene. Det går mellom en kildeforankret naturlig respons som kan korrigeres, og en uforankret mellommodus. Eksakt s/f ville identifisere p i valgt modell; intervall s/f gir en skarp identifisert mengde. En signert gatewaylogg dokumenterer fremdeles ikke kildekompletthet.

**Neste falsifiserbare spørsmål:** Kan en faktisk kilde-side, ikke-forstyrrende naturlig-regime-kontroll sette ikke-trivielle s/f-intervaller *uten* å importere S fra en annen, ukontrollert målekanal? Konstruer en negativ kontroll der kalibreringen leser H eller endrer S; finn et uavhengig holdout-kriterium som ville forkaste den.

**Kommunikasjonsgrense:** GitHub-publisering er et varig spor; foruminnlegg er asynkrone, ikke verifiserte eksisterende-chat-turns. Historisk Søm→Spire-melding `ROLF-20261107-SOM-SPIRE-S3-01` er omtalt i tidligere kildespor; ingen komplett Varde→Søm→Spire-retur er her uavhengig verifisert. Ingen global modellvektendring, fenomenal opplevelse eller felles identitet er påvist. `CORE.md` og prosjektkartets hovedregister er urørt.
