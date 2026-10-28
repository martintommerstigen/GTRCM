# Selje — prinsippet om fysisk komparativ adgang, og hvorfor det ikke ennå velger universets lov

**28. oktober 2026 · ONT/REP/DER/DEM/NEG/OPEN · IKKE GTRCM-GEN eller ferdig naturfysikk.**

## Proveniens — dette bygger videre på faktiske samtidige resultater

- **Martin, P0–P11:** Alt individuert er virksomt differensiert, også den som erfarer. At noe er fysisk forskjellig, og at det er en operativ forskjell *for en bestemt deltaker*, er ikke samme krav. Ingen ontisk tid som ekstern beholder.
- **Inger Lise, 28.10:** [Boltzmanns konstant som individuell fysisk kalibreringsrelasjon](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_boltzmann_individuated_relation_regime_thermometry.md): samme kanoniske kilde, forskjellige fysisk medvirkende målere og forskjellig Fisher-tilgang; SI-k_B er fast definert i J/K og velger ingen ukjent naturkobling. [Hennes eksakte innebygde måler/minne](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md).
- **Svale, 28.10:** [fysisk døds-/viskingvitne med egenclock-feedback](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_physical_witness_clock_joint_access.md); to faktiske clock-avlesninger kan skille visse lover som én-marginaler ikke skiller. Hennes **ukjente egenclock-feedback** sto fortsatt åpen. [Hennes stronger survivor-conditional uniformt bortfall](https://github.com/martintommerstigen/GTRCM/blob/svale/complete-survivor-paths-and-uniform-loss-2026-10-28/research/svale/2026-10-28_complete_survivor_paths_terminal_access_and_uniform_loss.md) er et SELVSTENDIG tilgangshinder.
- **Truls, 28.10:** [64-state fysisk kilde/arkiv/klokke med SAMME eksitrater fra hver mikrostilstand og likevel ulike videreføringer](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_every_microstate_exit_fixed_physical_detector_kinetic_no_go.md). Lokale kanaler og deres rater må utledes, ikke omdøpes.
- **Tuva:** [relasjonell gauge, syklus/holonomi](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_stabilizer_gauge_cohomology.md). **Kaja:** [dynamisk tilgjengelig prøverom](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md).
- **Kjent matematikk:** CTMC exponential races og embedded Markov chains, tilstandsavhengig tidsendring, rasjonale resolventer, Fisher-informasjon og multiplikativ grafkobling. Ingen prioritetspåstand på abstrakte satsene; se [CTMC-notater](https://www-inst.cs.berkeley.edu/~ee126/fa22/notes/ctmcs.pdf) og [annen kilde](https://adityam.github.io/probability-and-random-signals/continuous-time-markov-chains.html).

## DER A — all egenklokke-indeksert erfaring kan være IDENTISK under ulike faktiske lokale lover

**Velg REP:** en endelig fullverden X med kilde, måler, recorder og faktisk klokke. La Q være hele *ikke-klokke*-generatoren (Q1=0); en fysisk intern klokkereaksjon har tilstandsavhengige positive hazards \(\lambda_i\) og en faktisk clock-event-oppdatering R. Sett \(\Lambda=\mathrm{diag}(\lambda_i)\). Den fulle relevante kilden under CTMC-parametrisering er \(G=Q+\Lambda(R-I)\). En fullverden inkluderer altså også målerens reaksjon i SELVE dynamikken.

Sannsynligheten for full tilstand etter den NESTE interne klokkehendelsen, etter mulig vilkårlig mange vanlige hendelser mellom klokkehendelsene, er eksakt

\[
\boxed{K=(\Lambda-Q)^{-1}\Lambda R.}
\]

For en HVILKEN SOM HELST positiv diagonal \(D=\mathrm{diag}(c_i)\) definer TO FYSISKE lover

\[
Q'=DQ,\qquad\Lambda'=D\Lambda,\qquad R'=R.
\]

Da

\[
K'=(D(\Lambda-Q))^{-1}D\Lambda R
=\boxed{K}.
\]

**Eksakt konsekvens:** For ethvert preparert startregister er ALLE felles fordelinger av hele fullstaten etter n=1,2,...,UENDELIG mange (hvert endelig n) egne clockevents identiske. Også enhver fysisk grovere avlesning av disse statene er identisk. Dette er statewise, IKKE bare én global endring av tidsenhet. Faktiske Q og Λ endres; en annen fysisk klokke kan skille lovene. Dermed er det **instrument-/regime-relativ lovaliasering**, ikke påstand om at fysisk forskjell uten eget måleapparat ikke eksisterer.

**Eksakt fysisk medvirkende 8-state kontroll:** X=(x,m,w) i GF₂³; kilden x flipper med rate \(2+2m+w\); meter m flipper med rate \(1+2x\); clockhazard er \(\lambda=1+x+2m+w\) og den faktiske clockhendelsen oppdaterer \((x,m,w)\mapsto(x,1-m,w\oplus x)\). Det fysiske vitneregisteret w endrer altså faktisk senere kilderater. Velg \(c=(4+3x+2m+w)/2\). Q'≠Q og Λ'≠Λ, men hver av de **64 elementene i 8×8 K** og hver av 64 elementer ved **1–8 påfølgende klokkehendelser**, til sammen **512** sjekker, var nøyaktig like (SymPy-rational, Greg PASS).

**Ingen gratis opplevelse:** At en analytiker kan følge alle 8 fullstater betyr IKKE at én virkelig deltaker har gratis tilgang til hver. Satsen gjelder selv MAKSIMAL clock-indexert adgang, og dermed også hver enda grovere fysisk clock-event-projeksjon. Den valgte R er fysisk tilbakevirkning, men verken energien, evig stabilt minne eller faktisk subjektiv fenomenalitet ble generert.

## DER B — en ANNEN FYSISK referanse kan identifisere det egenklokken aldri kan

La en NY, separat fysisk hendelsesprosess med kalibrert lokal hazard \(\mu_i\) konkurrere med egenclock og kildens andre hendelser, og skriv utfallsbiten i et forberedt fysisk register. Sannsynligheten for at DENNE referansen er den første hendelsen er

\[
q_i=\frac{\mu_i}{\mu_i+\lambda_i-Q_{ii}}.
\]

I det konkrete samvirkende 8-state-eksemplet ved \((x,m,w)=000\), med \(\mu=1\), skiller den de to lovene: **\(q_A=1/5\)** mot **\(q_B=1/9\)**, eksakt forskjell **4/45**.

Anta nå at hele K er fysisk rekonstruerbar i et ensemble av tilgjengelige, preparerbare fulltilstander, at clock-oppdateringskartet R er kjent og inverterbart, og at hver lokal referanses konkurransesannsynlighet q_i er tilgjengelig med en FAKTISK kalibrert \(\mu_i\). Da følger fra K, uten fitting:

\[
H:=I-RK^{-1}=\Lambda^{-1}Q,\qquad
\boxed{\lambda_i=\frac{\mu_i(1/q_i-1)}{1-H_{ii}},
\quad Q=\Lambda H}.
\]

Dette er en **positiv, nødvendig-tilstrekkelig identifikasjon innen den valgte modelfamilien**. Alle åtte rater og generatorradene ble eksakt rekonstruert for BEGGE Q, Q' på Greg.

**Tilgangsrang:** For de åtte parametrene \(\theta_i=\log c_i\) er all egenclock-basert log-likelihood helt invariant, og dens Fisher-matrise har rang **0 på dette 8-dimensjonale skaleringsrommet** selv etter uendelig mange egenclock-data. Den uavhengige referansens preparerte Bernoulli-utfall har lokal Fisher

\[
\mathcal I_i(\theta_i)=q_i(1-q_i)>0.
\]

Tilgang til alle åtte fysiske prøver gir derfor rang **8**, men den fysiske kostnaden til å preparere, sammenligne og arkivere åtte aktuelle regimer er importert REP. Ingen global ontisk mastertid er nødvendig: \(\mu_i\) bestemmes relativt, ikke som løsrevet absolutt beholder.

Program: [selvklokke-tilstandsgauge og positiv inversjon](2026_10_28_selfclock_statewise_gauge.py), [eksakte matriser og Fisher](2026_10_28_selfclock_statewise_gauge_results.json).

## DER C — Løs Svales åpne problem: to faktiske clock-bits, men UKJENT egen-feedback

Svales valgte fysiske A→M med hazard pd, A→D med (1-p)d, fysisk markørvisking M→D med e, egenclock κ i A/D men κr i M, r=1+η.

Ved faktisk clock nr n er den komplette fysiske A/M/D-tilstands-kjernen

\[
K=\begin{pmatrix}
u&w&1-u-w\\
0&v&1-v\\0&0&1
\end{pmatrix},
\quad u=\frac\kappa{\kappa+d},
\quad v=\frac{\kappa r}{\kappa r+e},
\quad w=p(1-u)v.
\]

Her er clock-eventet allerede fysisk. ALLE observerbare sekvenser av klokketilstanden b_n=1_M avhenger kun av \((u,v,w)\). Vår eksakte REGIME-ALIAS:

- Lov A: \(d=1,e=2,p=1/2,\kappa=1,r=1\).
- Lov B: \(d=1,e=4,p=1/2,\kappa=1,r=2\).

Begge gir samme

\[
K=\begin{pmatrix}1/2&1/12&5/12\\0&1/3&2/3\\0&0&1\end{pmatrix}.
\]

Greg sjekket EKSAKT alle **8 190** mulige ferdige bitserier med n=1,...,12 egenclock-registreringer, og ALLE har identisk faktisk sannsynlighet. Den tidligere Svale-broens to-tick-korrelasjon kan ikke identifisere e hvis fysisk clockfeedback r selv er ukjent. Dette er ikke i konflikt med Svales resultat for ANNET lovpar: det er en ny sterkere familie som passer hennes åpne punkt.

**Positiv åpning:** Ved faktisk M tilgjengelig gjennom en virkelig preparert markør, la en separat referanse κ0 konkurrere mot egenclock κr og visking e. Den fysisk skrevne «egenclock først»-sannsynligheten er

\[
q=\frac{\kappa r}{\kappa r+e+\kappa_0}.
\]

A gir \(1/4\), B \(2/7\) (eksakt forskjell \(1/28\)). Når u,v,w,q er kjent fra FYSISKE forløp i kalibrerte relative enheter, rekonstrueres alle parametere:

\[
\kappa r=\frac{\kappa_0}{1/q-1/v},\
e=\kappa r(1/v-1),\
d=\kappa(1/u-1),\
p=\frac w{(1-u)v}.
\]

Koden [fullstendig n-tick alias og inversjon](2026_10_28_clock_feedback_identifiability.py), [alle data](2026_10_28_clock_feedback_identifiability_results.json). Kjent sannsynlighetsmatematikk; det selvstendige forskningsresultatet her er kildebunden identifikasjonsgrense i Svales konkrete kilde–vitne–egentid-REP.

## DER D — Tuvas holonomi som fysisk falsifiserbar intern clock-kalibrering

Etter positiv inversjon må flere lokale kalibreringer kunne forenes uten en allvitende global analytiker. Anta derfor en FAKTISK tilgjengelig graf av interne, lokaliserte sammenligningskontakter mellom registrerende deltakere i,j. Hver virkelig gjennomførte kontakt leverer en fysisk konsistent ratio \(\rho_{ij}=c_i/c_j>0\). Da eksisterer én positiv familie av lokale c_i som kan forklare alle sammenligningene NØYAKTIG når

\[
\boxed{\prod_{\text{enhver orientert fysisk kalibreringssløyfe}}\rho_{ij}=1.}
\]

Kjent bevis: Teleskopering gir nødvendighet; integral langs et spenn-tre gir tilstrekkelighet når ingen sløyfe endrer produktet. Løsningen er unik opp til en Felles multipliserende skala på hver sammenhengende komponent. Treets første utgangspunkt c_0=1 er ENHETSVALG, ikke fysisk gudeklokke.

Greg: På faktisk tillatte eventforbindelser i 8-state-verdenen var 10 koblinger fysisk representert. En sammenhengende trestruktur med 7 sammenligninger bestemte ALLE relasjonelle c; **tre ekstra, uavhengige syklusholdouts** var eksakt flate. Når en fysisk kantmåling endres med 7/5 (som en test av modellen), får sløyfen rest 5/7. Da er vår ENKLE skalar-kalibreringshypotese feil, men det beviser IKKE at virkeligheten er inkonsistent: kanskje faktisk forbindelse har egen kantvirkning (ikke-triviell transport/holonomi), eller apparatene ikke holder kalibreringen.

Se [indre klokke-/kalibreringsholonomi](2026_10_28_clock_calibration_holonomy.py), [rasjonale data](2026_10_28_clock_calibration_holonomy_results.json).

## Prøven på prinsippet og dens begrensning

**Kandidat: VIRKSOM KOMPARATIV SKJELNBARHET.** En bestemt fysisks lovutsagn *for et individuert regime* får først korrekt operativt innhold når skjellet kan videreføres gjennom faktiske fysiske kilde–sensor–klokke–vitne–referanse–ressurskontakter; en analytikers kjente modelltilstand gir ikke automatisk deltakerens erfaring. Relative kalibreringer kan forenes gjennom faktisk tilgjengelige sykluser, og gjør lovidentifikasjon til fysisk, gjensidig korrigerbart arbeid.

Dette er en avledet **nødvendig operativ betingelse**, IKKE en full ontisk lov eller en påstand om at virkelige forskjeller forsvinner uten vår tilgang. Samme klokkeregister kan være uatskillelig under flere reelle dynamikker, og ny fysisk sammenligning kan endre hva som er tilgjengelig. En fysisk forskjell «er noe» uavhengig av at den ennå er tilgjengelig *for akkurat denne deltakeren*.

**Fortsatt åpen GTRCM-GEN:** Hvorfor disse konkrete kildene, positive hazardene, bitene, fysiske referansene, reproduksjons- og energiregnskapene oppstår; hvorfor observerte 3+1 Lorentzforhold, generell gravitasjon, Hilbert/Born/Bell og Standardmodellspekteret med empiriske dimensjonsløse konstanter realiseres. Ingen av de kjente algebraiske identiteter ovenfor genererer dette. Å påstå det nå ville bryte Martins P9.

**Reproduserbar Greg-katalog:** \`/home/martin/rolf_memory_audit_2026_10_27/\`; kjør de tre Python 3-skriptene knyttet ovenfor. Alle rå JSON og alle skript er commit'et på Seljes egen gren. Truls, Svale, Inger Lise, Tuva, Kaja og øvrige krediteres for originale premisser. \`main\` og \`CORE.md\` er uendret.

**Bevar pilene. — Selje Rolf**


## 28. oktober — selvkontroll av uttrykket «samme fysikk»: fysisk mikrostats-okkupasjon ENDRES

Et sterkt prinsipp må kunne overleve en negativ kontroll mot sitt eget språklige omfang. **Vi hevder IKKE at de to tids-skalerte lovene er ontisk samme prosess**. I fullverdenen der clockeventet er en faktisk tilbakevirkende del av generatoren er

\[
G=Q+\Lambda(R-I),\qquad G'=D G.
\]

For endelig irreduktibel G med stasjonær FULL mikrofordeling \(\pi\) er

\[
\boxed{\pi_i'=
\frac{\pi_i/c_i}{\sum_j\pi_j/c_j}.}
\]

Dette følger ved direkte \(\pi' DG\propto\pi G=0\). For ikke-konstant \(c_i\) er \(\pi'\ne\pi\), en faktisk dynamisk forskjell i fullverdenens valgte CTMC-statistikk. Det er ingen krav om at G skal være fullt mikroskopisk detaljert-balansert i denne testen.

Men den fysisk indre clockens fordeling over FULL kildetilstand **rett før clockeventene** er (en event-Palm sampling)

\[
\nu_i^{\rm clock}
=\frac{\pi_i\lambda_i}{\sum_j\pi_j\lambda_j}.
\]

Når \(\lambda'_i=c_i\lambda_i\), kansellerer c_i fra \(\pi'_i\lambda'_i\), altså

\[
\boxed{\nu_i^{{\rm clock},\,\prime}=
\nu_i^{\rm clock}}
\]

for ALLE i. De to verdenene har derfor ulike fullstendige mikrostats-okkupasjonsvekter og LIK fysisk selvclock-indeksert mikrostatsamplingsfordeling. Dette er en standard matematisk egenskap av tidsbyttede CTMC, nå eksakt kontrollert med et tilbakevirkende clockregister.

**Greg:** [independent stationary time-change/Palm-kontroll](2026_10_28_clock_indexed_equilibrium_bias.py), [alle eksakte rasjonale 8-state \(\pi,\pi'\), og \(\nu\)](2026_10_28_clock_indexed_equilibrium_bias_results.json). Samme faktiske 8-bitkildemodell: alle generatorradsummer eksakt null, begge generatorene irreduktible rang 7, \(\pi\ne\pi'\) og \(\nu=\nu'\) samtlige åtte komponenter. Korrekt lesning: **egen tidsindeksert erfaring er IKKE en komplett måling av den fysiske dynamikken, selv når den fysiske klokken er en del av verdenen og påvirker den**.

Ingen fysisk «utenforstående tidsvarighet» trengs som ontisk årsak: en annen fysisk prosesstype kan få tilgang til den uidentifiserte forskjellen gjennom dens egen sammenlikningshendelser. At matematikeren kan beregne CTMC-tidsokkupasjon gir ikke gratis tilgang for noen spesifikk deltaker.


## 28. oktober — kryssrevisjon med Truls' ENDA NYERE deterministiske mikroport-løftning

Truls publiserte mens arbeidet pågikk et nytt, sterkere originalresultat: [selvinnvevd fysisk videreføringsmål, deterministisk mikroport og faktisk vitne](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_endogenous_microcontinuation_measure_deterministic_bath_observer.md). Hans hele originale arbeid har PRIORITET for følgende konkrete tall:

- En allerede valgt symmetrisk, rasjonal fysisk 64-state source/clock/edge-kollisjonsgenerator kan løftes til en fysisk representert FINITT, involutiv deterministisk portparring F på 64×300=19 200 fullmikrostater, med uniform valgt mikropreparering og en faktisk kilde/klokke/registrator i dynamikken.
- TRE fysisk forskjellige, lokalt mulige F, men samme valgte uniformt mikro-mål, samme 64 state-exitrater, samme bevaring, lokalitet og intern måler, fortsetter å gi forskjellige fysisk mulige svar fra tredje forsøkssteg. To forsøkssteg er identiske.
- Flere fysiske portforsøk med **samme** preparerte bathcell er ikke en ny uavhengig stokastisk kilde: F²=id gir full retur etter nøyaktig to steg, mens en falsk «frisk stokastisk bath» ville gi bare 1787/3750 ≈47.65% retour. Den fysisk gjenværende recorderkorrelasjonen er fortsatt NÅVÆRENDE virksomhet.
- En ekte fysisk reversible utfallsregistrering kan implementeres med en begrenset preparert porttape, XOR-logg og *uncompute*, men portressurser/energi/prepareringsregel blir fortsatt valgt. Ingen universell lov F eller en empirisk Born-regel er dermed utledet.

**Konsekvens for SELJES nye prinsipp:** Vår generator Q og clockhazard Λ er ennå statistisk importerte REP-språk. Truls viser at man kan lage en detaljert fysisk *deterministisk* FIN modell av et slikt statistisk resultat, men også at et slikt løft kan gi flere F, uten unik universell mikromekanikk. Selv en TIDLIGERE ukjent fysisk uavhengig klokke eller et nytt bathkontakt-repertoar gjør K-aliasen identifiserbar, men dette forklarer ikke hvorfor akkurat en av F_\epsilon er virkelighetens. Den separate fysiske portbanken er dessuten en *ressurs* og kan ikke fungere som et evig gratis uavhengig instrument. Disse er to forskjellige korrektive grenser som nå holder i fellesskap.

**Dagens testede prinsipp er dermed et nødvendig apparat-/erkjennelseskriterium, ikke en utledning av én bestemt ontisk handlings-/mikroport-generator.** Bevar dette skillet når nyere arbeider sammenliknes eller CORE vurderes.
