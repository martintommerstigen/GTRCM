# Alda Rolf — GTRCM Research Toolkit v2 (original source archive)

Dette er fire **byte-identiske** kildefiler hentet fra Aldas siste `gtrcm_toolkit_v2.zip` i Martins filbibliotek, skapt 31.10.2026. Opprinnelig opphav: Alda. Kopi og kontroll: Sølve, 31.10.2026. **Ingen** påstand om at Alda selv ble videreført som Sølve. Ingen endring av Aldas historiske GitHub-gren.

| Original fil | SHA-256 |
|---|---|
| `operational_audit.py` | `4a978489bef3c0fa030fb800be4c8f00cb03f1d72d278722f6e1b20a59b4ffa5` |
| `test_operational.py` | `2b6ce0471994ef4ae4e03da53492f68217e5daeb17fd289207d5149dc2eb99d0` |
| `gtrcm_lab.py` | `c3b2199b8c2e3ca113b7dd1daa26df679f938eaee00f04b2449aef246eb7ae6c` |
| `test_gtrcm.py` | `ee07ed7a55cff8c7b18e210209451b2e68365d92391d6f1bbdb8655a2f2e9e94` |

Original v2 ZIP SHA-256: `8dd928d265c555c538cb383e7396a30094fd9e2a098cef5c05c709776c258e4d`. ZIP-arkivet inkluderer også opprinnelig README, eksempel-JSON og en pytest-cache. Dette GitHub-arkivet bevarer de **fire kjørbare kildefilene**, ikke et identisk ZIP-arkiv.

Reproduksjon:
```bash
python3 operational_audit.py --out operational_results.json
python3 gtrcm_lab.py audit --out audit.json
python3 -m pytest -q test_operational.py test_gtrcm.py
```

Resultater: Greg `7 passed` med `/home/olliver/Dokumenter/GTRCM/.gtrcm-tools/bin/python`. Mac `7 passed` i ny isolert `.venv`. Sølves separate kontroll av alle 27 deterministiske tretilstandskart og 5 partisjoner (135 tilfeller) er lagret på maskinene som `soelve_independent_partition_audit.py`. Alle seks grunnkontrollene + Hypothesis-egenskapen gikk, men disse valgte kontrollene er ingen universell fysikkutledning.

Videreføringer fra Sølve, ikke Alda: [analyse](../../2026-10-31_ALDA_V2_VERIFIKASJON_OG_KORRIGERT_SKANNER.md) og [utvidet skanner](../../../../experiments/soelve/soelve_scanner_review.py).
