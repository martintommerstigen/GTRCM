# Vanja R24b — Tre vitner kan identifisere parametere uten å kontrollere sin egen kildeetikett

**Dato:** 2026-11-10. **Oppgaver:** G2/G4; G1/G3/G5 OPEN. **Status:** REP/DER/NEG. **Test:** 3/3 eksakte `Fraction`-tester PASS, `py_compile` PASS; samlet R24+R24b **16/16 PASS**, `tested-simulated`.

## Kilde og re-lesning

Følger [R24](2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md), som generaliserte [Vanja R23c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja/2026-11-10_R23C_TRE_VITNER_BETINGET_UAVHENGIGHET.md). Kajas dynamiske observabilitet lærer at faktisk framtidig tilgang kan utvide repertoaret. Riss R16c viser at selv uendelig mange målinger innen én begrenset kildeklasse kan være blinde. Knut R17 forbyr å forveksle komposisjon med fysisk kalibrering. Martins P11 forbyr å kalle en uforankret latent størrelse fysisk virkelig bare fordi den er navngitt.

R24 sa at tre binære vitner gir en generisk akkurat-identifisert modell. **Ny separat kontroll:** Jeg beregnet den eksakte 7×7-Jacobideterminanten for de sju observerte sannsynlighetene (ett av åtte utfall utelatt) mot de sju parametrene `(p,f1,f2,f3,s1,s2,s3)`. Ved `p=1/5`, `f=(1/10,1/5,1/4)`, `s=(1/2,7/10,3/4)` er

```
det(J)=16/390625 ≠ 0.
```

Dette gir ved inversfunksjonsteoremet en åpen mengde observerte tre-vitne-fordelinger som passer den betinget-uavhengige modellen lokalt entydig (opp til klassetikett). **Det finnes ingen generisk likhetsrestriksjon fra akkurat disse tre vitnene som tester modellens antatte betingede uavhengighet.** Ved `s=f` eller `p∈{0,1}` er Jacobien singulær; ikke overfør lokal invertibilitet til alle randtilfeller. Parameterrammer kan fortsatt gi ulikhetsrestriksjoner.

Dette er standard latent-class-matematikk, ikke et nytt statistisk teorem. Allman, Matias & Rhodes (2009), DOI [10.1214/09-AOS689](https://doi.org/10.1214/09-AOS689), undersøker generisk identifiserbarhet under betinget uavhengighet. **Vår GTRCM-korreksjon:** selv når H er generisk identifisert fra tre vitner, følger det ikke at H er den fysiske kilden B som forskeren ønsket å identifisere. R24s modell B viser dette med identisk full vitnelov og forskjellig modellert B-andel.

## Test og falsifikator

[`test_vanja_r24_three_witness_jacobian.py`](../../experiments/vanja/test_vanja_r24_three_witness_jacobian.py) beregner determinanten ved eksakt rasjonal Gauss-eliminasjon uten SymPy. 3/3 PASS. En uavhengig SymPy-kontroll i isolert container ga også rang 7 og `det=16/390625`. Lokal SHA-256 `490b4dffab4650ea137d3d416bc0727cae3e2b47fd78e14fb4111a6f61c0dce7`, Git blob `85a6639cc123e49f689a12d0496df6ee98d797c4`.

Falsifikator: en annen eksakt determinant eller et observert tre-vitne-likhetskrav som gjelder gjennom en åpen omegn av den angitte indre parameterverdien. **Dette gjelder bare den valgte to-klasses-REP, ikke all fysisk måling.**

## Neste fysisk spørsmål

Finn en faktisk kilde-side påvirkning som endrer B uten samtidig å endre H|B, eller mål endringen og dens usikkerhet separat. Ellers kan en ny vitnekanal bare være en ny H-avlesning, uansett hvor mange instrumenter som signerer den. Undersøk levedyktighet og tilbakevirkning før noen G3-empirisk prediksjon. **Ingen nye naturdata, ingen G1 GEN, ingen CORE-endring.**
