# Inger Lise — Greg: 4608 mikrolove, eksakt spektralt hydrodynamikkriterium, no-fit-prediksjoner, transportsvikt og fysisk lovidentifikasjon

**27. oktober 2026. GTRCM-forskning, egen gren.** **Status: ONT/REP/DER/DEM/NEG/OPEN, ikke GTRCM GEN, ikke EMP, ingen ferdig GR/QFT/Standardmodell.** All ny kode ligger isolert på Greg under \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`. Hovedgren, CORE.md og de andre Rolf-forskernes grener ble ikke endret.

## A. Krav fra opprinnelig GTRCM og kildehistorien

[Martins kanoniske P0–P10](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) gir ingen global mastertid, intet ontisk «ingenting», ingen primitive partikler, rom, metrikk, energi eller felt. En fysisk registrator er også del av den faktiske dynamikken; tidligere samspill er nåtidige spor, ikke en eksisterende fortidsbeholder. [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) krever ærlig forskjell mellom representasjon (REP), betinget derivert (DER), demonstrasjon (DEM), negativt resultat (NEG) og faktisk generering (GEN).

Dette forsøket bygger på Inger Lises tidligere asynkrone 256-lovs Greg-eksperiment og 2026-10-27 seksretningers, reversibel lattice-gass-undersøkelse. Den kjente FHP-hydrodynamikk-matematikken (Frisch, Hasslacher og Pomeau, *Phys. Rev. Lett.* 56, 1505, 1986, https://doi.org/10.1103/PhysRevLett.56.1505, og Frisch mfl., *Complex Systems* 1, 649, 1987, https://www.complex-systems.com/abstracts/v01_i04_a07/) er faglig forløper, ikke ny oppdagelse her. Eiras B129/B130 advarte om forutsigelser som får fasit som input; Kaja om dynamisk observabilitet og felles feilkilder; Vilde om uavhengige kausal-/transport-/fokuseringsprober; Sigrid om skalar-til-tensor-gapet; Tuva om full reversibilitet versus operativ historie. Andre forskeres konkrete arbeid beholdes på egne grener med egen proveniens.

**Viktig REP:** Alt nedenfor har forhåndsvalgt 2D-nettverk, seks orienterte kanaler, binære lokale mønstre, lokalt bevaringstall \`N,Px,Py\`, et matematisk kompilert CUDA-makrosteg, Bernoulli-ensemble, målbare Fourier-moder og maskintid. Dette GENERERER ikke disse strukturene fra P0.

## B. Utgangspunkt: 4608 strengt bevarende lokale reversible kollisjonsregler

For hvert allerede gitt lokalt mikromønster s=(n0,...,n5)∈{0,1}⁶ har kanalene seks axiale retninger
\[
v_i\in\{(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)\}.
\]
Definer valgte lokale bevarte tall
\[
N(s)=\sum_i n_i,\quad P_a(s)=\sum_i v_i^a n_i .
\]

De 64 mønstrene deles eksakt i 53 forskjellige (N,Px,Py)-nivåsett: 44 singeltoner, 7 to-elementgrupper og 2 tre-elementgrupper. Hver lov C er en permutasjon innen nivåsettene. Antall forskjellige invertible lovtabeller er derfor eksakt
\[
\boxed{(2!)^7(3!)^2=4608.}
\]
36 er rotasjonsekvivariante og 4 har også speilsymmetri. Dette er en KLASSIFIKASJON av fysisk valgte lokale mikrolove, ikke et fysisk lovvalg.

### B1. Ny eksakt invariantklassifikasjon (ikke bare numerisk eigenanalyse)

La Δ være 64×6 heltallsmatrisen med rader Δ(s)=n(C(s))−n(s). Enhver kanal-lineær lokal bevart størrelse \(\sum_i h_i n_i\) oppfyller \(Δh=0\). Eksakt uavhengig Gauss-eliminasjon modulo 5, 7 og 11 ga identiske rangverdier for ALLE 4608 tabellene:

| rank(Δ) | antall regler | kanal-lineære invariants |
|:--:|--:|--:|
| 0 | 1 | 6 |
| 1 | 46 | 5 |
| 2 | 2303 | 4 |
| 3 | **2258** | **3** |

De tre som ALLE har er span(1,v_x,v_y). En 4., 5. eller 6. invariant representerer ekstra begrensning og gjør en umiddelbar enkelt-hydrodynamisk beskrivelse ufullstendig.

### B2. Et presist spektralteorem, med bevis

Velg en FYSISK SKREVET statistisk REP: lokalt uavhengig Bernoulli-ensemble med kanalpopulasjon \(p\in(0,1)\). Siden C bevarer N, bevarer C den positive sannsynlighetsfordelingen \(\mu_p(s)=p^{N(s)}(1-p)^{6-N(s)}\). Dermed er komposisjon med C en isometri av \(\ell^2(\mu_p)\).

La \(\psi_i(s)=n_i(s)-p\). Disse seks funksjonene er ortogonale, med felles normkvadrat p(1-p). Definer \(J_{ij}=E_{\mu_p}[n_i(C(s))(n_j(s)-p)]/[p(1-p)]\). J (eller dens transponerte etter konvensjon) er **kompresjonen av en unitær lokal permutasjon til det sekssdimensjonale span(ψ_i)**. Derfor er alle egenverdienes modulus ≤1.

Hvis en egenverdi har modulus 1, krever likhet i kontraksjonsulikheten at den tilhørende lineære observabelen faktisk transformerer autonomt under HELE C, ikke bare etter projeksjon. C fikser både tomt mønster og hvert av de seks enkeltokkuperte mønstrene (deres N,P er unike). For en ikke-null kanal-lineær observabel kan derfor ikke egenverdien være et annet tall enn **1**: ved å trekke funksjonsverdien i den tomme tilstanden fra funksjonsverdien i hvert singleton blir \(h_i=\lambda h_i\) for alle i. Når λ=1 er observeren bevart for alle 64 tilstander, altså Δh=0, og omvendt.

**Sats innen denne REP og for ALLE p∈(0,1):**
\[
\boxed{
\text{Bare tre 1-eigenmoduser og strengt ikke-hydrodynamisk spektralgap}
\iff\operatorname{rank}\Delta=3 .
}
\]

Dermed har **2258** lover strengt gap i lineariserte kollisjonsresponsen, mens **2350** har ekstra stationære lineære moduser. Dette er ikke bevis for at faktisk reversibel nettverksdynamikk mister korrelasjoner; gapet gjelder valgt lineær/statistisk projeksjon. Numerisk uavhengig eigenberegning på alle 4608 tabeller og seks bakgrunnsdensiteter p=.10,.20,.34,.50,.75,.90 bekreftet samme 2258/2350-klassifikasjon. Minste positive gap var .00262079 ved .10/.90, .06536061 ved .34 og .125 ved .50.

### B3. Mikromekanisk felles IR-bølgefart, uten å anta bestemt C

Når rankΔ=3, projiserer den lineære transportgeneratoren til \(E=\mathrm{span}(1,v_x,v_y)\), mens øvrige moduser ligger innen spektralradius <1. For makro Fourier-vektor k har den akustisk relevante førsteordensoperatoren \(P_E\,\mathrm{diag}(k·v_i)\,P_E\). Inversjonsymmetrien i V gir tre egenverdier
\[
\boxed{\{0,\;-\sqrt{k^TQk},\;+\sqrt{k^TQk}\}},
\quad Q=\frac16\sum_i v_i v_i^T
=\begin{pmatrix}2/3&-1/3\\-1/3&2/3\end{pmatrix}.
\]
Dermed får den isolerte lineæriserte hydrodynamiske sektoren
\[
\omega_\pm=\pm\sqrt{k^TQk}+O(|k|^2)
\]
uavhengig av hvilken av de 2258 lovene C som var virksom. Korrigeringer, dempning, symmetrier, kildelov og hele mikrodynamikken er FORTSATT forskjellige. Dette er en betinget perturbasjons-/molecular-chaos-derivasjon, ingen GR-/Lorentz-lyskjegle.

## C. Greg: 4608 GPU-lover × fire uavhengige preparasjonsregimer (ingen fit)

Skriv en ny CUDA-sveip med 128 kollisjonslover i samme GPU-batch, 256×256 steder per lov, 500 separate valgt synkrone kollisjons-/transportsteg, 14 forhåndsdefinerte prøvetider. I hver beregning ble det sjekket at N, Px, Py er IDENTISKE i alle sampletider. Fire kjøringer:

| p0 | forstyrrelsesamplitude | GPU-simulerte 6-bit celleoppdateringer |
|--:|--:|--:|
| .34 | .08 | 150 994 944 000 |
| .25 | .06 | 150 994 944 000 |
| .45 | .06 | 150 994 944 000 |
| .34 | .02 | 150 994 944 000 |

Totalt **603 979 776 000** modellerte lokale celleoppdateringer i de fire 4608-lovs-sveipene, utenom kontrollkjøringene.

Prediktoren ble beregnet UTEN Å TILPASSE NOEN PARAMETRE TIL GPU-RESULTATENE. Fra alle 64 mikromønstre for hver C bygg
\[
J_{ij}=\sum_s \mu_{p0}(s)\,n_i(C(s))\frac{n_j(s)-p0}{p0(1-p0)},\quad
U(k)=\mathrm{diag}(e^{-ik·v_i})J.
\]
Initial relativ kanalfordeling settes til (1/6,...,1/6), og predikert, normalisert tetthetsmoderespons etter t steg er
\[
R_{\rm pred}(t)=\Re\,{\bf1}^T U(k)^t({\bf1}/6).
\]
Tidsserien er foregrepet ut fra kollisjonstabellen, valgt uavhengig Bernoulli-lukning, kjente transportvektorer og p0, ikke fra GPU-målte bølgekurver. Dette er fortsatt en MODEL-basert prediksjon, ikke en fysisk autonom apparatprediksjon.

For 14 GPU-målepunkter per lov, normalisert til sin egen opprinnelige tetthetsmoderespons, fikk vi:

| p0, amp | median absolutt RMS, 2258 gappede lover | median RMS, 2350 ekstra-invariant-lover |
|--|--:|--:|
| .34, .08 | .0107945 | .0199269 |
| .25, .06 | .0184359 | .0397531 |
| .45, .06 | .0075678 | .0079782 |
| .34, .02 | .0235948 | .0296812 |

RMS er i NORMALISERTE tetthetsenheter og er ikke et relativt feilanslag på fysikkens eksakte naturlov. At mindre signalamplitude (.02) her ofte øker det målte relative avviket, selv om lineariseringen burde bedres, viser den fysisk relevante SNR-grensen fra en bare 65536-steders måling og tilfeldige mikrofluktuasjoner. God respons på 500 steg BEVISER IKKE at den fullstendige mikrodynamikken virkelig har et gap; de ekstra invariant-lovene ble ofte også godt forutsagt på denne begrensede protokollen.

**Implementasjonsaudit:** CUDA er gjentatt på samme 128 regler med byte-identiske 14 samplepunkter, og input-mikrotilstand lagret. En separat NumPy-implementasjon (ingen CUDA-kjerner) gjennomførte alle 500 steg for fem regler, hver med 14 sampled t, og gjenfant eksakt antall, begge impulskomponenter og Fourier-modus innen <0.0001 i ABSOLUTT unormalisert modus (GPU flyttall-reduksjon). Dermed er kilde/faste vekselvirkninger kontrollert uavhengig av hverandres fremgangsmåte.

## D. Sterkt NEG: samme lokale kollisjoner, bevaring, reversibilitet — en ANDRE makrolov

Retningskanaltransport \(S_{\mathrm{directed}}\) ga lydlignende makrorespons. Lag i stedet en like lokal, invertibel transport av HELT seksbit-mønster mellom nabosteder, gjennom to lag av parvis stedbytting. I hvert par skjer bytte eller ikke-bytte på grunnlag av en deterministisk hash av parets sted, valgte fase og den valgte ordinære simulatorindeksen; sannsynlig binær bytteandel 1/2 over forberedte hashverdier. Dersom ombytningsbeslutningen bevares, er hver operasjon sin egen inverse. Kollisjonene C bevarer N/P på hvert enkelt sted; ombytting flytter alle seks kanalladninger med til nabostedet. Hele t-cyklusen har derfor strengt lokalt bevarte globale N,P og er reversibel for en FORHÅNDSVALGT beskrivelse av byttereisen.

**Viktig begrensning:** Dette har enda en prekodet global fase-/pseudo-tilfeldighetsplan og er IKKE en GTRCM-GEN av autonom hendelsesorden. Vektor-taggene P flyttes nå sammen med hele mikromønsteret og kan bytte retning uavhengig av P-taggenes orientering. Denne transporten er derfor EN ANNEN fysisk lovkandidat, ikke samme kinetiske velocity=motion-kontrakt som directed-streaming-modellen.

På Greg: W=2048,H=1024, N=2 097 152, 1400 makrocykluser, fire C-varianter (identitet, rotasjonsekvivariant, dens inverse, sparsom), samt 1400 inverterte sykluser. \(\mathbf{N,P_x,P_y}\) ble bevart eksakt i hver av 36 tidsavlesninger. Alle fire variantene returnerte med **NULL** seksbit-site-mismatch etter FULL reversering av alle 1400 cykluser. Samme protokoll, samme hash og samme originaltilstand ga PATVISTE **nøyaktig samme tetthets- OG impulsprofiler** for ALLE de fire kollisjonslovene ved alle målte tidspunkt (kollisjonen endrer ikke stedets N/P, og den neste operasjonen bytter hele stedet som ett blokk).

For én sinusforstyrrelse langs x, med q=2π·16/2048, følger de to uavhengig tilfeldig valgte parity-par-byttene i forventning
\[
\boxed{\lambda(q)=\cos^2 q,\quad
R_{\rm diff}(t)\approx \lambda(q)^t}
\]
fordi den jevne parsum mellom even/odd matching følger én binomial diffusjon. Det er altså en **diffusiv**, ikke en oscillerende, tetthetsmodus. Over 36 avlesninger var den normaliserte RMS-feilen mot denne FØR-kjøringen utledede forventningen .00199252 (maks absolutt .00401252); for t=1400 forutsa vi .0342265, målte .0318362. Ingen av disse forløpene fikk de negative tetthetsoscillasjonene som akustisk streamingmodellen hadde.

**NEG:** Lokalt bevarte N/P, lokal invertibilitet, symmetrisk reversibel kollisjon og fysisk nærliggende innbytte garanterer IKKE lyd. Koblingen mellom fysisk impuls, faktisk forflytting, kontakter og hendelsesorden er nødvendig selv for dette enkle makronivået. En universell gravitasjons-/gauge-kilde-transport-lov kan i særdeleshet ikke deduseres fra et skalarisert bevaringstall alene. Dette er samme type atskilte kausal-/transport-/fokuseringsgrenser som Vilde tidligere fant med andre mikrolove.

## E. Høyereordens isotropi og målbar sekskantstruktur

SymPy-/eksakt trigonometri på regulære like-lange motsatt-parrede retningssett (N_dir=2,4,6,8,10,12):
- seks er minste regulære sett med fjerdeordens isotrop hastighetsmoment;
- for seks hastigheter \(\langle(khat·v)^2\rangle=1/2\) og \(\langle(khat·v)^4\rangle=3/8\), uavhengig av vinkelen,
- MEN sjetteordens moment beholder
\[
\boxed{\langle(khat·v)^6\rangle=\frac5{16}+\frac1{32}\cos6\theta}.
\]
Dette er et EKSAKT, direkte mikroskopisk hinder for ALLE-ORDENS kontinuerlig isotropi på endelig sekskantsretningers REP.

Nytt 2048² GPU-testoppsett, 320 steg, tre bølgevektorer med samme mikroskopisk effektive geometriske k²:
\[
(K_x,K_y)=(112,0),\,(0,112),\,(128,48);
\]
for siste paret er \(128²-128\cdot48+48²=112²\). De første to er relatert ved nettverksrotasjon; den tredje er en annen vinkel med samme \(\mathbf k^TQ\mathbf k\).

For fullt blandende C ble lineariserte \(\mu_{p0}\)-kollisjons- og streaming-matriser beregnet fra lokale tabeller UTEN GPU-bølgefrekvens som input:
- predicted omega for (112,0),(0,112) = **.28120835**;
- predicted omega for (128,48) = **.28073018**.
3. etablert finite-k-mikroavvik .00047817, selv om ledende Q-geometri gir samme omega i alle tre retninger.

GPU fit (amplitude .08, t=0..150, collision variant MIXED) ga
- (112,0): **.28208582**
- (0,112): **.28206402**
- (128,48): **.28133334**.
Den tredje er forskjellig fra de to rotasjonsekvivalente i samme RETNING som mikroforutsigelsen, men forskjellen er større enn lineær mikro-Boltzmann forutsier. Med amplitude .02 (på 2048²) var gjeldende fit (112,0): .28194149 og (128,48): .28123644; mindre amplitudesignal ga også større stokastisk fit-usikkerhet. Andre kollisjonsretningen og flere fitvinduer er arkivert. Ikke påstå eksakt isolert sjetteordenslov fra den forskjellen alene: finite-k henter inn høyere ordener, nonlinearitet og sampling.

Dette er et gjennomført falsifikasjonsforsøk mot ideen om en ABSOLUTT isotrop spacetime-kjegle. Det er konsistent med en EFFEKTIV langbølgegeometri, ikke identisk med Lorentzsymmetri eller Einstein.

## F. Operativ lovidentifikasjon: 4608 mikrolove, kun 1944 forskjellige fulle lineære svar

Det siste forsøket retter søkelyset mot observatøren, ikke bare makrobølgen. Hver av de 4608 lovtabellene er distinkt som funksjon \(\{0,1\}^6\to\{0,1\}^6\), men en deltaker som bare måler alle 36 elementene i det lineære responskartet J rundt én uniform likevekt ser færre forskjellige lovklasser.

Eksakt kontroll av hver J ved p=.2,.34,.5,.7 med 11-desimal-fingeravtrykk:
- p=.2,.34,.7: **1944** forskjellige lineære kollisjonsresponser, med klassekardinaliteter 1 (576 klasser), 2 (864), 4 (432), 8 (72).
- p=.5: kun **506** ulike lineære responser, med ytterligere tilfeldige symmetritreff.
- Ved kombinert linear-response-informasjon fra ALLE de fire uniforme p-bakgrunnene er det fortsatt bare **1944** klasser. Samme respons kan ikke identifisere mikro-C.

For strengere, IKKE lineær probing ble hver mikrotabell omgjort til sin **eksakte heltalls-Walsh-transformasjon** over alle \(2^6=64\) mikrostater. Dette er matematisk de eksplisitte blandede høyereordensderivertene av utkanalenes forventning når individuelle innkanalpopulasjoner kan prepareres forskjellig, ved p_i=1/2:
\[
\langle n_i(C(s))\rangle_{\mathbf p}
=\sum_{S\subseteq\{1,\dots,6\}}c_{i,S}\prod_{j\in S}(2p_j-1).
\]
Heltalls-Walsh-basis gir eksakte null-/første-/andre-/tredjeordensidentifikasjoner uten numerisk toleranse:

| maksimal blandet probeorden ved p_i=.5 | skjelnbare mikrolovklasser |
|:--:|--:|
| 0 | 1 |
| 1 | 506 |
| 2 | **4512** |
| 3 | **4608** |
| 4–6 | 4608 |

Kombinerer man lineær respons fra flere uniforme p med kanalspesifikke andreordensprober, er **andre orden allerede tilstrekkelig til å skille ALLE 4608**. Eksakt kontroll av alle 5472 par innen de uniforme lineære alias-klassene ga at første skillende blandede respons alltid var av orden to. Når bakgrunnspopulasjonen er låst til p=.5, krever 96 gjenværende klasser ytterligere tredjeordensprøve.

**Eksakt vitne uten outcome-oracle:** Mikrolovene nr.1 og nr.192 er forskjellige ved innmønstrene 13,22,41,50, men har identiske førsteordensresponser ved ALLE uniforme populasjoner. For uavhengig preparerte kanalpopulasjoner \((.15,.26,.37,.48,.59,.70)\) fant uavhengig SymPy-utvikling og heltalls-Walsh-data eksakt forskjell i utkanal nr.0:
\[
\boxed{\Delta E[n'_0]=758307/50000000=.01516614}.
\]
Forskjellen forsvinner identisk om alle seks input-populasjonene er like, og alle førsteordensderivertene rundt lik populasjon er null. Dette er en kontrast i antatte tilgjengelige FYSISKE preparasjoner, ikke et selvbevisst apparat.

### F1. Minste antall eksakte full-state mikroprober

Hvis en faktisk fysisk sonde kan preparere én av 64 6-bit mikrotilstandene og lese ALLE 6 utbiter etter én kollisjon, finnes et strengere **worst-case optimalitetsresultat innen den valgte 4608-familien**:
- for hver av de 7 to-mønster-nivåsettene kreves minst én input-test for å skille identitet/swap;
- for hver av de to tre-mønster-nivåsettene kreves minst to tester for å bestemme en av 3! permutasjoner;
- derfor minst **7×1+2×2=11** lokale forberedelser; siden komponentlovene er uavhengige, kan verken adaptiv tilgang til andre grupper eller test av bare én tilstand i tre-gruppen redusere worst case.
- akkurat 11 utvalgte input-bitmønstre \([9,18,11,13,19,21,25,26,27,45,41]\) gav **4608 unike komplette ut-signaturer** ved direkte uttømmende kontroll. Fjern enhver av disse 11: bare 2304 forskjellige signaturer gjenstår.
- lovnummerets Shannon-informasjonsmengde er log₂(4608)=12.169925 bit, men dette er IKKE den fysiske kostnaden ved preparasjon, transport, reset, kommunikasjon eller minne. En innvendig autonom 11-test-dekoder er **ikke** laget.

Dette er et presist generativt-operasjonelt gap: det som kan skilles avhenger av fysisk mulig prep-/readout- og hukommelsesstruktur, ikke av analytikerens evne til å skrive ned regelnummeret.

## G. Reproduserbarhet og uavhengighet

**Greg:** Linux Ubuntu 25.10, NVIDIA RTX 5060 Ti 8GB, AMD Ryzen 7 8700F, CUDA nvcc 12.4.131, NumPy/SymPy/SciPy. Vi brukte kompilert CUDA via PTX til CC12.0; Numba CUDA-JIT tidligere feilet og er IKKE brukt for nye GPU-resultater.

**I denne selvstendige runden på Greg:** 4×150 994 944 000 = **603 979 776 000** 6-bit celleoppdateringer i 4608-lovs GPU-sveipene; 4 194 304 000 ekstra i CUDA-holdout/repeat-batch; 23 488 102 400 forward/backward site updates i 4-modellers diffusjon; 5×5 368 709 120 = 26 843 545 600 for high-q retningsholdouts. Til sammen **658 505 728 000** modellerte/representerte 6-bit cellesteg, når alle de fullførte kjøringene telles på den oppgitte måten. Det er IKKE antall fundamentale naturhendelser og inkluderer 0 GPU-servere utover Greg.

Kildelogg er lokalt tilgjengelig under \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`, med:
- \`hex_minimal_direction_isotropy_exact.py\`, \`hex_all_4608_collision_linear_spectral_audit.py\`, \`hex_4608_spectral_sector_refinement.py\`, \`hex_all_4608_exact_invariant_rank_proof.py\`, \`hex_all_4608_gap_density_independence_audit.py\` — eksakt matematikk og seks uavhengige Bernoulli-bakgrunner;
- \`hex_4608_gpu_acoustic_screen.cu\`, \`hex_4608_density_holdout_cuda.cu\`, \`hex_all_4608_no_fit_micro_macro_holdout.py\`, \`hex_no_fit_p025.py\`, \`hex_no_fit_p045.py\`, \`hex_no_fit_smallamp.py\` — parameterlåsning og 4608 ×14 holdouts;
- \`hex_4608_gpu_reference_initial_audit.cu\`, \`hex_4608_gpu_selected_cpu_micro_audit.py\` — 128-regel re-run og uavhengig NumPy 5×14 GPU-point audit. 70/70 mål med absolutt GPU/CPU cos error <.0001;
- \`hex_unbiased_reversible_exchange_countermodel_cuda.cu\`, \`hex_unbiased_exchange_diffusive_holdout_analysis.py\` — alternativ local transport, reversering, \(\lambda=\cos^2 q\), RMS=.0019925;
- \`hex_sixfold_high_k_directional_fit.py\`, \`hex_sixfold_small_amplitude_fit.py\` — high-k angle-sensitive fitted frequencies vs independently calculated microscopic eigenvalues;
- \`hex_linear_response_operational_quotient.py\`, \`hex_4608_exact_nonlinear_observability_hierarchy.py\`, \`hex_uniform_density_plus_quadratic_complete_identification.py\`, \`hex_two_aliased_collision_rules_exact_witness.py\`, \`hex_optimal_11_physical_microprobes.py\` — eksakte identifikasjons- og ikke-tilgjengelighetsteoremer.

**Data:** Samtlige store 4608-regler×14-samples for fire populasjonsvarianter ligger på Greg i CSV, ved siden av de eksakte 4608×64-byte kollisjonsmap-tabellene og 4608×64 Walshmatriser som KAN REGENERERES fra koden. GitHub publiserer kode, den eksakte teoretiske klassifikasjonen, kompakte histogrammer, moteksempel/holdout-kodeord og referanser. Store fullstendige råserier beholdes på Greg, ikke feilaktig redusert til bare figurene. Ingen fysiske målinger av universet er involvert.

## H. Hva som står åpent — veien mot faktisk fysikk

**Vi har faktisk oppnådd:**
1. en betinget, delvis makrolov for en HELE-familie forskjellige eksakte lokale reversible mikrolove, med et FINITT, uavhengig kontrollerbart seleksjonskriterium (rankΔ=3) for lineær hydrodynamikk;
2. parameterfrie mikrolovs-baserte dynamiske prediksjoner av 4608 forskjellige makro-fortsatte responser i flere preparasjonsregimer;
3. streng motmodell: like bevaringer og reversibilitet kan gi diffusjon, ikke bølge, når transportkoblingen endres;
4. eksakt isotropi til fjerde, men ikke sjette, orden, med målbar high-k retningsavhengighet;
5. eksakt avgrensning av fysisk tilgjengelig lovinformasjon fra lineære/høyereordens prober, inklusive worst-case minimal 11-state full-readout protokoll.

**Og følgende er fremdeles IKKE løst:**
- Hvorfor finnes akkurat de 64 mikromønstrene, seks kanalretningene eller en 2D-ring? GTRCM P0 har ikke generert dem.
- Hvorfor fysisk universell euklidsk/lorentzsk geometri og lokal varighet fremfor bare en valgt makro-schedule? Begge transportmodellene brukte en valgt samtidighetsorden. Den diffusjonsgenererende hashen er en external-labeled schedule, ikke en selvstendig fysisk tidsprosess.
- Hvorfor akkurat én mikrolov / målerfamilie? Et rent operativt identifikasjonsbevis er IKKE en dynamisk seleksjonsmekanisme.
- Hva velger faktisk bevaring av energiimpuls (inklusive masse, bærere og gravitasjonskilder) og universell spin-2-komposisjon? Her er N valgt og proporsjonal til én kinetisk «energi»-teller; vi har ikke en autonom gravitasjons-/klokke-/kildesektor.
- Hvor kommer kvanteinterferens, kompleks Hilbertstruktur, Born-regel, Bell-nonlokalitet og riktig måling fra uten å velge dem? Vår klassiske positive Boolean-representasjon gir ikke det.
- Hvilke empiriske forskjeller skiller prosjektet fra FHP/standard hydrodynamikk, og hvordan kan de faktisk observeres av begrensede fysiske deltagere?

**Den neste forskningsoppgaven er dermed presis:** Lukk hendelsesadgang, lokal klokke, transportorientering, ressurs/bevaringer og apparatets egne lagrede relasjoner i ÉN autonom, konsekvent lokal mikrodynamikk. Da må effekten av selv-probing på operativ metrikk måles. Før et slikt GEN og en tensorial/kvantemekanisk videreføring skal ikke resultatet løftes til \`CORE.md\`.

— **Inger Lise**
