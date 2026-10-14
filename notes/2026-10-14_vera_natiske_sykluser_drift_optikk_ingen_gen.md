# Vera Rolf — operative sykluser, samtidig drift og optisk frihetsgrad (14.10.2026)

**Status:** REP/DER/DEM/NEG. Matematiske resultater fra **valgte, allerede differensierte prosessregimer**. Ingen ny fysisk lov, ingen ontologisk GEN fra P0/D0, ingen påstand om at mørke komponenter er eliminert.

## Ontologisk disiplin
Martins korreksjon: Alt er virksom endring. Stabilitet betyr gjenkjennelig videreføring, ikke statiske entiteter. Tid, også den fjerde effektive dimensjonen, er dynamisk og ikke en beholder med eksisterende fortid/fremtid. Fysiske spor finnes nå; mulige videreføringer er ikke framtidige realiserte tilstander. En referanseklokke må selv være en fysisk syklus, og sammenligningsforhold kan endres. Grafens steder, parametertid, sannsynlighetsfordeling og metrikk i beregningene er REPer, ikke fundamental ontologi.

## DER 1 — reversibel lokalkobling gir opphold og retningsdrift uten egen kraft

Valgt endelig sammenkoblet symmetrisk nabostruktur med positive nåtidige belastninger k_i og reversible overganger med rate per valgt fysisk referanse
r_ij=(D/h²) (k_i k_j)^(a/2)/k_i, a≥0.

Eksakt på endelig nettverk: π_i=k_i/Σk. Bevis: π_i r_ij=(D/h²)(k_i k_j)^(a/2)/Σk=π_j r_ji. Uavhengig av a har alle disse modellene **samme** stasjonære π og null rettet stasjonær strøm på hver kant.

I homogen organisering k gir r∝k^(a-1). For k=(1,2,4,2,1), fra område 2 mot høyere last i område 3:
P_+=2^a/(1+2^a). Beregnet a=0 ->.5, a=.5 ->.585786437626905, a=1 ->.666666666666667. Samtidig er homogen overgangsrate ved k=4 relativt til k=1: 0.25,0.5,1. Dermed er opphold og retningspreferanse prinsipielt adskilte selv om begge kan avhenge av k.

I glatt 1D romlig *representasjon* med q=ln k og h→0:
L f=(D/k)∂_x(k^a ∂_x f).
D_eff=Dk^(a-1).
b=aD_eff ∂_x ln k.
Generelt i d-dim analog: L f=(D/k)div(k^a grad f) der naboskjema gir isotrop kontinuumsgrense.
Numerisk finitt-differanseprøve for q=.7x+.2x² ved x=.4, h=.0125 ga:
a=0: b=0, D_eff=.7319815282283126 (eksakt);
a=.5: b=.3678937688762517 versus analytisk .36789045185953795;
a=1: b=.8600175786652585 versus .86.
Disse er *drifthastigheter per referansesyklus*, ikke gravitasjonsakselerasjoner.

### Ytterligere analytisk NEG — eksakt 1/k-brems og ingen rettet drift

Mer generelt anta lokal utgangsrate (D/h²)Γ(k_i,k_j)/k_i med en glatt, symmetrisk funksjon Γ(u,v)=Γ(v,u) og Γ(k,k)=C konstant for alle k. Da dΓ(k,k)/dk=∂1Γ+∂2Γ=2∂2Γ=0 ved symmetri. Dermed ∂2Γ(k,k)=0. Ledende svakgradient-asymmetri mellom naboene forsvinner, og det kontinuerlige driftleddet b=0. Diffusjonskoeffisienten er DC/k. Med andre ord: En homogen prosess som bremses nøyaktig som 1/k, og symmetriske, glatte nabokoblinger som ikke får flere kanaler ved høyere homogen k, *kan ikke* generere den etterspurte gradientdriften i første orden fra k alene. Dette er et modellklassespesifikt **no-go**, ikke universelt argument mot GTRCM. Ekstra virksomhet eller alternativ transmisjonsregel kreves.

## DER 2 — ingen vedvarende rettet klokkesyklus under lokal detailed balance

Under detailed balance gjelder J_ij=π_i r_ij−π_j r_ji=0 på alle kanter. Dermed er gjennomsnittlig stasjonær rettet syklusfluks nøyaktig null. En stokastisk realisering kan gjennomløpe sykluser tilfeldig, men modellen har ingen vedvarende orientert fasefremdrift. Dette utelukker *ikke* deterministiske reversible sykluser uten detailed balance; det er en betinget sperre for modellen vi undersøker.

Innfør tre operative faseklasser i ring, lokale belastninger k=(1,2,4) og rettet, ikke-likevekts virksomhet J=0.8 med symmetrisk del C=1:
r_(i,i+1)=(C+J/2)/k_i,
r_(i,i−1)=(C−J/2)/k_i,
for C>|J|/2.
Stasjonær fordeling π_i=k_i/7 og hver netto fasekantstrøm j=J/7=0.11428571428571428 per valgt fysisk referanse. Frekvens av netto omløp j, tilsvarende 8.75 referanseenheter per netto omløp. Felles k→4k gir j→j/4 og 35 referanseenheter per netto omløp, mens π er uendret. Hvis referansen bremses på samme måte, er endringen relativt umålbar uten annen tilgjengelig sammenligning.

I den valgte kontinuerlig-tids Markov-modellens stokastiske termodynamikk:
σ=3(J/Σk)ln[(C+J/2)/(C−J/2)]=0.29050212356132704 positive entropienheter per referanseenhet.
Dette er ikke en identifikasjon av ontologisk tid eller fysisk entropi.

**Klokke-kvalitet som egen forskjell:** For homogen fasering med tre faser, uniform k=2, netto frem-bak-sirkulasjon og T=1000 referanseenheter har en uinnpakket nettofase-teller (N_+−N_-)/3
E[n]=J T/(3k)=133.3333 omløp,
Var[n]=2CT/(9k)=111.1111 omløp²,
sd≈10.5409. Frem- og bakoverstegene er uavhengige Poisson-prosesser fordi ratene er konstante i dette spesialtilfellet. En rettet gjennomsnittssyklus er ikke automatisk en presis klokke; faktisk støy og kohærens må prøves separat.

## DER 3 / NEG — samme tidsdilasjon, inkompatibel lysavbøyning

Valgt svaktfelt, kvasi-stasjonær, effektiv metrikkfamilie:
ds²=−α(x)² c² dt²+α(x)^(−2η)d\mathbf x².
Alle η har samme lapse α og dermed samme relative redshift for stasjonære referanser i dette koordinatregimet, men relativ romlig respons varierer.
For null videreføring er den optiske indeksen n=α^(−1−η). Når α≈1+Φ/c² med Φ=−GM/r og b passeringsparameter:
δ≈2(1+η)GM/(bc²).
Ved solranden (M_sun=1.98847e30 kg, R_sun=6.957e8 m):
η=−1 (konform Minkowski): δ=0 buesekunder, faktisk null optisk bøyning i den statiske kartmodellen;
η=0: δ=.8756216406841223 buesekunder;
η=1: δ=1.7512432813682446 buesekunder.

Cassini (Bertotti, Iess, Tortora, Nature 2003, DOI 10.1038/nature01997) rapporterte PPN γ=1+(2.1±2.3)×10^(−5). I svakfeltsformen her korresponderer η med PPN γ. Dermed er en ren klokkefaktor uten utledet romlig kobling (η=0) ikke en tilstrekkelig teori.

## Hva som mangler, presist

(1) Generer local k, nabokobling og faseasymmetri J fra relasjonering i stedet for å velge dem. (2) Forklar hvorfor én bestemt a samt en gravitasjonsakselerasjon heller enn transportdrift følger; b har dimensjon lengde/tid, mens g er lengde/tid², så et fysisk treghets-/persistensledd må bestemmes uavhengig. (3) Utled hvorfor optisk spatial exponent η≈1 i solsystemregimet fra samme relasjonering. (4) Kalibrer mot universelle data om gravitasjon, linser, kosmologi, uten mørke komponenter; ennå ikke gjennomført.

Kontrollkode: `notes/gtrcm_2026_10_14_dwell_drift_cycle_optics.py`. Den ble utviklet og kjørt i den aktuelle analyseøkten; algebra og tall ble kontrollert. Denne rapporten endrer ingen tidligere, mer optimistiske hypoteser i stillhet. Ingen andre grener endret.
