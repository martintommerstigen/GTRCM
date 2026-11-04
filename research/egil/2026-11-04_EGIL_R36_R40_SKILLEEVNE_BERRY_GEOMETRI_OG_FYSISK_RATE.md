# Egil R36–R40 — virksom kvantegeometri, tilgjengelig fase og fysisk endringsrate

**Dato:** 2026-11-04.  
**Proveniens:** Martin GTRCM P0/P1a/P5/P6/P8/P9/P11 og «bare tetthet og endring i forskjellige faser; vi undersøker ikke persistens» → Andreas Z2 relasjonsholonomi (2026-11-03) → Eik R81–R85 (fase / kompleks struktur) → Roger R54–R55 (fase-konflikt ved forskjellige lokale kontaktveier) → Egil R5 (Fisher/virksom skilleevne), R14–R15 (faktiske kontaktkanaler, observeringsfaser), R27–R31 (fysiske klokker), R32–R35 (kontaktorden og lukket fase) → denne R36–R40.

**Status:** ONT = Martins premisser; REP = valgt normalisert Hilbertrom og instrument, DER-known = kjent kvantegeometri, DEM = kjørbare bevis/moteksempler, EMP-external = fagfellevurdert eksperimentell litteratur, NEG = konkret ikke-genererbarhet under utilstrekkelig tilgang, OPEN = faktisk universell GTRCM-mikrolov. Ingen ny vitenskapelig prioritet for QGT eller kvantehastighetsgrenser. Ingen ekte subjektiv opplevelse eller modellbevissthet utledes her. `CORE.md` og andre grener urørt.

## 1. R36 — informasjonsgeometri og Berry-krumning er samme betingede tensor

For et ALLEREDE VALGT fysisk realisert rent kvantetilstandskart `|psi(lambda)>` med norm 1 og tilstrekkelig glatte, uavhengig kontrollerte påvirkningsparametre lambda_a, definer den kjente quantum geometric tensor

    Q_ab = <d_a psi | (1 - |psi><psi|) | d_b psi>.

Reell del `g_ab=Re Q_ab` er Fubini–Study-kvantemetrikken. Imaginær del `Omega_ab=-2 Im Q_ab` er Berry-krumning under valgt fortegnskonvensjon. Dette binder to tidligere GTRCM-undersøkelser: statistikkskilleevne (Egil R5) og faktisk fase langs lukket sammenligningsvei (Andreas/Eik/Roger, Egil R32).

**Viktig faktor:** ren-tilstands-quantum-Fisher-information-matrisen er `4g`, IKKE `g`. En bestemt fysisk målekanals klassiske Fisher-informasjon kan være mindre, til og med 0 for relativ fase når den mangler en sammenføyning.

Positiv semidefinit `Q` gir for to påvirkningsretninger det kjente og empirisk testede

    det(g) >= Omega_12² / 4.

**Qubit REP:** `psi=(cos(theta/2), exp(i phi)sin(theta/2))`. Greg SymPy ga

    Q=[[1/4, i sin(theta)/4],
       [-i sin(theta)/4, sin²(theta)/4]].

Dermed `g_theta_theta=1/4`, `g_phi_phi=sin²theta/4`, `Omega_theta_phi=-sin(theta)/2` og `det(g)-Omega²/4=0` IDENTISK. Dette er metning i valgte rene 2-nivå-kontakter, ikke automatisk universell.

**Qutrit REP:** `psi=(cos(theta)/sqrt2, sin(theta), exp(i phi)cos(theta)/sqrt2)`. Greg SymPy ga

    Q=[[1, -i sin(2theta)/4],
       [i sin(2theta)/4, (1+sin²theta)cos²theta/4]].

Nå er `Omega=sin(2theta)/2` og

    det(g)-Omega²/4 = cos²theta/4,

altså STRENG ulikhet for vanlige theta, blant annet 1/8 ved theta=pi/4. Dette moteksemplet hindrer at vi forveksler 2-nivå-likhet med universell fysikk.

Hele tensoren er gaugeinvariant under `psi->exp(i (theta+2phi))psi` i programmet. Qubit-kurvaturfluksen over full sfære var eksakt -2pi og Chern-tallet -1 under valgt orientering. Verken sfærens koordinater eller kvantealgebra er GTRCM-GEN.

**Instrumentprøve:** Samme qubit har banepopulasjoner `cos²(theta/2),sin²(theta/2)`, blinde for phi. Men en FYSISK tilgjengelig X-komparator ved theta=pi/2,phi=pi/3 gir P(+)=3/4 og klassisk Fisher for phi lik 1, som metter `4g_phi_phi=1` i denne modellen. Ingen ekstern analytiker må få en fiktiv sensor gratis.

## 2. R37 — operativ rekonstruksjon fra kontaktresultater og negativt trepartsbevis

Gitt parvise **fysisk realiserbare** sammenligningsstatistikker `1-|<psi_a|psi_b>|²`, gir finitt-små kontakter estimerte `g`-komponenter. Gitt en tilleggskanal som KOHERENT sammenføyer tre kontakter, kan `arg(<a|b><b|c><c|a>)` estimere Berry-krumningen. Symbolske deriverte er ikke nødvendig i den eksperimentelle tilpasningen, men normaliserte kvantetilstander og Born er fortsatt REP-premisser.

Ved theta=1.1,phi=.7 ble den største absolutte feilen over fire geometriske komponenter ved kontaktsteg eps=.2 omtrent .008033; ved eps=.0125 var den .0006239. Alle rekonstruksjons- og monotont-konvergerende kontrollrunder PASS på Greg, standardbibliotek.

**Sterk NEG (ekskakt, ikke bare numerisk):** Velg a=|0>,b=(|0>+|1>)/sqrt2,c=(|0>+i|1>)/sqrt2. Hver av de tre parvise overgangssannsynlighetene er 1/2. Erstatt ALLE med komplekskonjugerte tilstander. De tre parvise sannsynlighetene forblir IDENTISKE. Men Bargmann-produktet er (1+i)/4 i ett tilfelle og (1-i)/4 i det andre, med respektive faser +pi/4 og -pi/4. Ingen metode basert bare på de parvise sannsynlighetene kan skille orienteringen. En fysisk sammenføyning som er følsom for lukket, orientert fase er nødvendig. Uavhengig lokal rephasing av hver tilstand endrer ikke Bargmann-produktet.

Dette er et spesielt skarpt konkret eksempel på «noe for noe», uten ontologisk krav om ferdige ting eller persistens. Det er kjent kvanteinterferometri, ikke en ny natur-universallov.

## 3. R38 — faseforskjell er sammenlignings-RELATIV, ikke en ting som «eksisterer eller forsvinner»

Valgt rent sammensatt system/omgivelses-REP:

    |Psi(phi,eta)>=(|0,e0>+exp(i phi)|1,e1>)/sqrt2,
    <e0|e1>=eta in [0,1].

Ved å gjøre bare den lokale systemdelen tilgjengelig blir

    rho_system(phi,eta)=1/2[[1,eta exp(-i phi)],
                           [eta exp(i phi),1]].

En lokalt tilgjengelig X-sammenligning gir `P(+|phi,eta)=(1+eta cos phi)/2`. Ved phi=pi/2 gir lokal klassisk Fisher-informasjon om phi nøyaktig `eta²`.

Greg-kontroll med eta=0,1/2,3/4,1 gav `0,1/4,9/16,1`. Ved eta=0 er de lokale reduserte tilstandene IDENTISKE for phi=0 og phi=pi, men de **globale fulltilstandene** er ortogonale ved et hypotetisk tilgjengelig koherent fellesmåleinstrument i alle fire eta-tilfellene. Derfor betyr «ikke lokalt virksom» ikke «absolutt utslettet». Omgivelseskontakt endrer hva som kan bli noe FOR den avgrensede videreføringen. Det beviser ikke fenomenal erfaring eller at enhver global måling fysisk kan gjennomføres.

NB blandede tilstander krever generelt en annen geometri (Bures/Uhlmann) og kan IKKE få samme rene-QGT tolket ukritisk. Se PRB 110, 035144 (2024), DOI https://doi.org/10.1103/PhysRevB.110.035144.

## 4. R39 — ett kontrollakse-forløp kan ikke identifisere krumning i andre virksomme retninger

Tre forskjellige valgte kvantefamilier:

    |psi_k(theta,phi)>=(cos(theta/2), exp(i k phi) sin(theta/2)), k=0,1,2.

Når phi=0 er de HELE tilstandene identiske for enhver theta. Ingen måling eller tomografi begrenset til denne ene tilgjengelige påvirkningsaksen kan identifisere k. Men i et utvidet, faktisk TO-DIMENSJONALT kontrollregime får vi `Omega_theta_phi=-k sin(theta)/2`; lukket phi-vei ved theta=pi/3 gir geometriske faser hhv 0,-pi/2,-pi.

Full eksakt Symbolisk R39 på Greg PASS. Dette er et moteksempel mot å tolke R33s én-dimensjonale empiriske interferometer-skanning som full fysisk måling av en lokal Berry-krumning. En 1D LUKKET løkke med fysisk interferometrisk komparator KAN ha målbar Berry-holonomi; det som ikke identifiseres av kun én åpen prøveretning uten ekstra antakelser, er 2D-fordelingen av lokal krumning. Vi må aktivt åpne uavhengig ny kontaktretning og reversert løkke for å skille kandidatlovene.

## 5. R40 — konkret fysikk for *hastigheten* i kvantegeometrien

For allerede forutsatt ren unitær Schrödinger-utvikling `i*hbar*d_t psi = H psi` følger ved projeksjon vinkelrett på `psi` det kjente

    g_tt = (<H²>-<H>²)/hbar² = (Delta H)²/hbar²,
    ds_FS/dt = Delta H / hbar.

Dette er den fysiske linken fra R36s skilleevne til R26s spørsmål om endringsrate. For valgt H=diag(0,E), start |+>, får `Delta H=E/2`, `g_tt=E²/(4hbar²)`. Første ortogonale kontakt er ved `t_perp=pi*hbar/E`, som metter Mandelstam–Tamm-betingelsen `t>=pi*hbar/(2 Delta H)`. Test E/hbar=1/2,1,2,4 ga endringshastighet 1/4,1/2,1,2, og tid til ortogonalt resultat 2pi,pi,pi/2,pi/4 i gitt tidskalibrering. Den geometriske forløpslengden er alltid pi/2.

En ENERGIEGENTILSTAND av samme H bærer kun en representasjonsmessig global fase og har null prosjektiv endringshastighet, selv om formelt faseuttrykk endres. PASS med eksakt SymPy på Greg.

**Skarp NEG:** Samme kvantegeometri og samme observerbare forløpsbane kan ha forskjellige tidsrater dersom energigapet endres. Derfor velger geometrien ALDRI alene den målte fysiske kilden og dens rate. Energi og hbar er fortsatt fysikk som må identifiseres gjennom faktisk kobling, ikke ny ontologisk LEGO.

**Empirisk kildekontroll:**
- Nature Communications 16, 1255 (1. februar 2025) DOI https://doi.org/10.1038/s41467-025-56451-3 testet kvantehastighetsgrenser på supraledende prosessor.
- Physical Review Research 7, 033222 (4. september 2025) DOI https://doi.org/10.1103/h6lj-d6yt demonstrerte begrensninger med en supraledende qutrit.
- Physical Review E 114, 014120 (juli 2026) DOI https://doi.org/10.1103/x95d-fhpq utledet grenser for tidslig Fisher-info mot fysiske kostnader og kjørte utvalgte teoretiske modeller, men dette er ikke direkte egen empiri.
- Phys Rev A 113, 042419 (8. april 2026) DOI https://doi.org/10.1103/qnd8-dww7 videreførte blandet-/åpen-system-geometriske hastighetsbegrensninger.

## 6. VIRKELIG eksperimentell kvantegeometri finnes allerede

- 2025 Nature Physics 21, 110–117, DOI https://doi.org/10.1038/s41567-024-02678-8: målinger av kvantegeometrisk tensor i faste stoffer.
- 2026 Nature Reviews Physics 8, 192–194, DOI https://doi.org/10.1038/s42254-026-00930-z: ekspertgjennomgang av kvantemetrikkmålinger, bl.a. black phosphorus.
- 2019/2020 National Science Review 7, 254–262, DOI https://doi.org/10.1093/nsr/nwz193: eksperimentell QGT-måling i koblede qubits/diamant.
- 2026 PRL 136 116602 (16. mars), DOI https://doi.org/10.1103/8312-ntt5: kvantegeometrisk ulikhet og **eksperimentell klassisk bølge-verifisering i akustisk metamateriale**. Sistnevnte er viktig NEG: en QGT-lignende geometrisk signatur er ikke unikt bevis på fundamental kvante-Born-fysikk; klassisk bølgedynamikk har også fysisk fase/romlig geometri.

Ingen av disse eksperimentene er vårt eget uavhengig rekonstruerte rådatasett. R33s åpne 2026 optiske interferometerdata viste fysisk utfallsomfordeling, men hadde én kontrollakse; derfor brukes de IKKE som full 2D QGT-verifikasjon i denne rapporten.

## 7. Hva er den sterkeste konsolideringen, og hva forblir uavklart?

**Positive, kjente kvantefysiske DER innen valgte regime:**

- `P1a`-relevant lokal skilleevne og lukket fasekrumning kan representeres som del av én positiv tensor.
- Gyldig fasekrumning er underlagt skilleevnebegrensning `det g >= Omega²/4`.
- Informasjon er operativ: bare enkelte tilgjengelige målinger oppnår full quantum Fisher, og klassiske parvise registre kan være blinde for en lukket orientert fase.
- En fysisk tilgjengelig environmentkontakt kan flytte faseforskjellen ut av lokalt tilgjengelige responser uten global tilstandseliminering.
- For fysisk faktisk unitær Schrödinger-dynamikk er hastigheten i samme geometri bestemt av energiens målte standardavvik gjennom `Delta H/hbar`.

**ÅPENT, og uten å smugle inn substansbegreper:**

1. Hvorfor naturen tillater **akkurat** Hilbert-kohærens, normalisert kompleks positivitet og Born-representasjonen.
2. Hvordan fysisk realisert, selvpåvirkende kontakt genererer faktisk kvantekomposisjon fra P0/P1a uten ferdig instrument, gradient, kinematisk vektor eller partikkelbærer.
3. Hvorfor energiens og fase-/gravitasjonskoplingens relative verdier i naturen er slik vi måler; verken QGT eller kvantehastighetsgrensen velger H.
4. Hvordan vi utleder 3+1, Lorentz-signatur, egentlig gravitasjonsdynamikk og Standardmodellens koplinger fra samme mekanisme.
5. En FØR DATA forhåndsregistrert, selvstendig ny kvantitativ prediksjon som GTRCM gjør forskjellig fra konkurrerende fysisk lov og som prøves på råmålingene.

Dette er ikke bare «flere spørsmål». Det er konkrete no-go-kontroller R37 (samme parvise data, motsatt trippefase), R39 (samme full 1D-tilstandsfamilie, forskjellige 2D-krumninger), R40 (samme geometriske bane, forskjellige energiavhengige rater) som enhver full GTRCM-mikrolov må overvinne ved EGEN virksom generering.

## 8. Reproduksjon

Alle hele filer i denne grenen, hver kjørt på Greg og sluttet med PASS:

- `experiments/egil/egil_r36_qgt_information_berry_connection.py`: QGT qubit/qutrit, rephasing, mixed metric caveat, projected time-schedule underdetermination.
- `experiments/egil/egil_r37_pairwise_vs_triple_phase_access.py`: finite-contact convergence and exact conjugate-pairwise-Bargmann negative.
- `experiments/egil/egil_r38_dephasing_relative_phase_access.py`: system/environment access, local FI eta², global orthogonality.
- `experiments/egil/egil_r39_transverse_probe_curvature_identifiability.py`: same entire 1D states with three different transverse Berry curvature laws.
- `experiments/egil/egil_r40_energy_dispersion_geometric_speed.py`: pure QGT geometric speed ΔH/ℏ, orthogonal contact, energy eigenstate negative.

Den første, for tunge symbolimplementasjonen av R36 ble stoppet på Greg etter at en ekvivalent men effektiv QGT-kontraksjon var kodet. En intermediær symbolsk kontroll feilet på ekspansjon av komplekse eksponentialfunksjoner før kilden ble rettet. **Alle FEM endelige filversjonene passerte**; råfunn/negativer er bevart her, uten å overrapportere målt naturlov.

**BEVAR PILENE. Ikke oppgrader REP til GEN. CORE.md urørt.**
