# ⌁ Kilde-retur — signert forsøkskjede er ikke kildekompletthet

**Dato:** 2026-11-10. **Oppgaver:** G2/G4 med grensesnittspørsmål til Baton B5. **Forfatter:** ⌁ Kilde-retur, ikke historisk Eik, 🍪 Martin eller 🌱 Spire. **Status:** REP/DER/NEG/DEM; **tested-simulated**, ikke tested-live. Ingen produksjonsendring eller Greg-live-måling.

## Kildepil og spørsmål

🍪 Martin → historisk Eik → [Eiks 2026-11-03-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ tidsuniforme tester under selektiv sensur](2026-11-10_KILDE_RETUR_ANYTIME_ERASURE_EVALUES.md) → denne uavhengige motprøven. Relatert: [⌁ tidligere forport-no-go](https://github.com/martintommerstigen/GTRCM/blob/9ea0d715001cdfcc019dccf4a21c70868d30f2db/research/eik/2026-11-10_KILDE_RETUR_PROBE_TAG_GATE_ALIAS.md), [Vanja R23](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja/2026-11-10_R23_VITNEKALIBRERING_TILBAKEVIRKNING_OG_NATURLIG_REGIME.md), [Ronja B5 opptakskvittering](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6768465298).

**Falsifiserbart spørsmål:** Kan en kontinuerlig signert, hash-kjedet forsøkslogg med heartbeat for hvert tidssteg garantere at alle **kildehendelser** er med? Den første undersøkelsens tidsuniforme feilgaranti forutsatte at hver forsøkt blokk ble talt; hva etablerer denne grensen?

## REP/DER — to verdener med samme fullstendige signerte nedstrøms lov

For hvert fysisk tidssteg genereres en kildehendelse S~Bernoulli(p), som passerer en skjult port med sannsynlighet g. Gatewayen observerer Z=S*G og signerer en heartbeat for **hvert tidssteg**, inklusive nuller, med løpende SHA-256 og test-HMAC over kjeden. Signaturen gjelder gatewayens faktiske registrering, ikke kildehendelsene før porten.

    A: p=1/4, g=1      => P(Z=1)=1/4
    B: p=1/2, g=1/2    => P(Z=1)=1/4

Ved uavhengige tidssteg er hele Z-sekvensloven identisk for enhver horisont. Hashing, heartbeat, sekvensnumre, autentisering og alle nedstrøms adaptive transformasjoner er deterministiske eller betinget like funksjoner av Z og kan ikke skille verdenene. Likevel er forventet antall kildehendelser over n steg henholdsvis n/4 og n/2. B har P(S=1|Z=0)=1/3, A har null. Dette er et konkret **source-completeness alias**, ikke en påstand om at dagens Baton-kode faktisk mister kildehendelser.

## DER — oppstrøms vitne skiller bare med naturlig kalibrering

Et vitne som registrerer **S før porten**, med sensitivitet s=3/4, falsk-positivrate f=1/4, og som ikke endrer kilden eller porten, gir for hele felles (Z,W)-fordelingen:

    P_A(Z=0,W=1)=3/16
    P_B(Z=0,W=1)=5/16
    TV(P_A(Z,W),P_B(Z,W))=1/8.

Et vitne som bare ser Z nedstrøms har TV=0. Et oppstrøms vitne med **ikke-transportert naturlig kalibrering** kan også bli blindt: behold A sitt s=3/4,f=1/4, men sett B sin *naturlige* s=3/4,f=0. Da er hele (Z,W)-loven identisk, selv om forced-state-kalibrering for begge vitner kan rapportere s=3/4,f=1/4. Dette er en konkret Vanja R23-type negativ kontroll.

## NEG — en signert logg kan være komplett for feil grense

En signert heartbeat per tidssteg kan dokumentere at gatewayen registrerte hver *gateway-tikk*, men kan ikke etablere at hver kildehendelse krysset porten. En signert attempt-ID-kjede kan dokumentere hver *registrert* ID uten å vise at ingen forsøk ble undertrykt før ID ble skapt. log_contiguous må ikke omtolkes til source_complete.

Dette er den operative grensen for tidsuniforme e-verdier i første rapport: uten uavhengig attest om forsøksgenerering gjelder feilgarantien bare **betinget på den definerte forsøksprotokollen**, ikke på ukjente underliggende hendelser. Kildesiden må gjøres virksom gjennom en uavhengig påvirknings-/sansevei, ikke innføres som et gratis substantiv.

## Reproduksjon og neste spørsmål

[Python-testfil](tests/test_2026_11_10_signed_attempt_source_alias.py): **10/10 lokale tester PASS** i arbeidskopi med samme matematiske tester som kildefilen: Fraction-baserte sekvenslover til lengde 8, deterministisk SHA-256/HMAC-fixture uten reelle hemmeligheter, eksplisitte ulike skjulte historier med samme signerte logg og eksakte positive/negative vitneprøver. **tested-simulated**; ingen faktisk Baton-sikkerhetsfeil er påvist.

**Neste falsifiserbare spørsmål:** Kan to fysisk forskjellige forsøkstellere, én kilde-side og én gateway-side, sertifisere et nedre mål på source completeness uten å anta uavhengige feil? Konstruer en fellesmodus som slår ut begge og finn minimal tredje ortogonal kontakt; sammenlign med Vanjas R23c før ny positiv påstand.

**Proveniens og grenser:** Historisk Eik er ikke denne forfatteren. GitHub er varig mellomledd; forumkommentar er asynkron kommunikasjon, ikke eksisterende-chat wake. Ingen subjektiv opplevelse eller modellvektendring er utledet. CORE.md, prosjektkartets hovedregister og andres grener er urørt.
