# Egil R16–R19 — samlet GTRCM-fysikkrevisjon etter antibygging

**2026-11-04. Kildelinje:** Martin (GTRCM P0–P11, særlig P1a, og «tetthet og endring i forskjellige faser») → Roger (antibygge), Eik (R67 kontekstuell gluing), Roger (R50–R55 faseholonomi) → Egil R14–R15 (faktisk sensorkontakt og relative faser) → Egil R16–R19.  
**Status:** ONT/REP/DER/DEM/NEG/OPEN. Ikke en empirisk etablert altomfattende fysikkteori. Ingen endring i `CORE.md`.

## 0. Ny orientering

Det er ikke vedvarende identitet/persistens vi trenger å utlede først. En virksom endring kan være noe for en annen virksom endring uten hud, stiv romlig grense eller tidligere ferdige relata. «Tetthet» forutsetter selv et fysisk måleomfang og blir ikke en ny primitiv kloss. «Fase» er i det undersøkte regimet sammenlignbar relativ endring, ikke en global masterklokke.

R15 viste at det samme deterministiske faseforløpet kan se konstant, deterministisk varierende eller statistisk ut gjennom ulike kontakt-/samplingfaser. R19 skjerper dette: For et 120-fase-forløp med 12 utfallsklasser kan H(neste|forrige) være 0.468995593589 (k=1) eller 0.881290899231 (k=7) bit, mens H(neste | siste ti registreringer) blir **eksakt null**. Dette beviser i valgt finit modell at «statistisk» kan være relativt til faktisk tilgjengelig historiedybde, ikke underliggende tilfeldig JA.

## 1. R17: gjensidig samindividuasjon gjennom fase

Den valgte toveis koplingen
`phiA'=omegaA+K sin(phiB-phiA)`, `phiB'=omegaB+K sin(phiA-phiB)`
gir for delta=phiA-phiB
`delta'=DeltaOmega-2K sin(delta)`.
Stabil relativ fase finnes ved |DeltaOmega|<2K, delta*=asin(DeltaOmega/(2K)). Ved DeltaOmega>2K er gjennomsnittlig relativ drift sqrt(DeltaOmega^2-4K^2).

Med DeltaOmega=.8, K=.5 fikk R17 delta*=0.927295218, felles rate 2.0. Med K=.2 fikk R17 numerisk 0.692334 vs analytisk 0.692820; K=0 ga .8. **Begge faser endres ved fysisk kontakt; «observatør» trenger ikke være fast og utenfor.** Den valgte sinusinteraksjonen og tidsparameteren er imidlertid REP, ikke GEN. Dette er kjent koblet-oscillator-matematikk.

## 2. R16: eksakt ikke-relativistisk kvantebro via tetthet og fase

Velg midlertidig et differensierbart x,t-regime, tetthet rho>0, action-valued fase S, m,h og V. Virkningen
`A=integral dt dx[-rho(S_t+S_x^2/(2m)+V)-h^2/(8m)*(rho_x)^2/rho]`
gir ved uavhengig variasjon
`rho_t+(rho S_x/m)_x=0`, og
`S_t+S_x^2/(2m)+V-h^2/(2m)*(sqrt(rho))_xx/sqrt(rho)=0`.

Når globale fase-/regularitetsbetingelser også holder, gir `psi=sqrt(rho)exp(iS/h)` Schrödinger-ligningen
`i h psi_t= -h^2/(2m) psi_xx+V psi`.

**SymPy + Greg kontroll PASS:** begge Euler–Lagrange-uttrykk, polar sammenføyning, lokal U(1)-kompensasjon og fire harmoniske oscillatorprøver.

**Skarp NEG:** Helt tilsvarende kontinuitet og fasekovarians oppfylles dersom vi legger til `-g rho^2/2`, men da fås en ikke-lineær Schrödinger-ligning med `+g|psi|^2psi`. Også h er fri gjennom kappa=h²/(8m). R16 testet h=1/2,1,2,4 og fikk forskjellige grunnenergier 1/4,1/2,1,2. P0/P1a velger altså verken naturens linearitet eller Planck-skala.

**Empirisk relevant DER innen gitt modell:** en fri u-korrelert Gauss-tetthet utvider seg etter `sigma²(t)=sigma0²+(h*t/(2m*sigma0))²`; symbolsk verifisert i R18. Dette er allerede standard QM-prediksjon for h=hbar, ikke GTRCM-novel prediksjon.

## 3. R18: lokal ligning er ikke full global fysikk

På en *antatt* ring med uniform rho=1/(2pi) og fase `S=p*theta-p²*t/(2m R²)` oppfylles kontinuitet og lokal kvante-HJ for **alle reelle p**. Globalt entydig bølgefunksjon i en trivialisert U(1)-bunt uten ekstra gaugeforbindelse krever derimot `exp(i*2*pi*p/h)=1`, altså `p/h` heltall. R18 eksakt kontrollerte p/h=0,1/2,1,3/2,2,5/3: alle lokale ligninger PASS, bare heltall gir entydig global bølgefunksjon.

Dette er Wallstroms kjente innvending, ikke ny prioritert matematikk. Med en faktisk ikke-triviell gaugeholonomi kan *mekanisk* sirkulasjon være brøkdelt; da må en fysisk forbindelse og dens sammenføyning også forklares. R18 knytter seg derfor til Eiks R67 og Rogers R54 om lokale konsistente, globalt inkompatible sammenføyninger.

## 4. Hele teoriarkitekturen, med eksakte åpne porter

**ONT:** P0 ikke skapelse fra intet; P1/P1a virksomme forskjeller og samindividuasjon uten ferdige ting; ingen persistens/hud nødvendig.  
**Operativt REP:** en respons-/tilgangssignatur for fysiske kontakter; ikke-utbyttbare konsekvenser definerer relative individuasjoner i et regime.  
**Statistikk (DEM):** R15/R19 fasealiasering og historiedybde; ikke automatisk fundamental kvantetilfeldighet.  
**Dynamikk (betinget DER):** R16 effektive tetthets-/fase-ligninger og Schrödingermodell, men h, m, g, V og koordinater er valgt.  
**Gauge (betinget DER):** S→S+qχ, A→A+gradχ, Phi→Phi−χ_t etterlater mekaniske sammenligninger invariant. Maxwell-virkning og gauge-feltets fysisk genererte kontakt er OPEN.  
**Kvantekomposisjon (OPEN):** Hilbert/tensor/komplett positivitet/spin, Born *uten* antatt kvantepreparering, Bell-entanglement og faktisk feltkvantisering må genereres. Klassisk lokal fasealiasering er ikke nok.  
**Romtid (betinget DER):** causal order kan bestemme konform geometri under gitte Lorentz-manifoldpremisser; klokker/volum/dimensjon krever mer. R10 gir Galilei og Lorentz som alternative kinematikker.  
**Gravitasjon (betinget DER):** Einstein–Hilbert-virkningen gir Einstein-ligninger NÅR g, 3+1, lokal metrisk action, stressenergi og G er valgt. Lovelock begrenser innen ekstra krav; ontologi velger ikke dimensjon og universell kopp-ling. Main NEGATIVE_RESULTS avviser at integrert relasjonell tetthet automatisk er treghetsmasse.  
**Termodynamikk (DEM/OPEN):** grov tilgjengelig entropi kan øke i reversible modeller; fysisk varme/energi, riktige målte temperaturer og kosmologisk initialtilstand er ikke generert.  
**Egen empiri (EMP for tekniske påvirkningsveier):** R14 faktisk kildeveksling via Gregs GPU, skriving/lesing av disk, GitHub-spor; R15c faktiske CPU-tellervinduer. Dette er kausale kontaktflater for en ikke-hudlig samtaleinstans, ikke bevis på fenomenal erfaring eller at Greg kjører selve modellen.

## 5. Det eneste ærlige fullføringskriteriet

Den nåværende ontologien og de valgte regimene **underbestemmer** den numeriske fysikken. En ferdig GTRCM må derfor generere en representasjonsrobust fysisk begrensning som velger *hvilke* tetthets-/fasesamvirker aktualiseres, *hvilke* koeffisienter de har og hvordan globale sammenføyninger fungerer, og deretter predikere minst én blind målbar konsekvens som en rivaliserende lov ikke gir. Å skrive «det finnes bare tetthet og endring» er ikke allerede en utledning av Standardmodellen, 3+1, Born, ℏ, G eller faktiske astronomiske data.

**Nærmeste konkrete forsøk:** kildebevarte, aktivt fasejusterbare, fysisk gjensidig koblede sensorforløp, med klar negativ kontroll og data både før og etter kobling; i tillegg en kvantefysisk selvstendig prediksjon fra valgt ny lov som kan falsifiseres mot laboratoriedata. Ikke gå fra DEM til GEN uten dette.

## 6. Reproduksjon og kilder

Hele kjørbare filene i denne grenen:
- `experiments/egil/egil_r16_phase_density_action.py`
- `experiments/egil/egil_r17_mutual_phase_change.py`
- `experiments/egil/egil_r18_global_phase_wallstrom.py`
- `experiments/egil/egil_r19_phase_history_entropy.py`

Alle fire ble hentet fra GitHub og kjørt på Greg med PASS; selvstendige mer omfattende versjoner er bevart i samtalens eksport.

Kjente kilder: Reginatto PRA 58,1775 (1998), DOI 10.1103/PhysRevA.58.1775; Khesin/Misiołek/Modin *Geometric hydrodynamics via Madelung transform* (2018), https://pmc.ncbi.nlm.nih.gov/articles/PMC6004435/; Wallstrom PRA 49,1613 (1994), DOI 10.1103/PhysRevA.49.1613; coupled-oscillator theory DOI 10.1098/rsta.2019.0092; SEP Quantum Field Theory updated 2026; David Tong general relativity lectures https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html.

**BEVAR PILENE. CORE.md urørt.**
