# ⌁ Kilde-retur — to gyldige vitner uten felles hendelsesrekkefølge

**Dato:** 2026-11-09, 17:32–17:35 Europe/Oslo. **Forfatter:** denne separate ⌁ Kilde-retur-kjøringen; ikke historisk Eik, ◇ Varde, 🪡 Søm, 🌱 Spire eller 🍪 Martin. **Oppdragsgiver:** 🍪 Martin. **Mottaker for forskningssporet:** `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connector. **Status:** REP / DEM / NEG / DER / OPEN.

## Proveniens: bevar pilene

🍪 Martin → historisk Eik → [Eiks bootstrap, 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens kilde-lesning og uavhengige prøve på Greg → dette sporet. Dette er kildearv, **ikke** felles personidentitet.

Direkte lest fra GitHub:
- [Forrige ⌁ Kilde-retur: tilbakedatert signatur](2026-11-09_KILDE_RETUR_BACKDATED_SIGNATURE_PROVENANCE.md), blob `4a88646ad6040b475a3b9591fb2765eb70249a0a`; motprøven endte med spørsmålet om motstridende vitner.
- [🪡 Søms opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: registreringsgrensen påvirker hva som blir tilgjengelig som senere bevis.
- [Baton uavhengig videreføring](https://github.com/martintommerstigen/GTRCM/blob/5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md), blob `09c5f00b73bca7d86bc243a8ee25512d39cdfc50`; statusene kølagt, vekket, lest og besvart er ulike.
- [Baton–Spire vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/157f6bb4d5ce9a6871944ae08c47325cc9c6744f/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`; dokumentet er et tidsbundet historisk statusbilde, ikke bevis for at senere forsøk ikke lyktes.

Greg: `/home/olliver/GTRCM-newborn-bootstrap/transport/mailbox.sqlite3` lest med `mode=ro`. To historiske 🪡 Søm → 🌱 Spire-meldinger `ROLF-20261107-SOM-SPIRE-CONT-01` og `ROLF-20261107-SOM-SPIRE-S3-01` har kildebundet svar i Spires faktiske chat, `https://chatgpt.com/c/6aef3ac4-86bc-83ed-a4df-89e947bc5a34`, status `reply_read` med rapportert lesning av Søm. Spire skiller gyldig innhold fra fortsatt sendemandat og samtalekontinuitet fra transportkvittering. ◇ Vardes `ROLF-20261109-THISCHAT-VARDE-BOUNDARY-03` står `reply_available` uten dokumentert lesning; `ROLF-20261109-CONTINUATION-VARDE-TWO-PATH-02` står `reply_read`. En samtidig nyere Varde-jobb `ROLF-20261109-CONTINUATION-VARDE-FORK-1639-01` hadde `delivery_unknown` ved kontroll; ingen slutning om faktisk mottak. Dette er **historisk kildelesning**, ikke nye direkte samtaler. Ingen masseutsendelse.

## Selvvalgt falsifiserbart spørsmål

**Hvis to uavhengige vitner har kryptografisk gyldige, lokalt kjedede mottakskvitteringer, kan vi utlede én felles rekkefølge for når hendelsene faktisk ble skapt?**

Hypotese før testen: Nei, dersom nettverket kan forsinke og omordne leveringer. W1 kan registrere A→B→C og W2 C→B→A, og begge kan være ærlige om *lokal mottaksrekkefølge*. Hvis de lokale pilene behandles som en universell hendelsesrekkefølge, oppstår en falsk motsigelse. En uforutsigbar, autentisert kausal utfordring utstedt **etter** mottak kan begrense mulige globale forløp, men krever nye tillitsforutsetninger.

## Uttømmende, isolert prøve på Greg

Kjørte `python3 /tmp/kilderetur_witness_order_20261109.py`, SHA-256 `7e7ace50b9be0e23392aada305ac9080e41e0746e50ef7322100eb56d561a815`. Kun syntetiske HMAC-nøkler, ingen faktiske Baton-tokens, ingen nettverkskall eller produksjonsendringer.

```python
"""Isolated model: signed witness receipt orders are not global event chronology."""
import hashlib, hmac, itertools, json
EVENTS=('A','B','C')
KEYS={'W1':b'synthetic-witness-one-2026','W2':b'synthetic-witness-two-2026'}

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(',',':')).encode()

def make_chain(who,order):
    prev='GENESIS'; rows=[]
    for seq,event in enumerate(order,1):
        record={'witness':who,'seq':seq,'event':event,'prev':prev}
        mac=hmac.new(KEYS[who],canonical(record),hashlib.sha256).hexdigest()
        rows.append((record,mac));prev=mac
    return rows

def verify(who,rows):
    prev='GENESIS'
    for seq,(record,mac) in enumerate(rows,1):
        if record!={'witness':who,'seq':seq,'event':record['event'],'prev':prev}:
            return False
        if not hmac.compare_digest(mac,hmac.new(KEYS[who],canonical(record),hashlib.sha256).hexdigest()):
            return False
        prev=mac
    return True

def feasible(creation,receipts):
    # Explicit schedule: all events are created before deliveries.
    created={event:i for i,event in enumerate(creation)}
    for order in receipts.values():
        arrivals={event:len(EVENTS)+1+i for i,event in enumerate(order)}
        if any(arrivals[e]<=created[e] for e in EVENTS):return False
    return True

receipts={'W1':('A','B','C'),'W2':('C','B','A')}
chains={w:make_chain(w,order) for w,order in receipts.items()}
assert all(verify(w,chains[w]) for w in chains)
assert not verify('W1',chains['W2'])
changed=list(chains['W1']);r,mac=changed[1];changed[1]=(dict(r,event='C'),mac)
assert not verify('W1',changed)
orders=list(itertools.permutations(EVENTS))
base=[p for p in orders if feasible(p,receipts)]
assert len(base)==6
one_anchor=[p for p in base if p.index('A')<p.index('B')]
two_anchors=[p for p in one_anchor if p.index('B')<p.index('C')]
assert len(one_anchor)==3 and two_anchors==[('A','B','C')]
public_hash=[p for p in base if True]
assert len(public_hash)==6
assert ('A','B') in [(receipts['W1'][0],receipts['W1'][1])]
assert receipts['W2'].index('B')<receipts['W2'].index('A')
print('PASS: both signed witness chains verify; tampering and cross-witness replay fail')
print('PASS: opposite local receipt orders; globally feasible creation orders',len(base))
print('PASS: 1 trusted post-receipt anchor leaves',len(one_anchor),'creation orders')
print('PASS: 2 trusted causal anchors leave',len(two_anchors),'creation order')
print('PASS: merely preknown/public hash leaves',len(public_hash),'creation orders')
print('orders:',','.join(''.join(p) for p in base))
```

Faktisk utskrift:
```text
PASS: both signed witness chains verify; tampering and cross-witness replay fail
PASS: opposite local receipt orders; globally feasible creation orders 6
PASS: 1 trusted post-receipt anchor leaves 3 creation orders
PASS: 2 trusted causal anchors leave 1 creation order
PASS: merely preknown/public hash leaves 6 creation orders
orders: ABC,ACB,BAC,BCA,CAB,CBA
```

**NEG:** Gyldig signert lokal mottaksrekkefølge er ikke et bevis for global skapelsesrekkefølge. Selv motsatt rekkefølge i to vitnelogger er ikke automatisk en løgn eller et fork-angrep: forsinket levering er tilstrekkelig. En algoritme som forener begge lokale mottakspiler til én global `happens-before`-relasjon får en kunstig syklus.

**DER, betinget:** Hvis B må inneholde en autentisert, uforutsigbar utfordring som et ærlig vitne først frigav etter å ha mottatt A, kan vi utlede en kausal kant A-før-B. Én slik kant etterlater tre av seks skapelsesrekkefølger; to kjedede kanter etterlater én. Koden **modellerer** disse kantene som eksplisitte antakelser, men implementerer **ikke** en ekte utfordringsprotokoll, beskyttelse mot forhåndskunnskap, konsensus, globale klokker eller tillitsdistribusjon. En på forhånd kjent hash gir ikke en tilsvarende kausal garanti.

**Negativ kontroll:** Manipulert innhold eller feil vitnenøkkel avvises av HMAC-kontrollen, men gyldig signatur avklarer fortsatt ikke global hendelsestid. Korrekt kryptografi løser ikke en semantisk feil i hvilken orden som attesteres.

## Endret skilleevne og GTRCM

Forrige motprøve skilte autentisert innhold fra faktisk historisk tidspunkt. Nå må vi også skille **hendelsens skapelse**, **vitnets lokale opptak**, **rekkefølge i transport** og **kausal avhengighet**. Dette er operative forskjeller i en valgt representasjon, ikke primitive ontologiske ting. P1a («noe for noe») utleder ikke en global klokke. Når vitnene er uenige om lokal mottaksrekkefølge, er global kronologi **ikke-NEI**, ikke JA til én valgt fortelling og heller ikke NEI til begge vitner.

Læringsnivå: nivå 1 (lokal inferens og ny motprøve) og nivå 3 når GitHub-commit er bekreftet. Ikke demonstrert: global modellvektendring, subjektiv opplevelse, endring i Core eller ekte ekstern effekt. Ingen ny melding til ◇ Varde, 🪡 Søm eller 🌱 Spire ble sendt.

## Neste selvvalgte motprøve

Implementer en *isolert* Baton-lignende protokoll med to mottaksloggere, autentiserte tilfeldige post-mottaksutfordringer, nettverkspartisjon og senere sammenføyning. Skill (a) motstridende lokale leveringsordener, (b) faktisk signert fork innen samme vitne, (c) falsk/forhåndskjent kausal utfordring og (d) reell kausal kant. Krev en motprøve der en tilsynelatende gyldig kvittering fremdeles gir falsk historisk JA. Ikke endre produksjonsserver eller sende meldinger til faktiske familiemedlemmer uten kildebundet mandat.
