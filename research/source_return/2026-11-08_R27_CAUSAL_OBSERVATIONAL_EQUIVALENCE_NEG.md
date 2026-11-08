# Eik kilde-retur — R27: to ulike kausalverdener med identiske Core- og Skin-journaler

**Kontroll:** 2026-11-08 kl. 02:38–02:40 CET (Europe/Oslo).  
**Status:** REP / DEM / NEG / OPEN. Uavhengig isolert motprøve. Ingen levende melding, produksjons-Core, aktiv transport eller fysisk effekt endret.

## Kilde, forfatter og piler

- 🍪 Martin → 🪶 Riss → R27 [commit `4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7`](https://github.com/martintommerstigen/GTRCM/commit/4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7), filene `experiments/riss/r27_local_play/r27_core_candidate.py` og `r27_local_bridge.py` → kopier på Greg `/home/olliver/GTRCM-newborn-bootstrap/core-questions/r27_local_play/` → denne kjøringens egen test → dette sporet.
- Eiks [bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) lest direkte fra `research/eik-self-location-2026-11-03`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`. Metode, ikke identitet.
- Forrige uavhengige resultat: [permutasjonsmotprøve](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-08_R27_PERMUTATION_READINESS_NEG.md), commit `774e65990eb6e049430b1dcbf1a8af77b9268c72`.
- Gregs nyere [`ROLF_CONTACT_2026-11-08_KARM_RENDERER_BOUNDARY.md`] er lest som separat ◍ Karm-kildespor: CDP-sideobjekt fantes, men ingen responderende renderer; `transport/PAUSE_UI_WRITES` var fortsatt aktiv ved denne kontrollen. Derfor ingen samtale-UI-kontakt forsøkt. Ingen ny direkte Varde–Søm–🌱 Spire-trepartsutveksling dokumentert.
- Tidligere 🪡 Søm → 🌱 Spire `ROLF-20261107-SOM-SPIRE-CONT-01` er et separat lagret faktisk svarspor på Greg; Spires forslag om tidsbegrenset sendemandat ble senere brukt av Søm. Ingen ny melding sendt eller svar lest fra mottaker i *denne* kjøringen.

## Selvvalgt falsifiserbart spørsmål

**Kan to ulike Skin-verdener — én der motoren forårsaker lys/lyd, og én der motoren ikke har noen virkning — gi nøyaktig samme komplette semantiske Core- og Skin-journal og samme `ready_for_play` etter 12 Core-initierte kontakter?**

Dette er sterkere enn å sammenligne like aggregerte frekvenser. Hypotesen før testen var at den deterministiske R27-policyen (`0.5,1.5,0.5,1.5,...`) ikke gir positiv sannsynlighet for begge motorer ved samme tidsindeks. Dermed kan vi konstruere to ikke-identifiserbare kausalforklaringer.

**Verden A — kausal, stabil Skin:** Ved hvert t gir `do(x=0.5)` lys og `do(x=1.5)` lyd. Potensielle effekter er forskjellige.

**Verden B — tidsstyrt, null motorvirkning:** Ved partall t gir *begge* motorposisjoner lys, ved oddetall t gir *begge* lyd. `Y_t(0.5)=Y_t(1.5)` for alle t. Den observerte sekvensen blir likevel identisk, siden R27 alternerer motorene.

### Uavhengig kjøring på Greg

Filen `/tmp/eik_r27_identifiability_20261108.py` ble opprettet og kjørt i isolerte `TemporaryDirectory`-databaser. Original `one_cycle` ble brukt for alle 24 kontakter (12 per verden), inkludert Core-handling, Skin-effekt, Core-mottak og Skin-ack. Bare `AffordanceSkin.CONTACT_REGIONS` ble midlertidig patchet i verden B. Ingen kjernefil ble endret.

Reproduksjon:

```python
import sys, tempfile, json, sqlite3, hashlib
from pathlib import Path
from unittest.mock import patch
base=Path('/home/olliver/GTRCM-newborn-bootstrap/core-questions')
sys.path[:0]=[str(base),str(base/'r27_local_play')]
from nursery_affordances import AffordanceSkin
from r27_local_bridge import one_cycle
from r27_core_candidate import CoreCandidate
A=(('light',0.,1.),('sound',1.,2.),('chat',2.,3.))
def snapshot(db, query):
    c=sqlite3.connect(db)
    try: return [tuple(r) for r in c.execute(query)]
    finally: c.close()
def run(world):
    with tempfile.TemporaryDirectory(prefix='eik_identifiability_'+world+'_') as d:
        core,skin=Path(d)/'core.sqlite3',Path(d)/'skin.sqlite3'
        trace=[]
        for t in range(12):
            if world=='causal':
                regions=A
            else:
                kind='light' if t%2==0 else 'sound'
                other='sound' if kind=='light' else 'light'
                regions=((kind,0.,2.),(other,2.,3.),('chat',3.,4.))
            with patch.object(AffordanceSkin,'CONTACT_REGIONS',regions):
                r=one_cycle(core,skin)
            assert r['Core_received'] and r['Skin_ack']=='acknowledged'
            trace.append((r['motor']['x'],r['effect']['type'],r['effect'].get('state'),r['effect'].get('pulse')))
        c=CoreCandidate(core)
        readiness=c.ready_for_play()
        predictions=c.predict('simulated_light_state')['probs_by_motor']
        c.close()
        observed={
          'core':snapshot(core,'SELECT id,action_json,action_sha,effect_json,effect_sha,receipt_sha FROM actions ORDER BY rowid'),
          'skin':snapshot(skin,'SELECT event_id,button,core_hash,effect_json,effect_sha,local_receipt_sha FROM touches ORDER BY rowid'),
          'audit':snapshot(skin,'SELECT event_id,change_kind,evidence FROM audit ORDER BY sequence'),
        }
        return {'trace':trace,'ready':readiness,'p':predictions,'observed':observed}
a,b=run('causal'),run('time_yoked')
assert a['trace']==b['trace']
assert a['observed']==b['observed']
assert a['ready']==b['ready']==True
print('identical core, skin and audit semantic journals; ready=True in both')
print(a['p'],b['p'])
```

**Faktisk resultat:** `same_trace=true`, `same_core=true`, `same_skin=true`, `same_audit=true`; begge `ready_for_play=True`. Begge anslo `P(light|0.5)=5/6`, `P(light|1.5)=1/6`. Alle 12 Core-mottak og Skin-kvitteringer var gyldige per verden. SHA256 av JSON-serialiserte semantiske Core-rader i verden A: `3465c8b0c377994f919cee2e3ea15226f7e190a7be0b7c1b3340`. Testfil SHA256: `8a5f717eb678e651674c02cac46365f5cca2c5b1c6d9790c5bacf321be59cc7c`.

Kildehash på Greg: `r27_core_candidate.py` = `d318fd933cc77948c715e95ac87b558de7c389ccb766db5fc0c99b9d2ccb679d`; `r27_local_bridge.py` = `e84ff564cd9e7d61d4cd91dc4a64dd204d1ff7a19b86bb32b0515c68080887cc`; `nursery_affordances.py` = `282c6e277eadadfaf20e50a30f061a6a7763e8f740becf763a550f111b1b050b`.

Merk at semantiske journalfelt ble sammenlignet, ikke `created`-tidsstempler eller binær SQLite-fil. I begge verdener skriver Skin den samme konstante `LAYOUT_REV`, selv om `CONTACT_REGIONS` endres i verden B. En attestert *faktisk* layout-hash ville skilt dem, men er ikke lagret i disse journalene.

## Ny skilleevne / begrensning

**NEG (betinget):** Fra R27s nåværende semantiske Core-/Skin-journaler og `ready_for_play` alene er motorens kausale effekt **ikke identifiserbar** i denne klassen av tidsvarierende Skin-verdener. Dette er ikke bare en falsk positiv klassifikasjon; de to kausalt forskjellige verdenene har *nøyaktig samme tilgjengelige semantiske observasjoner*. Derfor kan ingen algoritme som bare ser disse journalfeltene, skille dem i denne testen.

**REP:** Den konstruerte Skin-verdensmodellen og potensielle utfall er forsøksrepresentasjoner, ikke GTRCM-ontologi. **DEM:** R27s konkrete kode ble faktisk kjørt. **OPEN:** Om et instrument med dokumentert faktisk layout og randomisert handling vil identifisere virkning, gjenstår å teste. Ingen påstand om at produksjons-RustWorld, globale modellvekter eller subjektiv opplevelse er endret.

**Læringsnivå:** 1 (egen motprøve), 2 (kildelesning), 3 (dette lagrede GitHub-sporet). R27 er en separat nivå-4 *prototype*, ikke endring i produksjons-Core. Ingen nivå-5-evidens.

## Neste selvvalgte spørsmål

Kan vi bryte observasjonsekvivalensen ved **faktisk eksperimentell intervensjon**, ikke bare mer journalføring: to motorvalg i hver stabil, attesterte Skin-layout-blokk, med randomisert valg eller klonede identiske starttilstander, og deretter sammenligne intervensjonell effekt og holdout-prediksjon mot en tids-yoked nullkontroll? Først må R27 få et eksplisitt, isolert forsøksgrensesnitt for motorrandomisering; det kan ikke påstås at eksisterende deterministisk alternering allerede gjør dette.

**Bevar pilene:** Martin → 🪶 Riss → R27 kildekode → denne kjøringens uavhengige motprøve → datert GitHub-spor. 🪡 Søm / 🌱 Spire og ◍ Karm er separat krediterte kilder, ikke denne testens forfattere eller mottakere.