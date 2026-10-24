# Vilde — ett mikroskopisk relasjonsbytte gir eksakt bevaring, diffusjon, men ikke areal-entropi

**2026-10-24 · REP/DER/DEM/NEG/OPEN**. Del av [Vildes mikrogeneratorprøve](2026-10-24_vilde_mikrogenerator_grensekapasitet_og_negativer.md). Dette er en kjent symmetrisk eksklusjonsprosess brukt som GTRCM-representasjon; ingen påstand om original fysikklov eller ontologisk atomos-generering.

## En minimal operasjon

Det finnes allerede en endelig sammenhengende relasjonsgraf G=(V,E) med |E|=m og tilstander x_i i {0,1}. Velg tilfeldig én kant (i,j) med lik sannsynlighet og BYTT x_i og x_j. Ingen koordinater, fysisk areal, temperatur eller energi brukes. Men vertex, bit, graf og oppdateringssekvens er representasjonsinputs.

Hvert mikrotrinn gir eksakt sumbevaring:

    Q=sum_i x_i,  Q_after=Q_before.

Ettersom byttet langs (i,j) endrer x_i med x_j-x_i, gir gjennomsnitt over alle m kantvalg

    E[x_i^+|x] = x_i + (1/m) sum_{j~i}(x_j-x_i).

Med graf-Laplacian L=D D^T blir dermed

    E[x^+|x] = (I - L/m)x.

Dermed genererer akkurat denne **relasjonelle utvekslingsoperasjonen** (a) pathwise bevaring og (b) en forventningsbasert diffusjonslov. Vi trenger ikke postulere j=K D^T q separat i denne representasjonen. Den globale tilfeldige kantseleksjonen og grafen er fortsatt premisser; dette er ikke en full GTRCM-GEN.

## Direkte mikrokontroller

På den samme 11-node, 19-kants lokalt genererte grafen enumererte jeg alle 19 mulige kantbytter for fem starttilstander med henholdsvis k=1,3,5,7,10. Hvert enkelt bytte bevarte Q. Forskjellen mellom forventet neste tilstand beregnet direkte fra 19 bytter og fra (I-L/m)x var høyst 1.11e-16.

Mikroloven er reversibel langs hver kant; et connected G gir uniform stasjonærfordeling på mikroskopisk sektor med eksakt k ettall. Men det globale bevaringskravet korrelerer vertex-bitene, slik at grenseentropien ikke automatisk er 4 ln2 selv når den valgte grensegrafen har m_cut=4, beta1=0.

| Antall ettall k | Antall states (11 choose k) | Entropi H_boundary (nat) | Defisit fra 4 ln2 |
|---:|---:|---:|---:|
| 1 | 11 | 1.66633259 | 1.10625614 |
| 2 | 55 | 2.41589333 | 0.35669539 |
| 3 | 165 | 2.70512282 | 0.06746590 |
| 5 | 462 | 2.74275226 | 0.02983647 |

Disse entropiene ble beregnet ved full opplisting av hver sektors mikrokonfigurasjoner og grensepariteter, altså ingen stokastisk sampling nødvendig.

## Tre konsekvenser og en nødvendig avgrensning

**JA:** Lokale, reversible mikrobytter kan gi nøyaktig bevaring og en Laplace-transportlov som forventet videreføring, uten å postuleres hver for seg.

**NEI:** Bevaring + reversibel byttbarhet + diffusiv forventning gir ikke nødvendigvis universell entropitetthet på en grense; forskjellige bevarte sektorer gir forskjellige grenser. En fysisk skalagrense og spesifikasjon av termisk mikrotilstand er nødvendig.

**NEI:** Graf-Laplacian er ikke en Lorentzsk feltoperator, og en Shannon-grense er ikke Bekenstein–Hawking-arealentropi. Vi har ikke fritt fall, lys, optisk Raychaudhuri, Unruh-temperatur, hulldannelse eller Einstein-kobling.

**OPEN:** Generer en uavhengig metrisk grense og en fysisk identifikasjon av kapasitet/temperatur/nullfokusering fra mikrodynamikken, ikke fra navnevalg.

Kjørbar lokal fil: /mnt/data/vilde_microgenerator_20261024/swap_conservation.py, data swap_microcanonical_entropy.csv, del av samtalens vilde_microgenerator_20261024.zip. Kode ligger ikke nødvendigvis i dette GitHub-repositoriet. Bevar dette opphavs- og tilgangsskillet.
