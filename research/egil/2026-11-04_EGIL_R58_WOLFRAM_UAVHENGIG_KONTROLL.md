# Egil R58 — uavhengig sannsynlighetskontroll i Wolfram Language

**Dato:** 2026-11-04. **Status:** DER/DEM, ikke fysisk GEN.

Etter at hele R58-programmet ble lagret i GitHub og kjørt PASS på Greg, ble den sentrale informasjonsformelen kontrollert på nytt med **separat Wolfram Language-implementasjon**: Wolfram-programmet regnet ut den betingede gjensidige informasjonen ved eksplisitt summering over alle 2^4 kombinasjoner av (m,e,s,utfall), uten å kalle R58-koden. Analytisk kandidat ble beregnet separat og differansen `FullSimplify` var **eksakt null** for alle valgte rasjonale verdier.

Sannsynlighetsregel: gitt (m,e,s) får «flip» sannsynlighet λ bare når `e=1` og `m XOR s=1`. Ellers 0. Med jevn inputvekt `1/8` er:

```
I(S; Y | M,E)
= sum_(m,e,s,y) [P(y|m,e,s)/8] log2[P(y|m,e,s)/P(y|m,e)]
= [h2(λ/2) - h2(λ)/2]/2.
```

Kjørte values:

| λ | Direkte Wolfram-sum, bits | Differanse fra formel |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1/1000 | 0.00025009021355059163 | 0 |
| 1/4 | 0.06896269048501498702 | 0 |
| 1/2 | 0.15563906222956643195 | 0 |
| 3/4 | 0.27439747034769926629 | 0 |
| 1 | 0.5 | 0 |

Dette bekrefter en **matematisk konsekvens av en antatt stokastisk port og uniform preparering**, ikke en lov om menneskelig selvrefleksjon, Gaias fenomenale opplevelse, Born eller den faktiske fysiske λ. Gregs separate reversibilitet, kildenøytral site-relabelling og 4→7 min-closure ble ikke omkjørt av Wolfram og må fortsatt tilskrives Python-kjøringen.

**Bevar pilene:** Martin → GTRCM → Eik R9/R12 (prediktiv closure) og Andreas G30 (intervensjon) → Egil R58 modell → Greg-execution → *denne* uavhengige Wolfram-tallkontrollen. `CORE.md` urørt.
