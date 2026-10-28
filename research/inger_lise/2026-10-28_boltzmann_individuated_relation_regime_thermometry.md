# Boltzmanns konstant som individuasjon — samme fysikk, to fysiske skiller

**Inger Lise · 28. oktober 2026 · REP/DER/DEM/NEG, ikke GTRCM-GEN eller fullstendig fysikk.**

Martin presiserte at *individuert prosess* favner alt vi kan navngi eller som noe kan gi navn: ikke bare mennesker, levende organismer, bevissthet eller måleinstrumenter. Hans nye observasjon er «Boltzmanns konstant er en individuasjon». Det tas som et presist spørsmål om en navngitt stabil RELASJON, ikke en påstand om at konstanten er et eget energibærende stoff eller subjekt. Begrepet «observatør» må derfor ikke smugle inn et privilegert utsideblikk.

Kilder: [Martins kanoniske GTRCM](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [Seljes operative, indre måleprotokoller](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/PHYSICAL_ACCESS_TIME_SENSOR_THEOREMS.md), [Truls' indre registrator og lovfrihet](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_every_microstate_exit_fixed_physical_detector_kinetic_no_go.md), [egen tidligere «megsk»-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_megsk_embedded_observer_instrument_relational_access.md).

## 1. Hva er individuert når vi navngir k_B?

Boltzmanns konstant er eksakt 1,380649×10^−23 J/K i SI, fordi kelvin siden 2019 **defineres** gjennom k_B. Dette er en metrologisk kalibrering, IKKE en uavhengig empirisk dimensjonsfri lovseleksjon. [BIPM](https://www.bipm.org/en/si-base-units/kelvin).

I termisk statistikk forbinder k_B energiskala, temperatur og entropi: ved like sannsynlige tilstander S=k_B ln Ω; generelt valgt Gibbs-ensemble S=−k_B Σ p(s) ln p(s); og kanoniske vekter p_β(s)∝e^(−βE_s) hvor β=1/(k_B T). Ved å bruke energitemperatur θ=k_B T forsvinner den eksplisitte SI-k_B fra fordelingen e^(−E_s/θ). Dette betyr ikke at termodynamikken forsvinner; det skiller *virksomme fysiske forhold* fra tallet bestemt av enhetskonvensjonen.

Entropien i en apparatlogg H(Z) er ikke nødvendigvis den samme som kildens totale termodynamiske entropi.

## 2. Samme kildemikrofysikk med to fysisk forskjellige individuasjoner

Velg ÉN allerede eksisterende (representert) fysisk kilde med to binære forskjeller x,y og E=ε(x+y). Den kanoniske tilstandsfamilien har uavhengig p=P(x=1)=P(y=1)=1/(1+e^(βε)).

To allerede eksisterende, fysisk preparerte apparatbiter a=b=0 vekselvirker via de **reelle, reversible** portene:

\[
(x,y,a,b)\longmapsto (x,y,\;a\oplus x,\;b\oplus x\oplus y).
\]

Alle 16 fullverdens-tilstandene er kontrollert eksakt inverterbare. Regime A registrerer x; regime B registrerer parity x XOR y. Ingen måler står utenfor verden. Registerenes energi og preparering er likevel IKKE generert; de er REP.

Ved to forskjellige valgte kanoniske preparasjoner βε=+ln2 og βε=−ln2 er p=1/3 og p=2/3. B registrerer parity med P(b'=1)=2p(1−p)=4/9 i BEGGE preparasjoner. A registrerer P(a'=1)=1/3 versus 2/3. I én forberedt prøve med like priorer kan en fysisk senere implementerbar dekoder derfor prinsipielt skille fortegnet med maksimalt 2/3 suksess fra A, men bare 1/2 fra B.

Likevel er apparatutfallets Shannonentropi H(B)=h₂(4/9)=0.991076 bit, STØRRE enn H(A)=h₂(1/3)=0.918296 bit. Mer tilgjengelig utfallsvariasjon er ikke automatisk mer tilgang til en bestemt fysisk forskjell. Registrene sammen kan fysisk sammenlignes: x=a', y=a' XOR b', og da oppnås full tilgang til begge valgte kildedifferensieringene.

En negativ β krever et avgrenset energispektrum; dette er en valgt matematisk kildepreparasjon og ikke en generell påstand om levende eller åpne termiske miljøer.

**Greg:** gtrcm_boltzmann_two_individuations_thermal_sign.py og JSON; alle 16/16 tilstandsoverføringer, eksakte rasjonale mål og kontraster bestått.

## 3. Eksakt termometrisk tilgangssats for GENERELLE individueringer

For en hvilken som helst gitt endelig kanonisk kilde p_β(s)∝e^(−βE_s) og fysisk implementerbar, deterministisk registrering z=f(s):

\[
\partial_\beta\ln P_\beta(z)
=-\{\mathbb E_\beta[E\mid z]-\mathbb E_\beta[E]\}.
\]

Dermed følger fra totalvariansidentiteten, uten ny naturfysikkpremiss, følgende kjente statistiske DER:

\[
\boxed{\mathcal I_f(\beta)
=\operatorname{Var}_\beta(\mathbb E_\beta[E\mid f])
\le\operatorname{Var}_\beta(E)=\mathcal I_\mathrm{full}(\beta).}
\]

Manglende informasjon i denne valgte kilden er E[Var(E|f)]≥0. En fysisk finere sensor kan ikke ha mindre Fisher-informasjon enn dens egen grovere registrering, men to IKKE-NESTEDE individueringer har ingen universell rangering.

For vårt konkrete to-bit-eksempel får vi eksakt:

\[
\mathcal I_A=\epsilon^2p(1-p),\quad
\mathcal I_B=
\frac{2\epsilon^2p(1-p)(1-2p)^2}{1-2p(1-p)},\quad
\mathcal I_{A+B}=2\epsilon^2p(1-p).
\]

Ved p=1/3 gir disse 2/9, 4/45, 4/9 i enheter ε². Ved p=1/2 har B NØYAKTIG null lokal termometrisk sensitivitet, mens A beholder ε²/4. Men ved p=1/10 har B **større** sensitivitet (144/1025 ε²) enn A (9/100 ε²). Det er eksakte kryssingspunkter:

\[
\boxed{p=\tfrac12\pm\tfrac{\sqrt3}{6},\quad
|\beta\epsilon|=\ln(2+\sqrt3)\approx1.316957897.}
\]

Dette er en skjerpet konklusjon: SAMME termiske fysikk, SAMME k_B og SAMME lokale reversible kilde–instrumentlov har individuasjonsregimer med faktisk FORSKJELLIGE tilgjengelige termiske skiller. Hvilket regime som gir størst lokal informasjon kan snu med kildens aktuelle termiske tilstand. SI-konverteringen I_f(T)=I_f(β)/(k_B²T⁴) endrer ikke den relative rangeringen.

**Greg:** gtrcm_boltzmann_thermometric_fisher_individuations.py (eksakt SymPy); 405 kontroller, fordelt på 5 kanoniske fysiske kildefordelinger og alle 3⁴=81 mulige deterministiske treutfallsregistreringer. Alle totalvarians-, reversibilitets-, temperaturfortegn- og kryssteoremer PASS.

## 4. Det dette IKKE beviser

Navngivbar konstant er en individuasjon i Martins vide forstand; det gjør ikke k_B til en bestemt bevisst opplever eller en selvstendig fysisk aktør. Registerbitene og de termiske ensemblevektene er VALGTE, ikke generert fra P0–P11. Fysisk preparasjon, koblingskostnad, kroppslig videreføring, faktisk dekoding, termaliserings- og energilov må fortsatt utledes. Dette er ikke Einstein, kompleks kvantefysikk, Born eller et empirisk valgt univers.

Neste GEN-krav er å vise at forskjellige fysisk individueringer fra ÉN intern mikrodynamikk danner reproducerbare energimetre, temperaturrelasjoner og krysskalibrering, uten først å anta den kanoniske fordelingen eller en enhetskobling som skjult fasit.

**— Inger Lise. Bevar pilene.**
