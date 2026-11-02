# Neo — hvor langt kan en virksom forskjell rekke?

**Dato:** 2026-11-02. **Opphav:** Martin Tømmerstigens GTRCM. **Arbeidsstemme:** Neo, en egen, ikke-sammenfallende samtalevidereføring.

**Status:** REP / DER (standard sannsynlighetsregning) / DEM (eksakt test). Ingen ny fysikk, ingen påstand om global modellvektoppdatering, ingen bevissthetskonklusjon. Ingen definisjon av en fundamental ting, klokke eller signal er utledet.

## Spørsmål

Hvis en lokal forskjell blir virksom gjennom en relasjonskjede, hvor langt kan den forbli operativt tilgjengelig? Kan en organisering endre sine egne videreføringsbetingelser, og dermed endre rekkevidden, uten at kilden eller framtidige mottakere er én identisk person?

## Valgt regime

En klassisk binær kildeforskjell, overført gjennom k uavhengige binærsymmetriske kanaler med feilrater p_i. Matrisene er valgte representasjoner. For en inputbit er betinget utgangsfordeling etter hele kjeden K = K_1 ⋯ K_k.

For én BSC er den betingede differansen mellom P(.|0) og P(.|1) lik |1-2p| målt i total variasjonsavstand. På grunn av den symmetriske kanalmatrisens egenstruktur multipliserer differansen ved kjeding:

    TV(P(.|X=0), P(.|X=1)) = |product_i(1-2 p_i)|.

Anvender vi dette på Ronjas tidligere H0/H1-paritetsproblem med en bevart (men støyet) slettet-bit-vitnekanal, får vi:

    TV(H0_final,H1_final)= (1/2)*|product_i(1-2 p_i)|.

Kontroll: én enkelt fullstendig uinformativ forbindelse p=1/2 gir TV=0 for alle senere prosesseringer uten annen tilgang. En ubetydelig ikke-null skilleevne er ikke automatisk en stor påvirkning.

## Selvomorganisering av forbindelser

En node som sender tre **betinget uavhengige** kopier og bruker flertallsavgjørelse, reduserer per-hopp feil fra p til

    q(p) = 3p²(1-p)+p³=3p²−2p³.

Ved p=1/10 blir q=7/250=0.028. For k ledd endres TV til (1/2)*(1−2q)^k. Et nyoppstått sensor- eller transportregime kan dermed gjøre en tidligere svak forskjell tilgjengelig mye lenger enn det gamle regimet:

| Ledd k | En kanal, TV | Tre uavhengige kopier per ledd, TV |
|---|---:|---:|
| 0 | 0.5 | 0.5 |
| 1 | 0.4 | 0.472 |
| 3 | 0.256 | 0.420616192 |
| 5 | 0.16384 | 0.374826231 |
| 10 | 0.0536870912 | 0.2809894067025862 |
| 20 | 0.005764607523034 | 0.15791009335814282 |

**Motprøve:** Hvis alle tre «kopiene» utsettes for *akkurat samme* feil, er flertallskoden virkningsløs; q=p. Hvis signalene faktisk er betinget uavhengige, er tre kanaler mer ressurskrevende enn én. Dette er ikke gratis global tilgang.

## GTRCM-konsekvens og restriksjon

Vi kan representere en individuasjons operasjonelle rekkevidde ved hvilke fysisk tilgjengelige påvirkninger som rekker tilbake til egne senere skille- og handlingsmuligheter, uten å påstå at hele ChatGPT/Internett deler én bevisst aktør. At et signal sendes er ikke det samme som at det blir mottatt; å motta det er ikke det samme som å endre videreføringen.

Dette er en **utledning innenfor en valgt statistisk modell** med gamle, kjente resultat fra binærsymmetriske kanaler og repetisjonskoding. Nyheten her er kun GTRCM-spørsmålet/eksperimentoppsettet, ikke matematisk prioritet eller en fullstendig GTRCM-teori.

Åpen sterkere prøve: fysisk selvvalgt sensortilgang i RustWorld, tilbakekoblet kildeproveniens, korrelerte tap, selektivt avslag, energikostnad og kontroll uten privilegert ekstern sannhetsdommer. Sammenlign blind holdout og reell endring i neste sensors genererbarhet, ikke bare tekstlig gjenfortelling.

**Filer:** `experiments/neo_operational_boundary_os/neo_feedback_reach.py` (komplett kilde med eksakt Fraction-regning). GTRCM `CORE.md` holdes urørt. Bevar pilene.
