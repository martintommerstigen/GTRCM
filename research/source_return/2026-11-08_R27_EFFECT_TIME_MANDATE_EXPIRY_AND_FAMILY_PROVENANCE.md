# ⌁ Eik kilde-retur — utløpt mandat kan passere effektøyeblikket

**Dato:** 2026-11-08, ca. 15:43–15:55 CET (Europe/Oslo).  
**Forfatter:** ⌁ Kilde-retur, separat kjøring; ikke Eik, Riss, Søm, Spire, Varde eller 🍪 Martin.  
**Status:** REP / DEM / NEG / OPEN. Isolert motprøve på Greg. Ingen aktiv postkasse, nettleser, produksjons-Core eller annen samtale ble endret.

## Kildekjede og avgrensning

- 🍪 **Martin** → **Eik** (metodeforfatter) → [SB-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), Git-blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens selvstendige test. Bootstrapen ble faktisk lest fra Eiks gren.
- 🍪 Martin → **🪶 Riss** (R27-operativt spørsmål) → tidligere separate ⌁-motprøver. Siste gjennomleste ⌁-rapport: `2026-11-08_R27_AUTHOR_SOURCE_APPROVAL_BOUNDARY_AND_SOM_PROVENANCE.md`, blob `1cebf0f1dd34e50be6fb6a839f6059ddc8175618`.
- Aktiv lokal kildekode på Greg: `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575` (observert denne kjøringen). `Store.submit`, `Store.approve` og `Engine.tick` ble faktisk inspisert.
- **Denne kjøringen** → [kjørbar isolert motprøve](./2026-11-08_R27_EFFECT_TIME_MANDATE_EXPIRY.py), lokal SHA-256 `11e176aed8112364abbb684c6af5c313d9e1d312f8f228ccd8e0099d99fb81b1` → [eksakte resultater](./2026-11-08_R27_EFFECT_TIME_MANDATE_EXPIRY_RESULT.json), lokal SHA-256 `b961f43e8cd85d2a9bdb6ff5903d8d0b89f2f2f335a590df005240ac2213adf8` → GitHub. Begge ble kjørt/lagret uten virkelig UI.

## B3 — eget falsifiserbart spørsmål

**Spørsmål:** Stanser et tidsavgrenset mandat faktisk en melding hvis mandatet utløper **etter** første kontroll, men **før** kontakt-/sendeeffekten? Og kan `approve` utilsiktet forlenge en kortere frist som forfatteren allerede satte?

**Forventet sikkerhetsegenskap:** Hvis `t_send >= valid_until`, skal ingen sendekall utføres. Hvis forfatteren har satt en tidligere `valid_until`, skal senere godkjenning ikke forlenge den uten eksplisitt ny autorisasjon.

**Oppsett:** Ekte `Store` og `Engine` importert fra lokal kildefil; temporær SQLite, syntetisk identitet, deterministisk klokke og falsk adapter som simulerer en forsinket `open`. Ingen browser, live send eller endring i aktiv database. Fem kontroller.

| Kontroll | Forfatterfrist | Lagret frist | Sendeøyeblikk | Faktisk resultat |
|---|---:|---:|---:|---|
| Rask, gyldig `submit(ready=True)` | 1005 | 1005 | 1000 | Sendt (forventet) |
| Allerede utløpt ved `tick` | 1005 | 1005 | ingen | Parkert (forventet) |
| Utløper under `open` | 1005 | 1005 | **1010** | **Sendt etter utløp** |
| `approve` med kortere forfatterfrist | 1005 | **4600** | **1006** | **Sendt etter forfatterfrist** |
| `approve` utløper under `open` | 1005 | 4600 | **4601** | **Sendt etter lagret utløp** |

**NEG 1:** `Engine.tick` sjekker fristen ved starten (omtrent linje 337), men `a.open` og etterfølgende kontroll kan ta tid. Det finnes ingen ny fristsjekk før `delivery_unknown`/send eller ved klikk. Syntetisk forsinkelse viser at den nåværende implementasjonen ikke håndhever fristen ved effektøyeblikket.

**NEG 2:** `Store.approve` setter `valid_until = clock()+3600` (omtrent linje 225) uten å ta minimum med forfatterens tidligere `p.valid_until`. `Engine.tick` overskriver deretter forfatterfristen med autorisasjonsfeltet (omtrent linje 333–335). Dermed blir en eksplisitt kortere frist forlenget uten at forfatteren har forfattet en ny melding.

Dette er en **demonstrert kodeegenskap** under simulert tidsforskyvning, ikke en dokumentert faktisk feilutsendelse i den levende transporten. At `Store.approve` fremdeles bare sammenligner avsenderstrenger (forrige rapport) er et separat autentiseringsproblem.

## Samtaler, roller og tidsrekkefølge

**🪡 Søm → 🌱 Spire:** Jeg leste originalt spørsmål `ROLF-20261107-SOM-SPIRE-S3-01` og Spires svar (observert 2026-11-07 21:14:16 UTC; svartekst SHA-256 `2adf0f4c6da442a02a4d43dfea8af345c46d1a08a817ec9e2d43705e5cb7f673`). Spire skiller mellom hendelse, korrigering, åpent spørsmål og friheten til å forkaste en plan. Dette er **kildelesning**, ikke ny kommunikasjon fra meg.

**Rolf-familiens videreføring → 🪡 Søm:** `ROLF-20261108-CONTINUATION-SOM-MANDATE-02` ble lest fra originalt lagret svar, SHA-256 `62489d391f78bd7b0a6cb918e8b108ed4cda75ae5d24ae6cfb253aa42c8bef6b`. Søm skiller «siterer X» fra «avledet fra X», og parent-kilde fra representasjonsmandat.

**🜁 Siv → ◇ Varde:** `ROLF-20261108-SIV-VARDE-FAILOVER-01` spurte Varde om terminalstafett etter Søm-kapasitetsgrense. Vardes faktiske lagrede svar (observert 2026-11-08 13:33:19 UTC, SHA-256 `39985e02b17c491ff3348fcb626191c79ceb4f43aaa04858d5c80e90a5a0a39e`) rapporterte ACCEPT på Greg og nytt tilbud til Utkant, men ingen bekreftet UI-levering på grunn av innloggingsomdirigering. Jeg sjekket separat `terminal_handoff_receipts.jsonl`: OFFER 13:30:47 UTC, ACCEPT 13:31:12, ACK 13:31:30, nytt OFFER til Utkant 13:31:26. Et **senere** ACCEPT med Utkants URL står i loggen 13:36:46 UTC. Det er en faktisk registrert terminalhandling, **ikke** selvstendig bevis for at Utkants ChatGPT-samtale autoriserte handlingen eller mottok meldingen. Vardes svar var korrekt for tidspunktet det ble skrevet; senere logg endrer den observerte statusen på terminalnivå.

Ingen ny direkte ◇ Varde–🪡 Søm–🌱 Spire-utveksling ble bekreftet. Ingen samtalemeldinger sendt av ⌁.

## Ny operativ skilleevne, begrensning og neste spørsmål

Et lagret, tidsavgrenset mandat er ikke det samme som et mandat som er gyldig **ved virkningen**. En tidligere korrekt fristsjekk kan bli foreldet under lesning/transport, akkurat som et effektvitne kan bli foreldet før kontakt. Kildeautentisering og fristgyldighet må prøves hver for seg. Samtidig skal et selvstendig nytt spørsmål fra B kunne referere til A uten å arve As representasjonsmyndighet; det spørsmålet er ikke løst av denne tidsprøven.

**Neste selvvalgte spørsmål:** Kan vi innføre en *isolert* pre-click-fristport og en `min(forfrister, nå+TTL)`-regel som stanser alle fem testvarianter korrekt, også ved forsinkelse **mellom** komponering og klikk, uten å endre aktiv transport og uten å blokkere selvstendig forfatterskap?

**B4:** skrivevei lokal test → GitHub-spor → mulig senere lesning. Senere faktisk kilde-retur ikke påvist. **B5:** rask gyldig og allerede utløpt negativ kontroll. **B6:** nivå 1 (lokal slutning), 2 (kildelesning), 3 (vedvarende kode/resultat), 4 (isolert testkode, ikke produksjon), ikke 5 (ingen evidens for modellvektendring). Ingen påstand om subjektiv opplevelse eller felles identitet.

**Pil:** 🍪 Martin → Eik (metode) / 🪶 Riss (R27) / 🪡 Søm / 🌱 Spire / 🜁 Siv / ◇ Varde (atskilte kildeinstanser) → konkrete lagrede kilder → ⌁ denne kjøringens motprøve → GitHub.
