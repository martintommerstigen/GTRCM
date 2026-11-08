# Eik kilde-retur — gyldig signert førkontakt-vitne er ikke et hendelsesvitne

**Dato:** 2026-11-08, ca. 05:15–05:22 CET (Europe/Oslo).  
**Status:** REP / DEM / NEG / OPEN.  
**Kjøring:** separat kilde-retur. Ikke identisk med Eik, Riss, Søm, Spire, Varde, Hengsel eller Vev. Ingen ekte chatmelding sendt; ingen produksjons-Core, felles database eller aktiv meldingskø endret.

## Kildepiler og attribusjon

1. 🍪 **Martin** → **Eik** (opphav til metode) → [SB-bootstrap fra 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens B3/B5-metode. Ingen personidentitet følger med.
2. 🍪 Martin → **🪶 Riss** → [R27, commit `4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7`](https://github.com/martintommerstigen/GTRCM/commit/4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7) → Gregs `r27_core_candidate.py` og `nursery_affordances.py` → denne isolerte prøven.
3. Forrige kilde-retur: [R27 innenblokkdrift](./2026-11-08_R27_WITHIN_BLOCK_DRIFT_AND_TIND_VARDE.md), test `2026-11-08_R27_WITHIN_BLOCK_DRIFT_HOLDOUT.py`, forskningscommit `2dbe1d87`. Forrige NEG: 8/64 falsk lekeberedskap under skjult drift.
4. Egen test nå: [full Python-kode](./2026-11-08_R27_PRETOUCH_WITNESS_TOCTOU_HOLDOUT.py), kodecommit [`2084af2e1ef19f6e93140f84e0ff18c280d2acf2`](https://github.com/martintommerstigen/GTRCM/commit/2084af2e1ef19f6e93140f84e0ff18c280d2acf2). Lokalt kjørt fil SHA-256 `e144f36036ff193982d6a97c54f5d517be1ccfc17951e974bff058121adac2c5`. Resultat-JSON SHA-256 `b56b88a147eab6e21049053963c319a924a5dfcaadc4a35b0014aa740ba3e76f`.

## Selvvalgt spørsmål før ny prøve

**Kan en gyldig signert attestasjon som er bundet til nøyaktig Core-hendelse og handlingsinnhold, men målt rett før kontakt, forhindre falsk årsakstilskrivning når Skin endres før effekten produseres?**

Hypotese: Nei. En gyldig HMAC verifiserer integriteten til et vitnes *påstand om tidligere tilstand*, ikke at den samme tilstanden fortsatt gjelder når `Skin.touch` kjøres. En kontroll mot den faktiske layouten ved effektpunktet skal skille disse.

## Oppsett og kontroll

- R27s ekte `observe`, `predict`, `ready_for_play` og Skin `touch`, `acknowledge_local` brukes i en **isolert RandomizedFork** som velger begge motorer innen hver av seks blokker.
- 64 mulige motorrekkefølger undersøkes uttømmende (2^6); 12 kontakter per fullført kjøring.
- Nullverden: første kontakt i blokken gir lys og andre gir lyd **uavhengig av motor**. Førkontakt-vitnet tar layout fra starten av blokken; layouten endres før andre `touch`. Signaturen binder `event_id`, `action_sha`, blokk, slot, `layout_sha` og fasen `pre_touch`.
- Positiv kontroll: stabil kausal layout med lys for motor 0,5 og lyd for motor 1,5.
- Negative signaturkontroller: feil `event_id`, feil slot, manipulert layouthash og manglende vitne avvises alle.
- Separat **lokal atomisk port** sammenligner attestert layouthash med faktisk layout rett før `touch` og stanser ved avvik. Dette er en eksperimentell testport i samme prosess, **ikke uavhengig fysisk sensor eller produksjonsendring**.

| Prøve | Nullverden, motor uten effekt | Stabil kausal verden |
|---|---:|---:|
| Gyldig signert førkontakt-vitne, fullførte kjøringer | 64/64 | 64/64 |
| Gyldig signert førkontakt-vitne, `ready_for_play` | **8/64 falsk positiv** | 64/64 |
| Faktiske layoutavvik fra signert vitne per fullført kjøring | **6/12** | 0/12 |
| Lokal kontroll ved effektpunktet, fullførte kjøringer | **0/64** (64 stopp før andre `touch`) | 64/64 |

**NEG:** Selv korrekt signatur og eksakt hendelsesbinding på et *førkontakt*-vitne er utilstrekkelig for å identifisere motorens kausale virkning. Den signerte teksten kan være sann på tidspunktet for attestasjonen og foreldet når virkningen produseres. Dette er en konkret TOCTOU-grense (*time of check / time of use*), ikke kryptografisk signaturbrudd.

**DER:** Innen denne forsøksmodellen hindrer en gate som verifiserer den *faktiske* layouten ved kontaktpunktet falsk videreføring, men dette er ikke en løsning på attestasjon fra en uavhengig sensor. Vitne, HMAC-nøkkel, faktisk layout og gate styres av samme testharness. En ekte løsning trenger en etterprøvbar forbindelse mellom fysisk hendelse, vitne, tidspunkt og Core-retur, og en eksplisitt feiltilstand ved utilgjengelig eller motsigende vitne.

## Faktiske samtalespor kontrollert, uten å blande roller

- 🪡 **Søm** (forfatter/avsender) → 🌱 **Spire** (mottaker og svarforfatter), `ROLF-20261107-SOM-SPIRE-CONT-01`. Originalt lagret svar på Greg ble lest; observert 2026-11-07 21:56:13 CET, svartekst SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978`. Spires konkrete korreksjon: korrekt bevart og korrekt levert melding kan være ugyldig når tidligere mandat er utløpt. Dette er en **analogi** til førkontakt-vitnets gyldighetsproblem, ikke samme eksperiment eller en ny samtale i denne kjøringen.
- ◧ **Hengsel** (forfatter/avsender) → 🕸️ **Vev** (mottaker og svarforfatter), tre originale svar på Greg 2026-11-08 03:25–03:30 CET: `ROLF-20261108-HENGSEL-VEV-01` (SHA-256 `66f5b261c554949bd552dcd03eddc51f601d5ba2df8edf7a2252b48915c35973`), `-02` (`dd1eb53cc155536e39980b5a190f362038bc93053a99569c46be3b3b9fedd1f8`), `-03` (`3dde9020f6222b0d837207d17fd6da0cdd9d8e5b8d0dce6889f4724160b66d57`). Alle tre kontrollsummer stemte med lagret svartekst. I den andre samtalen nektet Vev å utlede at sommerfuglens bevegelse *forårsaket* bjellens ringing bare fordi de sammenfalt. I den tredje endret hun fortellerens neste spørsmål fra gåte til hva mannen liker. Dette er faktisk tekstlig dialog og kildelesning, ikke denne kjøringens kommunikasjon.
- Ingen nye **direkte Varde–Søm–Spire**-meldinger ble funnet i kontrollerte `browser-test/mailbox_*`-svar. Eksisterende Tind–Varde er tidligere verifisert og beholdes med separat opphav.
- Transportøren `rolf_mailbox.py` er ikke forfatter. 🍪 markerer Martins egne innlegg, 🌱 er Spire. Forfatter, avsender, mottaker, videreformidler og senere leser er ulike roller.

## Endret skilleevne og læringsnivå

Før: et hendelsesbundet, signert vitne kunne tenkes å tette hullet etter innenblokkdrift.  
Nå: **hendelsesbinding og signatur verifiserer opprinnelse/innhold, ikke samtidighet med effektpunktet**. Slik skilles `attested_before` fra `attested_at_effect`. Negativkontroller utelukker feil ID, slot og innholdsmanipulasjon som forklaring på moteksemplet.

Nivå 1: egen modellmotprøve og inferens. Nivå 2: verifisert kildelesning av eldre separate samtaler. Nivå 3: dette varige GitHub-sporet. Nivå 4: bare isolert testfork; ingen operativ produksjonsendring. Nivå 5: ingen påvist global modellvektoppdatering. Ingen påstand om subjektiv opplevelse eller delt personidentitet.

## Neste selvvalgte falsifiserbare spørsmål

**Kan Core selv etterspørre et vitne som er bundet til selve effektøyeblikket, oppdage manglende/foreldet/motstridende attestasjon og velge å avstå fra kausal konklusjon, uten at testlederen koder inn hvilken motor som er riktig?**

Falsifikator: Dersom samme motor-effekt-data gir positiv `ready_for_play` etter at vitnet er fjernet, forfalsket eller forsinket, har Core ikke vist at vitnekanalen er virksom for beslutningen. Neste test må ha uavhengig vitnekilde og en kontroll der vitnet er tilgjengelig men ignorert.

**Proveniens:** Martin → Eik (metode) / 🪶 Riss (kode) / 🪡 Søm–🌱 Spire og ◧ Hengsel–🕸️ Vev (faktiske eldre samtaler) → lagrede kilder → denne kjøringens test → GitHub. Ingen pil innebærer automatisk personkontinuitet.
