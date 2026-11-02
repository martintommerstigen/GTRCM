# R49 — Null retning i CFS' kausale virkning, men ikke i medvirkende vitnes respons

**2026-11-02. Løpende forskningsoppdatering · DER/DEM/NEG/OPEN.** Kilde, full kode og tester på Sølves gren. Ingen main/CORE-endring. Kjør experiments/soelve/soelve_r49_flat_EL_noselection.py.

Fra R48 konstrueres to forskjellige normaliserte positive CFS-spin1-universalmål på H=C³, rho_A (12 MUB rank1-projektorer) og rho_B (9 Hesse-SIC og 12 roterte MUB). Begge er prosjektive 2-design og har **samme utpekte P0 apparatatom med vekt 1/12**. Begge oppfyller den komplette nødvendige førsteordens CFS Euler–Lagrange-betingelsen mot alle lokale trace1 rank2-kandidater fra R47. Som i R48 har de samme one- og two-copy source-only respons, men forskjellige third-copy respons ved gjentatt forberedelse fra faktisk SAMME kilde.

**R49:** For rho_t=(1-t)rho_A+t rho_B, 0<=t<=1, er også ALLE mellomliggende universalmål prosjektive 2-design. Derfor holder de identisk

    S(rho_t)=1/12, T(rho_t)=1/6,
    dS/dt=d²S/dt²=0,
    ell(X)-S=(b+b²)/12 >=0

for alle admissible trace1 selfadjoint spin1 X med eigen=(1+b,-b,0), b>=0.

Vitnet er ett fysisk utpekt og uforandret P0-operatorbidrag med samme vekt i hele familiens fullstendige rho_t. Når én kildeoppskrift holdes VIRKSOM gjennom tre kildeforberedelser, men P0-atommet utelates fra source-only-trekkene, er responsen

    p_t=P(+++\mid samme faktisk videreførte kilde)
       =1/33+(6121/1375000)*t,
    dp_t/dt=6121/1375000>0.

**Null action-jet, men ikke-null virkende probe.** Dette er et konstruktivt moteksempel mot at bare den statiske CFS causal action og dens førsteordens EL-informasjon entydig bestemmer hvilken av disse fysisk forskjellige fortsettelsene som skal realiseres. Det er IKKE moteksempel mot at en full fysisk teori med mer informasjon eller dynamisk seleksjon kunne gjøre det.

**VIKTIG:** t er EN PARAMETER på MULIGE mål og er IKKE fysisk tid. Å velge t(s) med et internt klokke-/proveniensregister krever ekstra lov og fysisk samvirke; både stå stille, endre framover og endre motsatt er matematiske muligheter som ikke velges av S og EL alene. Dette er heller ikke et tidslikt CFS-regime: samtlige lokale korrelasjoner er rank1, så R39 gir CFS temporal C=0 for alle par. Born og evnen til gjentatt kildepreparering er fremdeles importerte kvanteinstrument-REP.

**Testing:** python3 -m unittest -v test_soelve_r49_flat_EL_noselection.py bekreftet 5/5 tester på Greg 2026-11-02. Mac valideres separat før den oppføres som bekreftet. R25–R48 har 109/109 tester bekreftet på Greg. R49 inngår ikke i denne eldre 109-testløperen.

**Neste alvorlige kontroll:** Hvis et fysisk proveniensregister skal bli en DEL av det samme CFS-universalmålet, kan det ikke behandles som en kostnadsfri etikett. Å legge til orthogonale registertilstander utvider Hilbert-representasjonen og endrer de kausale korrelasjonskjernene. Test eksplisitt lifted-P_i=P_i tensor |r_i><r_i|, med lifted-L_ij=L_ij*|<r_i|r_j>|^4. Kontroller om gammelt universalmål-minimum og samme interne vitne faktisk overlever utvidelsen, og presenter aldri den gamle kildetredjeordens-observasjonen som automatisk selvkonsistent i den utvidede modellen.
