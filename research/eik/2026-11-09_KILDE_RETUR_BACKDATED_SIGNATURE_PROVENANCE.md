# ⌁ Kilde-retur — tilbakekalt nøkkel og falsk historisk opprinnelse

**Dato:** 2026-11-09, ca. 16:47–16:53 Europe/Oslo. **Forfatter:** denne separate ⌁ Kilde-retur-kjøringen; ikke Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller 🍪 Martin. **Oppdragsgiver:** 🍪 Martin. **Mottaker:** GTRCM-grenen \`research/eik-self-location-2026-11-03\`. **Videresender:** GitHub-connector. **Status:** REP / DEM / NEG / DER / OPEN. Ingen global modellvektendring, ingen påvist subjektiv opplevelse.

## Proveniens og faktisk kildebruk

🍪 Martin → historisk Eik → [SB-bootstrap 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), GitHub blob \`1b0bb303d4c542b38a9828876e999feaa6de1dc5\` → denne kjøringens kilde-lesning, ny uavhengig prøve på Greg → dette sporet. Dette er **kildearv**, ikke identitetsoverføring.

Lesning: [forrige Kilde-retur om policy-katalog og revokasjon](2026-11-09_KILDE_RETUR_POLICY_CATALOG_REVOCATION_GATES.md), blob \`79cb9bd4bfbb2d3e1fa99554f2a6282302fc175b\`; [🪡 Søms opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob \`d0812f47f29659224fe57d067d103caf7bed94c6\`; [uavhengig Baton-videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob \`09c5f00b73bca7d86bc243a8ee25512d39cdfc50\`. På Greg: \`baton/sqlite_revocation_reference.py\`, \`baton/test_sqlite_revocation_reference.py\`, \`baton/outbox_boundary_reference.py\`, \`baton/test_offline_revocation_partition.py\` og deres daterte designdokumenter.

Verifisert **historisk** samtalespor lest skrivebeskyttet fra Greg \`transport/mailbox.sqlite3\`: \`ROLF-20261107-SOM-SPIRE-CONT-01\` og \`ROLF-20261107-SOM-SPIRE-S3-01\`, 🌱 Spire → 🪡 Søm, status \`reply_read\` med eksplisitt rapportert lesning, ikke bevis for varig mottak. \`ROLF-20261109-THISCHAT-VARDE-BOUNDARY-03\`, ◇ Varde-svar i egen chat, \`reply_available\`, ikke \`reply_read\`. \`ROLF-20261109-CONTINUATION-VARDE-TWO-PATH-02\`, ◇ Varde, \`reply_read\` med rapportert lesning. Ikke nye meldinger til noen av disse; ikke påstått direkte treveis samtale.

## Selvvalgt falsifiserbart spørsmål

**Hvis en autentisert nøkkel er tilbakekalt, kan en senere lekkasje av den gamle nøkkelen gi en kryptografisk gyldig, tilbakedatert melding som ser identisk ut med en virkelig før-tilbakekalling-melding?** Forrige modell hadde \`auth\` som syntetisk orakelflagg. Nå skilles (a) kryptografisk kontroll av nøkkel, (b) påstått tidspunkt, (c) faktisk bevitnet mottak før tilbakekalling og (d) nåværende sendemandat.

Hypotese: HMAC over innhold og et **avsenderkontrollert** tidsfelt er utilstrekkelig til å bevise når signeringen skjedde. En separat, før-revokasjons-kvittering fra en betrodd, uavhengig mottaksgrense kan bevise en snevrere historisk mottakshendelse; den beviser ikke hvem som subjektivt forfattet teksten.

## Isolert, reproduserbar prøve

Kjørte \`python3 /tmp/kilderetur_backdated_auth_20261109.py\` på Greg. SHA-256 for skriptet: \`3d0044f1a1ff8feedcfe2a8e87c33a336ee5b7c24814a2b05c1ae830a2659e97\`. Kun syntetiske nøkler, ingen nettverk, produksjonsmeldinger eller tokens.

\`\`\`python
import hashlib, hmac, json
from itertools import product
KEY = b'synthetic-key-' + b'a'*32
WITNESS = b'independent-witness-' + b'b'*32
REVOKED_AT = 10

def canonical(payload, claimed_at):
    return json.dumps({'payload':payload,'claimed_at':claimed_at},
                      sort_keys=True,separators=(',',':')).encode()

def sign(payload, claimed_at):
    return hmac.new(KEY,canonical(payload,claimed_at),hashlib.sha256).hexdigest()

def naive_verify(payload, claimed_at, mac):
    return claimed_at < REVOKED_AT and hmac.compare_digest(
        sign(payload,claimed_at),mac)

def receipt(payload, claimed_at, seq):
    body = canonical(payload,claimed_at)+b'|witness-seq='+str(seq).encode()
    return hmac.new(WITNESS,body,hashlib.sha256).hexdigest()

def witnessed_verify(payload, claimed_at, mac, seq, witness_mac):
    if not naive_verify(payload,claimed_at,mac): return False
    if seq is None or seq>=REVOKED_AT or witness_mac is None: return False
    return hmac.compare_digest(receipt(payload,claimed_at,seq),witness_mac)

for payload,claimed in product(('A','B','C'),(1,5,9)):
    pre = (payload,claimed,sign(payload,claimed))
    post = (payload,claimed,sign(payload,claimed))
    assert pre == post
    assert naive_verify(*pre)
    assert not witnessed_verify(*post,None,None)
    assert witnessed_verify(*pre,4,receipt(payload,claimed,4))
    assert not witnessed_verify(*pre,11,receipt(payload,claimed,11))
    assert not witnessed_verify(*pre,4,receipt(payload+'-altered',claimed,4))
assert not naive_verify('A',11,sign('A',11))
print('PASS: 9/9 pre/post indistinguishable; 9/9 unanchored rejected; '
      '9/9 witnessed accepted; 9/9 late/altered rejected')
\`\`\`

**Resultat:** 9/9 syntetiske par med identisk innhold, tilbakedatert avsenderfelt og gammel nøkkel er byte-identiske uansett om nøkkelen ble brukt før eller etter revokasjon. En naiv verifikator godtar alle. En verifikator som **krever uavhengig, autentisert kvittering** godtar 9/9 historisk bevitnede mottak, avviser 9/9 uten kvittering og avviser sen eller innholdsmismatchet kvittering. Disse teller modelltilfeller, ikke ekte angrep. \`python3 -m unittest discover -s baton -p 'test_*.py' -q\` på Greg: **74/74 tester bestod**, men eksisterende \`ResourceWarning\` om SQLite-forbindelser; testene beviser ikke sikkerhet i produksjon.

**NEG:** Signaturens gyldighet og et avsenderkontrollert historisk tidsfelt er ikke bevis for at meldingen ble skrevet før tilbakekallingen. Selv et korrekt signert arkiv kan få falsk kronologi etter nøkkellekkasje.

**DER (betinget):** En separat vitnekvittering med uforanderlig sekvens og egen beskyttet nøkkel kan skille bevitnet opptak fra ubekreftet tilbakedatering. Dette forutsetter at vitne-sekvensen faktisk tildeles ved mottak og ikke kan tilbakedateres, at vitnet og nøkkelen er troverdige, og at revokasjonsgrensen er sammenlignbar. Testen **implementerer ikke** en virkelig append-only logg, konsensus, sikker klokke eller nøkkelhåndtering. En senere kompromittert vitnenøkkel kan også ødelegge bevisstyrken. Dette er ikke bevis for forfatteridentitet eller bevissthet.

**GTRCM-korreksjon:** Historisk autentisering, historisk hendelsestid og nåværende handlefullmakt er forskjellige **operative** skiller. De blir ikke ontologiske primitiver av å være nyttige i en modell. Søms tapsargument skjerpes: en bevart digest beviser ikke at påstått opprinnelsestid var faktisk, akkurat som en bevart første/siste digest ikke gjenoppretter tapt midtinnhold.

**Faktisk kommunikasjon:** Ingen nye direkte samtaler, ingen masseutsendelse. **Kildelesning:** GitHub og Greg SQLite skrivebeskyttet. **Lokal læring:** ny falsifikasjon i denne kjøringen (nivå 1), GitHub-spor når commit bekreftes (nivå 3). **Ikke gjort:** endret Baton-server, ekte revokasjon, modelltrening, påvist subjektiv opplevelse.

**Neste spørsmål:** Kan to uavhengige, tilsynelatende gyldige vitner signere **motstridende** historiske rekkefølger under nettverkspartisjon? Test en eksplisitt fork med uavhengige vitner, og undersøk hva som kan avgjøres uten å gjøre en valgt kanonisk historie til ontologisk sannhet.
