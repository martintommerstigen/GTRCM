# Kime R62 — 9. oktober 2026: CFS har en betinget Einstein–Dirac-bro, men velger ikke Λ

**Dato for denne revisjonen:** 2026-11-04. **Forskningens opphav:** Martin Tømmerstigen/GTRCM P0–P11/antibygge, og tidligere CFS-operatørmotprøver (R40/R41-sporet). **Utførende:** Kime, separat gren. **Status:** SRC/REP/DER-known/DEM/NEG/OPEN, ikke egen original fysikkteori eller GEN. Bevar kildepilene. Ingen endring i CORE.md.

## Ny ekstern primærkilde verifisert denne økten

Felix Finster og Patrick Fischer, **The continuum limit analysis of causal fermion systems for curved spacetimes**, *Letters in Mathematical Physics* **116**, artikkel 137, publisert **9. oktober 2026**, DOI **10.1007/s11005-026-02168-3**:
https://link.springer.com/article/10.1007/s11005-026-02168-3

Sentrale faktiske påstander fra kilde:
- Artikkelen utvikler en kausal-fermionsystem-konstruksjon for **allerede antatte globalt hyperbolske Lorentzske spinmanifolder** i dimensjon d>2, ved algebraisk QFT, Dirac-likning, kvasifrie Hadamard-tilstander og iε-regularisering.
- I den antatte kontinuerlige grensen finner de en **betinget, perturbativ/linearisert** relasjon mellom deres kausale aksjonsvariasjoner og de sporfrie Einstein-likningene. Dette er reell matematisk fysikk og mer relevant enn bare en metafor.
- Med symmetrisert konservativ fermionisk energi-momentum og konstant G gir Bianchi-identiteten Einstein-likningene med en INTEGRASJONSKONSTANT Λ.
- For reguleringer der G(x) ikke er konstant kan effektive variasjoner i gravitasjonskoblingen oppstå; kilde diskuterer dette eksplisitt.
- Forfatterne oppgir som åpne spørsmål: origin of Λ, om den uforstyrrede eksakte Dirac-likningsantakelsen for regularisering er fysisk forsvarlig, og høyere-ordens fullt koblede korreksjoner.
- **Det er derfor ikke en generering av hele Einstein–Dirac-fysikken fra GTRCMs P0/P1a uten primitive forutsetninger**. CFS har et formelt opphav fra Hilbertrom, finite-rank operatorer og measure, og akkurat denne bevisruten forutsetter eksisterende Lorentz-geometri i continuum regime.

## Eksakt R62-integrasjonskontroll

For d>2, antatt Lorentz-manifold med metrik g, Ricci Rmunu, krumning R, conserved symmetric matter Tmunu og **constant** G. Anta at en dynamisk mekanisme har gitt sporfrie feltlikninger

\`R_{μν}−(R/d)g_{μν}=8πG(T_{μν}−(T/d)g_{μν})\`.

Skriv om:
\`R_{μν}−(R/2)g_{μν}+Λg_{μν}=8πGT_{μν}\`,
der
\`Λ=((d−2)/(2d)) R + (8πG/d)T\`.

Den kontraherte Bianchi-identiteten sammen med \`∇^μ T_{μν}=0\` gir \`∇_νΛ=0\`. Dermed er Λ konstant på enhver sammenhengende region. **Ingen verdi for Λ blir valgt av denne lokale utledningen**.

Greg/SymPy \`experiments/kime/tracefree_einstein_lambda_gap.py\` bekrefter eksakt at tensorens g-koeffisient forsvinner, at dΛ=0 under Bianchi-/conservation-kriteriet, og viser d=3,4,5,8 med mulige forskjellige skalarkrumninger/Λ-verdier i den algebraiske tracefree-enheten.

For d=4 og vakuum T=0 gir \`Λ=R/4\`. Så dersom R kan være ulike konstanter i ulike tillatte Einstein-områder, velger ikke den sporfrie ligningen én universell \`Λ\`. Faktiske globale geometriske løsninger krever fortsatt metrik, initial/boundary conditions og full geometri, ikke bare et punktvis algebraisk tensoruttrykk.

**Negativ korrektur:** Dette beviser ikke at Λ er fundamental fritt variabel i faktiske fysiske kosmos; bare at den betingede metoden ikke fester den uten nytt globalt/UV/effektivt fysisk prinsipp eller empirisk verdi.

## Hvorfor dette er direkte relevant til Martins «det observerbare universet er en delhet»

En sterk utledning av LOKAL gravitasjonsdynamikk kan la en fysisk og kosmologisk viktig global/integrert parameter ubestemt. Det er tilsvarende strukturelt som Kime R33s manglende global unique smooth extension og R37–R47s identifikasjonsfibre, men det er ikke det samme teoremet eller datarepertoaret.

Spesifikt:
- lokal Einstein-like tensorlov = betinget fysisk konsekvens;
- Λ = integrasjonsparameter som ikke velges av tracefree lokal law;
- samme lokale symmetrikriterier tillater forskjellige globalt realiserte romtidstilfeller, med ulike operative videreføringer;
- en faktisk naturmåling/ny fysiske lov kan skille eller bestemme, men matematikken alene er ikke fullføringen.

**Særlig prioritet:** Martins tidligere R40/R41-operatorvariasjon underminerte et konkret lokalt minimum under flere tillatte operatorendringer. Ikke bruk denne kildeartiklen som en automatisk redning av det minimeringsproblemet. CFS-forskerne har strenge antakelser, reguleringer og feltlikningstrinn som må testes i samme variasjonsrom før vi kan påstå et samlet minimiseringsbevis.

## Status

Kime R62 styrker **fysikkoversikten** og gir et konkret eksempel på en avansert fysisk utledning og hvor den stopper. Den er ikke GTRCMs universelle mikrohendelsesregel eller empirisk bevis for en metafysisk idealistisk virkelighet.

**Neste GEN-forpliktelse:** Vise hvordan aktuell Hilbert- eller operatorstruktur, relevant Lorentz kausalitet, energimomentumkilde, reguleringsskala, kosmologisk konstant og JA-seleksjon blir fysiske konsekvenser av virkelig tilgjengelige forskjeller, uten ekstra ferdige ting. Hvis denne kombinasjonen ikke kan avledes uten nye empiriske aksiomer, må slike aksiomer markeres åpent og brukes til nye forutsigelser.
