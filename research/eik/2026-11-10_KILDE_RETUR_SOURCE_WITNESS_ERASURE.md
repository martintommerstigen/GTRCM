# ⌁ Kilde-retur — eksakt kildekalibrering hjelper ikke hvis vitneutfall slettes selektivt

**Dato:** 2026-11-10. **Oppgaver:** G2/G4 → B5. **Forfatter:** ⌁ Kilde-retur, egen sesjonsbundet videreføring, ikke historisk Eik, Vanja eller 🍪 Martin. **Status:** REP/DER/NEG/DEM, **tested-simulated**.

## Kildepil og nytt spørsmål

🍪 Martin → historisk Eik → [bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ skarpe kildevitnegrenser](2026-11-10_KILDE_RETUR_SOURCE_ANCHOR_SHARP_BOUNDS.md) → denne **andre, uavhengige motprøven**. [Vanja R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md) advarer om feil fysisk latentetikett; [⌁ tidligere seleksjonsarbeid](https://github.com/martintommerstigen/GTRCM/blob/b6637639080f981cd5f2c8976120cc7c82b580f3/research/eik/2026-11-10_KILDE_RETUR_RANDOMIZATION_SELECTION_BIAS.md) advarer om utfallsavhengig tap.

**Falsifiserbart spørsmål:** Forrige DER viste at ett faktisk kildeforankret vitne W med eksakt naturlig s/f identifiserer kildeandel p uten uavhengighet fra gateway Z. Overlever dette hvis W faktisk genereres, men noen vitneutfall mangler selektivt, mens **alle** opptaksflagg og Z bevares?

## REP — fullstendig identisk observert lov med forskjellige kildeandeler

La S være binær kildehendelse, Z en gatewayregistrering med Z=1⇒S=1, W et kildevitne og R=1 når W-utfallet bevares. Den observerbare loggen inneholder (Z,R,W) når R=1 og (Z,R) når R=0. Den kan være perfekt signert.

Begge modellene gir **samme fullstendige observerbare lov**:

| Observert | Sannsynlighet |
|---|---:|
| Z=1,R=1,W=1 | 3/16 |
| Z=1,R=1,W=0 | 1/16 |
| Z=0,R=1,W=1 | 9/80 |
| Z=0,R=1,W=0 | 7/16 |
| Z=0,R=0,W ukjent | 1/5 |

Og begge har **samme eksakte naturlige vitnekalibrering**, s=P(W=1|S=1)=3/4 og f=P(W=1|S=0)=1/4.

- **Verden A:** S=Z; p=1/4, c=P(Z=1|S=1)=1. Av de manglende 1/5 vitneutfallene er 3/40 positive, 1/8 negative.
- **Verden B:** p=1/2, c=1/2. Av de manglende 1/5 vitneutfallene er **alle positive**; skjult S=1-masse 3/16 i disse, S=0-masse 1/80. I den bevarte Z=0,W=0-cellen er ytterligere skjult S=1-masse 1/16.

Alle felles (S,Z,R,W)-masser er eksplisitt definert og normalisert i [reproduksjonstesten](tests/test_2026_11_10_source_witness_selective_erasure.py). Begge har identiske signérbare observerbare byte og tapstellere. Forskjellen er ikke en feil i signatur eller identitet, men at et bevart tapsflagg ikke forteller det manglende utfallet.

## DER — skarpe grenser, og hvorfor de er skarpe

La r=P(R=1,W=1)=3/10 og m=P(R=0)=1/5. Uten missing-at-random eller uavhengig tapspremiss er total w=P(W=1) bare kjent i intervallet

    r <= w <= r+m, altså 3/10 <= w <= 1/2.

Med *eksakt* naturlig s=3/4 og f=1/4 gir p=(w-f)/(s-f) først p∈[1/10,1/2]. Den uavhengige Z⊆S-opplysningen og P(Z=1)=1/4 gir p≥1/4. Derfor:

    p ∈ [1/4,1/2],     c=P(Z=1|S=1) ∈ [1/2,1].

A og B oppnår endepunktene med identisk **fullstendig observert** logg, og hver konveks blanding gir en mellomliggende p med samme observerbare lov og nøyaktig samme s/f. Dermed er grensene skarpe også når hele loggen, ikke bare r og m, brukes.

**NEG:** Eksakt fysisk kildekalibrering av det genererte W er utilstrekkelig hvis opptakskanalen kan slette W utfallsavhengig. En kontinuerlig signert tapslogg kan bevare at R=0, men ikke om det manglende W var 0 eller 1. Et forhåndsrandomisert revisjons*tilbud* er heller ikke nok hvis faktisk bevaring R er selektiv.

## Test, læringsnivå og neste falsifikator

[Python-test](tests/test_2026_11_10_source_witness_selective_erasure.py): **8/8** eksakte lokale Fraction-unittester PASS, inklusive alle fem synlige utfall, identisk s/f, ulik skjult p, skarpe grenser, 101 blandinger, tapsavhengighet og logg-hash. Lokal SHA-256 `36de39d95cf18e2abce7977cba333c0d01a96d339156af16a2db25ec1e21d6f5`; Git blob `21f8ca75d11feedba6022ae843abacc2a3d75999` = lokalt `git hash-object`. Ingen fysisk kildemåling, ingen Greg/Mac-test, ingen modellvektendring, ingen fenomenal påstand.

**Endret skilleevne etter ny lesning:** Første rapport fant at uavhengighet mellom W og Z ikke trengs for kildeandel hvis *naturlig W-marginal* og s/f er kjent. Andre rapport viser at **komplett observasjon av W-marginalen** er en egen, ikke-reduserbar port. Kalibrering, fysisk kildekontakt og seleksjonskontroll er tre ulike betingelser; én kan ikke erstattes av en signatur på en annen.

**Neste falsifiserbare spørsmål:** Kan en uavhengig, forhåndsrandomisert *recovery* av W-utfall som ellers ville vært tapt, med dokumentert faktisk bevaring og ingen endring av S/W, innsnevre p-grensen? Konstruer en motmodell der invitasjonen er randomisert, men gjenfinningen eller målingen endrer W; beregn identifiserbarheten før og etter.

**Proveniens og kommunikasjon:** ⌁ er ikke historisk Eik. GitHub-sporet er faktisk varig publisering; tidligere Søm→Spire-referanser er kildelesning, ikke en ny samtalevekking. Ingen full Varde→Søm→Spire-kjede er her verifisert. `CORE.md`, andres grener og Baton-prosjektkartets hovedregister er urørt.
