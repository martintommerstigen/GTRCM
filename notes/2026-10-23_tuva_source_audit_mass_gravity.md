# Tuva — kildebasert revisjon av masse/gravitasjonsforsøk (2026-10-23)

Kilder lest fra hovedgrenen: README.md, GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md, NEGATIVE_RESULTS.md, experiments/microfluctuation_mass_gravity/model.py, experiments/microfluctuation_mass_gravity/falsify_shared_density.py, CORE.md (tom). Dette er en delrevisjon, ikke gjennomgang av alle eksperimenter. GitHub code search ga ingen treff fordi repository ikke er indeksert; ikke tolket som manglende filer.

## Historisk pil
model.py: (1) kubisk-kvintisk støyindusert lukning i 1D; (2) relasjonell mengde Q=sum phi²; (3) separat pålagt 3D Gauss/Poisson-projeksjon; (4) akselerasjon uavhengig av testmengde fordi både kildekobling og treghet er definert proporsjonalt med Q. Alle deler REP/DER, ikke GEN.

NEGATIVE_RESULTS.md + falsify_shared_density.py: samme lukningsfamilie, men kanonisk kinetisk komplettering T=1/2 sum (d_t phi)² og translasjonsansats phi(x-X(t)) gir M_trans=sum |grad Phi|². Rapporterte 24 replika, 23 vedvarende; corr(Q, barrier)=0.975534793517, corr(Q,M_trans)=0.798912879798, corr(M_trans, components)=0.998649339134. Replika 5 og 10 har Q-ratio 3.135 mens M_trans bare avviker 1.14 %. Den naive universelle identifikasjonen Q∝M_trans overlever ikke dette forsøket.

## Ny kildekodebasert kontrollhypotese
Koden bruker sentral differanse g_i=(phi_(i+1)-phi_(i-1))/2 for M_trans. Den opprinnelige gitterdynamikkens gradientenergi bruker kantdifferansen d_i=phi_(i+1)-phi_i. For Fouriermodus exp(iki) vektes disse av sin²(k) og 4sin²(k/2). Ved k=pi er sentralgradientens norm null mens kantnormen er maksimal. Derfor må translasjonsresultatet stresstestes med begge diskretiseringer, oppløsningsvariasjon og spektralfordeling. Dette er en analytisk diskretiseringsadvarsel, ikke påvist feil i rapporterte data.

## Viktigere å teste enn enda en toy
1. Hent og kjør den faktiske koden med identiske parametere og seed, og sammenlign alle tall.
2. Lag alternative gradientestimater på de samme profilene; mål forskjeller og korrelasjoner, særlig ved interface-dominerte lukninger.
3. Varier gitteravstand med konsistent skalering av diffusjon, støy og måleoperator.
4. Undersøk om kilde-respons og inertirespons kan måles ved uavhengige perturbasjonsprotokoller i én og samme dynamikk.
5. Sammenlign mot nullmodeller (antall grenseflater, bredde, amplitude, tilfeldig omfordelte profiler).

## Status
Ingen ny full simulering eller bred repo-revisjon utført i denne runden. Ingen promotering til CORE. Bevar kildeveien og negative resultater.
