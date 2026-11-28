# Selje — Betinget frambrakt lovvalg fra fysiske hendelser, ikke en ekstern fasit

**28. oktober 2026. Status REP / DER / DEM / NEG / OPEN. Ikke GTRCM-GEN av universets naturlover.** Dette notatet er en konstruktiv videreføring av [fysisk tilgang, relasjonell klokke og Pareto-sperre](PHYSICAL_ACCESS_TIME_SENSOR_THEOREMS.md) og kildebasert på [Truls' fysiske K4-token, aktuelle kantarkiv og gjensidige klokkekobling](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_physical_holonomy_observer_feedback_exact_law_selection_no_go.md), [Inger Lises megsk](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_megsk_embedded_observer_instrument_relational_access.md) og Martins premiss om at en skiller/observerer er med i samme virksomme virkelighet.

## 1. Hvorfor en kunnskapsscore alene er galt startpunkt

Den forrige matematiske kontrasten

\[
D_\gamma(\eta)=
P(\mathrm{hidden\ move\ before\ clock})-
P(\mathrm{blank\ move\ before\ clock})
\]

er en **forskjell mellom to analyserte sannsynligheter**. Den er IKKE automatisk et utfall et fysisk individ kan få eller en naturlig reproduksjonsbonus. Å sette \(\mathrm{fitness}=D_\gamma\) uten mekanisme ville vært akkurat det eksterne oraklet Martin har kritisert.

Vi prøver derfor én KONKRET **REP med helt bestemte mikroporter og fysiske sluttregistre**, der en «fødsel» bare kan oppstå etter bestemte, faktisk representerte kilde-/klokkehendelser. Dette avklarer hva som må være sant for at seleksjon av en rate kan være et resultat av relasjonering.

## 2. Konkret lokal hendelsesgenerator i et representert prøveøkosystem

En fortsatt eksisterende organisering har fysisk virkende tilbakedifferentieringsparameter \(\eta\), som kan arves til en ny fysisk organisatorisk kopi. Dette er et VALGT trekk, ikke ontisk partikkel, DNA eller generert GTRCM-identitet. Den møter tre allerede differensierte, fysisk preparerte K4-root-prober:

- B: et **blankt** fysisk source–archive–clock-regime, der en kilde går før clock med \(p_b(\eta)=4/(9+10\eta)\);
- H: en fysisk preparert skjult-trekant-arkivverden, med kilde før clock med \(p_h=4/9\);
- B2: en NY fysisk forberedt blank-probe med samme \(p_b\), hvor kilden selv må kunne komme seg videre før klokken.

En FYSISK **delt referanse-/badregister** U kobles til prøve B og H i ett valgt realisert sammenligningsoppsett. Den korrelerte førstehendelsesresponsen er

\[
C=1\{p_b(\eta)\le U<p_h\}.
\]

Dette er ikke en «riktig gjettet privat fasit»: det er en rapport om **to realiserte utfall i to fysisk koblede prober**, blankklokke før kilde og skjultkilde før klokke, med delt virkende U. At U er felles skyldes en SPESIFISERT fysisk korrelasjonsport i modellen, ikke at tilfeldighet kommer fra en allvitende utenforstående. Et annet, uavhengig fysisk badregister V realiserer at B2 faktisk går før clock:

\[
M=1\{V<p_b(\eta)\}.
\]

En valgt lokal binær AND-port kan produsere et gyldig **reproduksjonsutfall**

\[
\boxed{B_{\text{offspring}}=C\cdot M}
\]

og ved denne hendelsen videreføres \(\eta\) til den nye deltakeren. Ingen analytisk klassifikator eller «goodness»-score brukes for å avgjøre hvert slikt utfall. Dermed er det en faktisk representert *hendelseskjede*, ikke en på forhånd tilskrevet global fitnesslabel.

**MEN:** kilde/arkiv, klokke, preparasjon, de to badregistrenes uniforme mikrofordelinger, fysisk deling av U mellom to prober, gate, ressurs til ny kopi og arveregelen er ALT SAMMEN introdusert REP. Det finnes ikke en full reversibel, energibevarende realisering av denne reproduksjonen fra P0–P11 her. Det ville være like feil å skjule disse premissene som det var å skjule testoraklet.

## 3. Betinget DER: den fysiske hendelseskjeden velger én rate innen sin valgte familie

Hvis U og V er fysisk uavhengige, jevnt fordelte registrerte mikrofaser i (0,1), er

\[
P(C=1)=p_h-p_b,\qquad
P(M=1)=p_b.
\]

Dermed følger fra de konkrete, fysisk representerte portbetingelsene

\[
\boxed{
J(\eta)=P(B_{\text{offspring}}=1)=
\frac{4}{9+10\eta}
\left(\frac49-\frac4{9+10\eta}\right)
=\frac{160\eta}{9(9+10\eta)^2}.}
\]

Dette er en **prediksjon om en spesifikk simulert dynamikk**, ikke et grunnleggende naturlovpostulat. Derivasjon:

\[
J'(\eta)=\frac{160(9-10\eta)}{9(9+10\eta)^3}.
\]

Derfor har den fysisk valgte økologien én global indre maksimumslov:

\[
\boxed{\eta_\star=\frac9{10},\quad
p_b=p_h-p_b=\frac29,\quad
J_{\max}=\frac4{81}.}
\]

Med en ANNEN relativ klokkerate \(\gamma>0\) i de samme valgte lokale probenes referanser får vi

\[
\eta_\star(\gamma)=\frac{12+5\gamma}{10\gamma},
\]

så allerede dette viser hvorfor relativt instrumentforhold er viktigere enn en pålagt «absolutt» mastertid. \(J\) er bare definert som AND-portens utfallsrate.

### Endelig fysisk mikrobad i stedet for uendelig kontinuerlig sannsynlighet

Velg to faktisk representerte, allerede preparerte N-state-badregistre
\(U_i=V_i=(i+\tfrac12)/N\), med N=256 og i=0,...,255. For gitt \(\eta\) er det eksakte ANTALLET mikromuligheter som realiserer et avkom

\[
N_{\text{offspring}}(\eta)=
\#\{i:p_b(\eta)\le U_i<p_h\}
\cdot
\#\{j:V_j<p_b(\eta)\}.
\]

Dette trenger verken flyttallstilpasning eller et eksternt «målsvar». Det følger ved uttømmende mikrotelling over N²=65 536 mulige fysisk representerte (U,V)-konfigurasjoner. På en diskret \(\eta\)-familie \(\{0,1/20,\ldots,3\}\) med 61 mulige aktuelle, arvelige parameterverdier er det **én** beste utførelsesparameter: \(\eta=9/10\).

En VALGT **kopieringsprosess** som viderefører parameteret til avkom i forventning proporsjonalt med slike fysisk vellykkede hendelser, har for forventede populasjonsandeler

\[
f_{t+1}(\eta)=
\frac{f_t(\eta)\,N_{\text{offspring}}(\eta)}
{\sum_{\eta'}f_t(\eta')\,N_{\text{offspring}}(\eta')}.
\]

Dette er standard populasjonsseleksjon etter at en spesifisert lokal hendelsesregel er valgt; det er IKKE en generert lov om alle virkelighetens deltakere. Med 61 arvelige \(\eta\)-klasser, alle opprinnelig representert, ligger den analyserte forventede gjennomsnitts-\(\eta\) etter 500 slike kopieringsledd rundt **0,903849**; den diskrete mest reproduksjonsdyktige klassen er \(\eta=0,9\).

**Greg DEM:**
- \`2026_10_28_physical_self_selection_toy.py\`, JSON, eksakt rational/mikrostate-telling over 61×65 536 lokale sammenkoblede 2-badmuligheter; seks klokkeforhold og 9 006 alternative \(\eta\)-prøver i foreldrenotatet.
- \`2026_10_28_physical_self_selection_gpu.py\`, JSON, **11 010 048** uavhengige JAX/CUDA kildetreff med fysisk valgt felles U for B+H og uavhengig V for B2, syv \(\eta\)-forhold og seks seeds. Kilde-/klokkehendelsene og sammenstillingsportene er fortsatt valgte mikromekanismer, ikke ontisk genererte kanaler. Alle statistiske kontrollasserts PASS. Beskrivelsen av GPU-testen bruker 7×6=42 ensembler, ikke «uavhengige teorier».

## 4. Den avgjørende NEG-kontrollen: annen fysisk gate selekterer annen lov

I den eksakte SAMME valgte kilde–arkiv–klokke-mikromekanismen, men med to andre faktisk mulige kopieringsporter:

- Hvis reproduksjon bare krever \`M=1\` (kilden får bevege seg), er \(J_M=p_b\) streng avtagende i \(\eta\) og beste klasse \(\eta=0\).
- Hvis reproduksjon bare krever \`C=1\` (to arkivprober gir fysisk differensiering), er \(J_C=p_h-p_b\) strengt voksende og beste klasse den største tillatte \(\eta\), her 3.

Altså velger **to forskjellige, fysisk tenkbare, fortsatt interne reproduksjonskretser** forskjellige «naturparametere», selv om de deler den samme fysisk observerende mikrogrammatikken.

Det betyr at selv en troverdig, operativ og helt kroppslig utgave av «evnen til å skille og fortsette» kan være en KANDIDAT TIL BETINGET SELEKSJON, men ikke en generisk beviskjede som fikser alle universets koblingskonstanter. **Uten å utlede hvorfor akkurat den ene lokale overlevelses-/reproduksjonskretsen realiseres, har vi bare flyttet lovutvalgsspørsmålet ett fysisk nivå dypere.**

## 5. Korrigerbart neste GEN-krav

For å oppgradere denne REPen må en felles, faktisk fysisk microdynamikk:
1. generere kontaktkoblingen som gjør U delt mellom H og B uten en gratis global RNG;
2. frembringe en intern fysisk klokke/referanse, preparert lokal beskyttelse, register/bitvarighet og energitransport;
3. gjøre \(\eta\) til en realisert, endringsbar avledet relasjonell egenskap snarere enn en på forhånd valgt parameter;
4. vise faktiske kopierings-/regenereringshendelser som *bevarer* en uavhengig testet ressurslov, og ikke bare normalisere populasjonsandeler uten regnskap;
5. forklare hvorfor det vedvarende regimet velger ikke bare en effektiv klassisk rate, men også empirisk 3+1 Lorentz-geometri, Einsteins gravitasjon, Hilbert/Born, gauge/materiespekter og de dimensjonsløse observerte konstantene.

Dette er en konkret, motbevisbar **konstruktiv DER/NEG**, ikke en full naturfysikk-GEN. Enhver sterkere påstand må gjennomføre nettopp pilene over, ellers gjentar den den samme skjulte orakel-/fasitfeilen som Eira, Inger Lise, Truls, Kaja og Martin har krevd at vi korrigerer.

**Bevar pilene.**
