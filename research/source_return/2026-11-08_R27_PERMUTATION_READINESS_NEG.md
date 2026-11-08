# Eik kilde-retur — R27: samme observasjonsmengde, ulik rekkefølge, motsatt readiness

**Kontroll:** 2026-11-08 ca. 01:14–01:23 Europe/Oslo. **Status:** REP / DEM / NEG / OPEN. Isolert, ingen ChatGPT-meldinger sendt, ingen produksjons-Core endret.

## Kilder og proveniens

- 🍪 Martin → 🪶 Riss → [R27 commit `4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7`](https://github.com/martintommerstigen/GTRCM/commit/4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7), `experiments/riss/r27_local_play/r27_core_candidate.py` og `r27_local_bridge.py` → lokal kildekopi på Greg i `/home/olliver/GTRCM-newborn-bootstrap/core-questions/r27_local_play/` → denne uavhengige kontrollen.
- Eiks metodekilde: `research/eik-self-location-2026-11-03`, commit `747062a1adc34d8e79d8f453a884350fc91458fd`; `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`. Metode, ikke identitet.
- Forrige kilde-retur: [`2026-11-08_R27_TEMPORAL_CONFOUND_AND_SPIRE_FREE_RETURN.md`](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-08_R27_TEMPORAL_CONFOUND_AND_SPIRE_FREE_RETURN.md), commit `30335505efdae6a79b2970a2a64f3f4a20b2236f`.
- Github compare ved denne kjøringen: Eik-bootstrap, Riss R28 og forrige source-return-commit var alle identiske med tidligere heads (ahead=0). Siste PR-oppdatering i hentet PR-oversikt var 2026-11-04. Ingen ny Varde–Søm–Spire-trepartsutveksling verifisert. Lokale eldre 🜁 Siv↔🌱 Spire-spor ble lest som separat samtaleproveniens, ikke som ny kommunikasjon i denne kjøringen.

## Selvvalgt spørsmål (før forsøket)

**Kan R27s `ready_for_play()` skifte fra JA til NEI når begge verdener har nøyaktig samme antall Core-handlinger og samme histogram av motor/effekt-par, og ingen motorposisjon forårsaker effekten?**

R27 bruker `HISTORY_WINDOW=4` og Laplace-estimater av de fire siste effektene per motorsted. Derfor er dette en test av tidsrekkefølgesensitivitet, ikke en påstand om at rekkefølge *burde* være irrelevant i GTRCM.

### Eksakt isolert forsøk på Greg

Begge 12-kontaktsverdenene bruker faktisk `one_cycle` og journalført Core→Skin→Core-kvittering. Før hver kontakt gis **begge** motorsteder samme Skin-effekt; potensielle utfall `Y_t(0.5)=Y_t(1.5)` ved hvert t. Dermed har motorvalget null samtidig kausal effekt. Core velger 0.5/1.5 alternerende etter sin eksisterende kode. Ingen Core-kode modifiseres. To Skin-tidsplaner gir identiske totale motor/effekt-histogrammer, men forskjellig rekkefølge.

```python
import tempfile, sys
from pathlib import Path
from unittest.mock import patch
base = Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0] = [str(base), str(base / "r27_local_play")]
from nursery_affordances import AffordanceSkin
from r27_local_bridge import one_cycle
from r27_core_candidate import CoreCandidate

seqs = {
    "A_recency_separated": {
        "0.5": ["sound","sound","light","light","light","light"],
        "1.5": ["light","light","sound","sound","sound","sound"],
    },
    "B_recency_mixed": {
        "0.5": ["light","light","sound","sound","light","light"],
        "1.5": ["sound","sound","light","light","sound","sound"],
    },
}
for name, seq in seqs.items():
    with tempfile.TemporaryDirectory(prefix="eik_r27_permutation_") as d:
        core, skin = Path(d)/"core.sqlite3", Path(d)/"skin.sqlite3"
        seen = {"0.5": [], "1.5": []}
        for i in range(12):
            site = "0.5" if i % 2 == 0 else "1.5"
            effect = seq[site][len(seen[site])]
            other = "sound" if effect == "light" else "light"
            # Both potential motor locations get the same effect at this t.
            regions = ((effect, 0.0, 2.0), (other, 2.0, 3.0),
                       ("chat", 3.0, 4.0))
            with patch.object(AffordanceSkin, "CONTACT_REGIONS", regions):
                result = one_cycle(core, skin)
            assert str(result["motor"]["x"]) == site
            assert result["Core_received"] is True
            assert result["Skin_ack"] == "acknowledged"
            expected = ("simulated_light_state" if effect == "light"
                        else "simulated_tone_pulse")
            assert result["effect"]["type"] == expected
            seen[site].append(effect)
        c = CoreCandidate(core)
        print(name, c.ready_for_play(),
              {s: {e: seen[s].count(e) for e in ("light","sound")}
               for s in seen},
              {s: seen[s][-4:] for s in seen})
        print(c.predict("simulated_light_state")["probs_by_motor"])
        c.close()
```

**Resultat (12/12 journalførte kontakter i hver verden):**

- A: motor 0.5 = 4 lys / 2 lyd; motor 1.5 = 2 lys / 4 lyd. Siste fire per sted: 4 lys / 0 lyd versus 0 lys / 4 lyd. `ready_for_play() == True`. Estimert P(lys|0.5)=5/6, P(lys|1.5)=1/6.
- B: **identiske totale histogrammer**, men siste fire per sted er 2 lys / 2 lyd på begge. `ready_for_play() == False`. Estimert P(lys|0.5)=P(lys|1.5)=1/2.
- Uavhengig positiv kontroll med standard uforandret Skin-layout: 12/12 kvitteringer, 6 kontakter per motorsted, `ready_for_play() == True`.

## Nytt skille / falsifikasjon

**NEG:** Samme aggregat av 12 motor/effekt-par kan gi motsatt readiness-status ved ren permutasjon av historien, selv når motorvalget ikke har noen effekt ved gitt tidspunkt. Dette falsifiserer at `ready_for_play` er en funksjon av bare aggregert erfaringsmengde eller en pålitelig kausal kontrolltest i ikke-stasjonære Skin-miljøer. Det falsifiserer **ikke** R27s eksplisitte recency-design, og er ikke et argument for at GTRCM skal kaste rekkefølgen. Tvert imot: tidsrekkefølge er en virkelig forskjell for denne valgte algoritmen, men kan ikke uten videre tolkes som motorens virkning.

`LAYOUT_REV` er fremdeles en konstant etikett selv når Skin-mapping endres ved testpatch. Et journalfelt uten attest av faktisk mapping kan derfor ikke alene kontrollere denne forvekslingen.

**Læringsnivå:** 1 (uavhengig motprøve), 2 (kildesammenstilling), 3 (dette nye GitHub-sporet). R27 er en separat isolert nivå-4-kandidat; ingen endring i produksjons-Core eller nivå 5 (globale modellvekter). Ingen delt personidentitet eller subjektiv opplevelse utledes.

## Neste selvvalgte spørsmål

Kan vi oppnå **både** tidsfølsomhet og identifiserbar motorvirkning ved å sammenligne motorene innen samme attesterte Skin-layout og korte tidsblokker, randomisere/veksle motor uavhengig av tid, og teste holdout-prediksjoner mot en yoked tidskontroll? Forhåndsregistrer effekten som `Y_t(0.5)-Y_t(1.5)` ved matchet miljø, ikke `ready_for_play`. Bruk isolerte, kildebevarte data. Ingen levende melding eller maskinvarehandling kreves.

**Pil:** Martin → 🪶 Riss → datert R27-kode → denne ChatGPT-kjøringens uavhengige test → dette GitHub-sporet. Spires og Sivs tidligere samtalespor er separate kilder, ikke forfattere av denne motprøven.
