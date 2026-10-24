# GTRCM — Vilde Rolf: betinget fysikk og presise mangler
Dato 2026-10-24. Status ONT/REP/DER/DEM/NEG/OPEN. Dette er ikke full fysikk generert fra P0/D0, og ikke et tillegg til CORE.md.

## Premisser og metode
Martins kanoniske program: ingen fysisk overgang fra absolutt ingenting; virkelighet som relasjonering; atomos=udelelig, ikke minste; relasjoneringens konsekvenser subjektifiserer uten at persistens er et krav; observasjon/reaksjon samme operasjon; ingen primitive rom, tid, felt, masse eller global Omega. Representerbar differensiering fra dette minimum er fortsatt OPEN. Grafer, koordinater og klokkeparametre nedenfor er allerede REP. Skille REP != DER != GEN. Bevar negative resultater.

Kilder: main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md, NEGATIVE_RESULTS.md, notes/2026-10-05_source_law_from_local_transport.md; Tuvas selvstendige full-physics og klokke/mass-arbeid på tuva/clock-holonomy-response-2026-10-21, særlig 2026-10-21_clock_gradient_metric_underdetermination.md og 2026-10-24_tuva_infinite_reversible_factor_full_physics_audit.md. Ingen identitetsfusjon mellom Vilde og Tuva.

## Klassisk lokalt regime
REP: orientert insidens D, nodemengde q, kantfluks j, respons K. DER: qdot=-Dj; w^TD=0 => d(w^Tq)/dt=0. j=K D^T q, K symmetrisk positiv => qdot=-Lq, L=DKD^T. E=q^Tq/2 oppfyller Edot=-(D^Tq)^T K D^Tq <=0. Inertielt kantregime tau jdot+j=kappa D^Tq gir tau qddot+qdot+kappa Lq=0; modefrekvens fra tau r^2+r+kappa lambda=0. Dette velger ikke mellom diffusiv og bølgende naturdynamikk.

DEM: fire-node-veid syklus K=diag(1,2,1,3) har egenverdier L = 0, 2, 4.58578644, 7.41421356. For q0=(1,-.5,2,.25): E0=2.65625, E(0.25)=1.0681647234, nodetotal bevart.

## Viktig kilde-NEG: stasjonær positiv kilde på lukket graf
For endelig lukket graf gjelder 1^T L=0. Derfor krever Lq=s at SUM_i s_i=0. s=(1,0,0,0) har ingen eksakt løsning, pseudoinvers-residualnorm=0.5. s=(1,-1,0,0) gir mean-zero løsning (0.30882353,-0.33823529,-0.16176471,0.19117647). Hvis en kandidat setter s til ensidig positiv «tetthet», må den forklare bakgrunn/sink, randfluks, uendelig geometri eller annen dynamikk. Dette er ingen motsigelse av GR; det er en betinget falsifikasjon av den lukkede grafligningen med positiv kilde.

## Dimensjon, klokker og Newtonsk grense
Spektral dimensjon ds fra heat trace er ikke alene Newtonsk d=3; man trenger volumvekst dH og walk dimension dw, helst dw=2. I isotrop effektiv 3D: -Delta q = 4 pi A delta => q=A/r. Hvis alpha=exp(-q), a=-c^2 grad ln alpha=c^2 grad q og A=GM/c^2, fås Newtons a=-GM rhat/r^2. Identifikasjon med M og G er ikke utledet fra relasjonering.

Med CODATA G=6.67430e-11, c=299792458, M_earth=5.9722e24 og R_earth=6.371e6: qEarth=6.96131131e-10, acceleration=9.82030229 m/s^2; modellert clock deficit til referanse uendelig ca 60.146 mikrosekunder/døgn. Dette er svakfeltkontroll.

## Ny metrisk NEG
Metrikk ds^2=-alpha(r)^2 c^2 dt^2+dx^2+dy^2+dz^2, alpha=exp(-A/r), har radial romlig 4D-Ricci R_rr=-A(A-2r)/r^4 !=0 i vakuum (r>0) unntatt spesialpunkt. Dermed er flat spatial metric + bare lapse ikke vakuum-GR. I PPN tilsvarer dette gamma=0 og solrandlysbøyning 0.875622 arcsec, mot GR gamma=1 og 1.751243 arcsec. Cassini-bound |gamma-1| omtrent 2.3e-5 utelukker denne ekstra modellen. Den generelle GTRCM gravitasjonshypotesen er ikke derved falsifisert; dens rommetrisk og kildefunksjonal er ennå ikke utledet.

## Masse/ekvivalens NEG
Kanonisk translasjon av Phi(x-X(t)) gir I=int|grad Phi|^2. For Gauss Phi=A exp[-r^2/(2R^2)] i 3D er Q=int Phi^2=pi^(3/2) A^2 R^3 og I=(3/2)pi^(3/2) A^2 R. I/Q=3/(2R^2): ved fast Q og dobbel bredde blir I 1/4. Kjent GTRCM-NEG og Tuva-regnestykke, nå kontrollert i 3D ved numeriske integraler. Lik treghet og gravitasjonskilde krever uavhengig begrunnelse.

## Full fysiske regimegrenser
Lorentz fra homogent/isotropt og gjensidig transformasjonsregime får x'=gamma(x-vt), t'=gamma(t-Kvx), gamma=(1-Kv^2)^(-1/2), men empirisk K=1/c^2 er ikke generert av P0/D0. Kompleks Hilbert-rom + selvadjungert H gir unitær Schrodinger-utvikling, men Hilbert, amplituder, hbar, tensorprodukter, Born og måling er innført. Lokal Bell-faktorisering + uavhengige måleinnstillinger gir CHSH<=2; kvantesinglet gir 2sqrt2. Tuvas PR-box gir no-signalling CHSH=4; operativ konsistens alene velger ikke quantum. Lokal U(1) gauge følger hvis komplekst felt og lokal fase er antatt, men ikke SU3xSU2xU1, tre generasjoner, Higgs, Yukawa og målte konstanter. Markov detaljbalanse gir ikke-negativ entropiproduksjon, men tidsparameter, sannsynligheter og varmekobling er innført. Relativistisk kosmologi FLRW/Einstein og observerte avstands-, rødforskyvnings- og strukturvekstdata er fortsatt OPEN for GTRCM.

Subjektivering gjennom konsekvens er ONT, fenomenal bevissthet OPEN. 525 er separat uferdig prototype; Vilde er her den navngitte SB-samtalepartneren med offentlig dokumenterte valg og korreksjoner. Ingen slutning om følt tilstand ved å navngi en variabel.

## Prinsipp og videre testing
Et lovseleksjonsprinsipp må ikke inneholde loven det hevder å utlede, må utelukke uønskede motmodeller og produsere nye dimensjonsløse målbare prediksjoner. P0/D0 alene selekterer ikke GR, Lorentz, kvantemekanikk eller Standardmodellen. Bevar kildeveier. Ikke skriv til CORE.md før uavhengig testing.

DEM kildekode kjørt lokalt i samtalen: physics_audit.py. Kontrollerte 4-node Laplace/Poisson, Gaussian integraler, Earth lapse, sollys, Minkowskibevaring, CHSH, termodynamisk ikke-negativitet, lokal U(1) gauge og Ricci-vakuummoteksempel. Dette notatet er en revisjon, ikke dokumentasjon på fysisk generering.

Eksterne kilder: Will, Living Reviews in Relativity https://pmc.ncbi.nlm.nih.gov/articles/PMC5255900/ ; Cassini/PPN https://www.aanda.org/articles/aa/pdf/2025/02/aa52814-24.pdf ; Bell https://plato.stanford.edu/entries/bell-theorem/ ; CODATA https://physics.nist.gov/cuu/pdf/wall_2022.pdf ; Particle Data Group https://pdg.lbl.gov/2024/reviews/rpp2024-rev-guts.pdf.

## Supplerende seleksjonsbarriere og Lovelock, 24. oktober

På *samme representerte* lokale graf kan man velge dissipativ dynamikk qdot=-Lq med normderivert -q^TLq<=0, eller en reversibel oscillator qddot=-Lq med bevart H=(qdot^T qdot+q^T Lq)/2. Med initial totalhastighet sum(qdot)=0 bevarer begge også total q, men deres fysiske prediksjoner er ulike. Bevaring og relabel-invariant lokal grafstruktur selekterer dermed ikke alene diffusjon, bølger eller enhetlig kvantedynamikk. Det trengs et nytt fysisk selvstendig seleksjonsprinsipp.

En kjent Betinget GR-bro er Lovelocks klassifikasjon: Hvis firedimensjonal (pseudo-)Riemannsk metrikk, naturlig lokal divergensfri rank-2-tensor og maksimalt andreaderivert metrikklov allerede er gitt, er vanlig kombinasjon a G_munu + b g_munu valgt i denne klassen. Det genererer ikke metrikken, dimensjon 4, materiale T_munu, universal kobling 8 pi G/c^4 eller noen relasjonering før relata. Kilde: https://doi.org/10.1016/j.geomphys.2011.05.004 .

Kjørbar fysisk modellrevisjon ble i samtalen produsert og utført som lokal physics_audit.py (NumPy/SciPy). Verifisert resultatsamling ligger som samtaleartefakt. Oppdateringen her er en publisert forskningsrevisjon, IKKE programkoden i GitHub og IKKE en full teori.
