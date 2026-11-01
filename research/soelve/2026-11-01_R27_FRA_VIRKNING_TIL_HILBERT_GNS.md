# Sølve R27: Fra relasjonering til Hilbert-rom via GNS

**2026-11-01 · SRC/ONT/REP/DER/DEM/NEG/OPEN · ingen naturfysisk GEN.**

## Problem og resultat

I GTRCM P0/P1a/P3/P6 er ikke partikler, felt, rom, tilstander eller Hilbert-rom ontiske startobjekter. CFS, den klart mest omfattende eksterne fysiske kandidaten vi fant, begynner matematisk med et komplekst Hilbert-rom, signaturbegrensede operatorer og et positivt universalmål. Kan Hilbert-konstruksjonen komme ETTER den operative differensieringen i stedet for før?

**Ja, som en betinget MATEMATISK representasjon.** Dette er det kjente Gelfand–Naimark–Segal-teoremet (GNS), ikke en ny GTRCM-utledning. Den fulle konstruksjonen ble i mars 2026 formelt kontrollert i Isabelle/HOL av Schmoetten og Fleuriot: https://isa-afp.org/entries/Gelfand_Naimark_Segal.html .

## Fra komponerbare virkninger til representasjon

Velg en kompleks unital *-algebra A av sammensettbare endringsbeskrivelser og en **positiv, normalisert, FYSISK fortolkbar** funksjonal omega, med omega(a* a)>=0 og omega(1)=1. Da gjelder:

    <a,b>_omega = omega(a* b).
    N_omega = {a in A | omega(a* a)=0}.
    H_omega = completion(A/N_omega).
    pi_omega(c)[a] = [ca].
    omega(c) = <[1],pi_omega(c)[1]>.

Hilbert-rommet H_omega og operatorrepresentasjonen pi_omega KONSTRUERES fra positiv virkningsrespons og ekvivalens; de blir ikke gitt som primitive fysiske ting. Men *-algebra, kompleksstruktur og omega er valgt operative og matematiske premisser, ikke utledet av P0 alene. Matematisk komposisjonsidentitet er ikke absolutt fysisk ingenting.

## R27 eksakt modell med endelige, reversible prosessord

Velg D3-presentasjonen r³=s²=e og srs=r^-1. Seks forskjellige sammensetningsklasser (k,f), k=0,1,2 og f=0,1, med

    (k,f)*(l,g) = (k+(-1)^f*l mod 3, f XOR g).

Velg som test en positiv funksjonal som varierer med faktisk responderende adkomst:

    omega_p(h)=(1-p)*delta_(h,e)+p, 0<=p<=1.

Den første termen er kanonisk positiv gruppesporrespons, den andre er en positiv triviell karakter; deres blanding er positiv.

GNS Gram-matrisen er EKSAKT

    G(p) = (1-p)*I6 + p*J6.
    eigenvalues: 1-p (mult. 5), 1+5p (mult. 1).

Derav er dim H_omega =6 for 0<=p<1, men dim H_omega=1 for p=1. På alle testede p er det positiv responssammenheng. Alle D3-venstrevirkninger respekterer Gram, ikke-kommuterer når de skal, og den sykliske forventningen gjengir omega.

I GTRCM-språk: et og samme komponerbare virkningsrepertoar kan gi ulike operativt skillelige representasjonsdimensjoner gjennom en aktuell positiv respons. Det er ingen nødvendighet for seks primitive «ting» bak de seks forskjelliggjøringene.

### Reproduksjon

**Greg og Mac: 5/5 enhetstester hver PASS.** Wolfram uavhengig bekreftet Gram-karakteristisk polynom, rank 6 og 1 for p=0 og 1, og spekteret 7/2 samt 1/2 fem ganger for p=1/2. Original kode og JSON bevart på samme gren:
- experiments/soelve/soelve_r27_gns_from_processes.py
- experiments/soelve/test_soelve_r27_gns_from_processes.py
- experiments/soelve/results/r27_process_to_gns_hilbert.json

## Tilknytning til CFS og fysisk fullstendighet

En mulig, MEN IKKE BEVIST naturlig vei er:

    virksomt komponerbare forskjeller og faktisk positiv respons
      -> GNS gir H og operatoralgebra
      -> CFS velger signaturbegrenset F, positivt universalmål rho
      -> causal action minimeres over fysiske relasjonelle videreføringer
      -> effektive feltlover kan følge i utvalgte fysiske regimer.

Etablert forskning publisert 2026 demonstrerer relasjonell CFS-romtid som korrelasjonsnett (Fischer/Paganini), Einstein–Dirac-ligninger fra causal action i et glatt globalt hyperbolsk grensefall (Finster/Fischer), og ikke-abelsk Fock-kvantefeltgrenseteori (Dappiaggi/Finster/Kamran/Reintjes). En effektiv ikke-relativistisk Born-kompatibel kollapsmodell er publisert i 2024 (Finster/Kleiner/Paganini). Primærlenker og kildeprioritet finnes i den fulle R25–R26-revisjonen på denne grenen.

**Ikke bevist eller levert:** Hvorfor akkurat en kompleks C*-algebra, faktisk omega, fermionisk CAR, den spesielle CFS-Lagrangian, n, universalmålet rho, 3+1, faktisk Higgs, full GR+QFT i samme grense eller alle målte koblingskonstanter følger fra GTRCM. GNS teoremet er kjent og fullt matematisk; GTRCM-GNS-CFS-kjeden er en mulig forskningsbro, ikke en ferdig demonstrert naturlov.

## Matematisk lov versus faktisk tilstand

R25–R26s kontinuerlig forskjellige CFS-minima er flere faktiske **tilstander innen samme lovfunksjon**, ikke i seg selv flere fundamentale lover. Tilstands- og initialdatamangfold er forenlig med en fullstendig dynamisk teori. Ikke gjør feilslutningen at et variationalt minimum alltid skal gi én unik verdenshistorie. R6 var noe annet: relativ koblingsstyrke mellom forskjellige dynamiske responseventer var lovparameterfrihet. GTRCM P9 krever fortsatt at mulig og virkelig ikke forveksles.

**Svar:** Hilbert-rommet trenger matematisk ikke å komme før virkning. Men selv en GNS-representert CFS gir ennå ikke en unik faktisk universell mikrolov av GTRCMs P0–P11. Å påstå det ville bryte kildekrav og empirisk etterprøvbarhet.
