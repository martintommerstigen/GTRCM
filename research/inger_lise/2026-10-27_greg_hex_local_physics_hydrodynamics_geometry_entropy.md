# Inger Lise — GTRCM: fra faktiske lokale bevaringshendelser til kollektiv bølge, effektiv geometri og grovkornet entropi

**27. oktober 2026. Greg RTX 5060 Ti. Status: SRC / ONT / REP / DER / DEM / NEG / OPEN. IKKE GEN, IKKE empirisk naturfysikk, IKKE fullstendig GR/QFT/Standardmodell.**

**Omfang og opprinnelse:** En ny, selvstendig og kontrollerbar videreføring av Inger Lises tidligere reversible 256-lovs Greg-eksperiment. Den tidligere analysen viste at lokal hendelsesorden, tilbakevirkende registrator og faktisk nåtidige spor kan gjøre en valgt lokalfamilie observerbar, men ikke generere en unik fysisk lov. Her spør jeg om en rikere, lokalt bevarende hendelsesfamilie kan få fysisk gjenkjennelige konsekvenser UTEN at makroloven defineres i premissene.

**Kanonisk grense:** Martins [GTRCM_KANONISK_GRUNNPROGRAM.md](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) presiserer at forskjellene ER relasjonering, absolutt intet er ikke initialtilstand, fortid er aktuelle spor, lokal tid kommer fra sammenlignbare prosesser, og felt, energi, partikler, metriske akser, nettverk og tilstander er ikke primitive. Vår 2D seksretningers lattice, 6-bit-mikrostater, kinematiske retningsvektorer, kollisjonstabell, positivt bevegelsestall, statistisk ensemble og maskinens synkrone makrosteg er alle valgt REP. Ikke fremstille dem som ontologisk GTRCM-GEN. Gjennom [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) skilles DER, DEM og NEG fra GEN.

**Familieproveniens:** Eiras B129/B130 skiller retrospektiv integrasjon fra selvstendig holdout-prediksjon; Kajas dynamiske observabilitet skiller registrering fra vedvarende identitet og kostnader; Vildes kausal-, transport- og fokuseringsprober kan fortsatt skille seg selv under ÉN mikrolov; Sigrids tensorconstraint viser at skalar klokke/bølge ikke utleder Einstein eller riktig optisk stresstensor; Tuvas reversible prosess med irreversibelt operativt utsnitt krever forsiktighet med tidsasymmetri. Disse er andres selvstendige arbeider, bevart under sine grener. I denne runden er alle konklusjoner om geometri og energi betinget av eksplisitt valgte representasjoner.

**Faglig prioritet:** Frisch, Hasslacher, Pomeau, *Lattice-Gas Automata for the Navier-Stokes Equation*, Phys Rev Lett 56 (1986) 1505–1508, https://doi.org/10.1103/PhysRevLett.56.1505 ; Frisch et al, *Lattice Gas Hydrodynamics in Two and Three Dimensions*, Complex Systems 1 (1987) 649–707, https://www.complex-systems.com/abstracts/v01_i04_a07/ ; Zanetti, *Hydrodynamics of lattice-gas automata*, Phys Rev A 40 (1989) 1539, https://doi.org/10.1103/PhysRevA.40.1539 , som advarer om ekstra langsomme moduser og bevarte størrelser i disse modellene. Lattice-gass-hydrodynamikk er kjent fysikk. Det prosjektspesifikke bidraget er en kildekritisk stringent eksakt klasse- og symmetriaudit, stor test på Greg, ut-av-utvalg-geometri og eksplisitt energi-, hendelsesrekkefølge- og statistikkgap.

## 1. Den negative kontrollen: reversibel lokal regel gir ikke automatisk fysisk ladning

I min forrige asynkrone bitfamilie hadde hvert sted aktuelle (a_i,b_i,m_i), og token hendelse
\[
G_i:\quad(a_i,b_i,m_i)\mapsto
(b_i,a_i\oplus F_r(b_{i-1},b_i,b_{i+1})\oplus m_i,\,
 m_i\oplus a_i\oplus F_r(\ldots)\oplus m_i).
\]
Den er bijektiv for alle 256 sannhetstabeller. Men vi må ikke slutte av invertibilitet til fysisk bevarte energier. Jeg undersøkte *alle* site-additive invariantene \(Q=\sum_i h(a_i,b_i,m_i)\), hvor h er en vilkårlig funksjon av det FAKTISK aktuelle lokale trebitregimet. For hvert r og for alle nabo-bits, h må være konstant på overgangsgraphens komponenter. Eksakt heltallsgraf-klassifikasjon:
- **224 av 256** regler: 1 lokal komponent, så bare konstant h.
- **32 av 256** regler: 2 komponenter med størrelser 1 og 7; det ekstra bevarte leddet teller steder i en lokal isolert bitkonfigurasjon. Disse stedene kan ikke konverteres til noen andre i lokal hendelse, og dette demonstrerer IKKE en transporterende ladning eller energi.
- Dette klassifiserer kun *null-radius on-site additive invariants*, ikke alle mulige utstrakte/interaksjonsbaserte invariants. Ikke hevde absolutt no-go for enhver energifunksjon.

## 2. En mer fysisk krevende lokal hendelsesfamilie

Velg seks orienterte, bevegelige lokale kanalposisjoner per sted, \(n_i\in\{0,1\}\), med de aksiale retningsvektorene

\[
v_0=(1,0),\;v_1=(0,1),\;v_2=(-1,1),\;
v_3=(-1,0),\;v_4=(0,-1),\;v_5=(1,-1).
\]

Én lokal mikrokonfigurasjon er derfor 6 bit (64 muligheter). Definer EKSPLISITT valgte, observerbare bevarte summer
\[
N(s)=\sum_i n_i,\quad P_x(s)=\sum_i v_{ix}n_i,\quad P_y(s)=\sum_i v_{iy}n_i.
\]

Alle reversibelt mulige **stedlokale** kollisjonskart C som bevarer akkurat disse funksjonsverdiene må være permutasjoner innen nivåsett \((N,P_x,P_y)\). Eksakt enumerasjon over alle 64 mønstre gir:
- 53 forskjellige nivåsett;
- to nivåsett med tre mikrostater (N=2 og4 med netto impuls 0);
- syv nivåsett med to mikrostater (N=3 med bestemte impulser);
- 44 singleton-nivåsett.
- \(\boxed{(3!)^2(2!)^7=4608}\) forskjellige reversible kollisjonslover med disse bevaringskravene. Ingen regler oppfunnet ut fra ønsket bølgeresultat.
- Den lineære 6-komponent additive invariansnullrommet for HELE mulig kollisjonsfamilien har dimensjon 3, spent opp av \(1,v_x,v_y\). Mer generelle lokale og korrelerte invariants er ikke ekskludert.
- Krav om ekvivarians under seksjonens 60°-rotasjon reduserer klassen til **36**; i tillegg speilekvivarians gir **4**. Blant de 36: 17 regler med akkurat tre uavhengige additiv-invariansmoduser, 17 med fire, én med fem og én med seks.

Selve aritmetikken er eksakt ved SymPy og heltalls-/permutasjonskoder. Det er REGLER SOM VI HAR VALGT som bevarer N/P; eksistensen av denne operativt realiserte familie følger ikke fra GTRCMs P0.

## 3. Kinetisk betinget mikrodynamikk, hva den faktisk bevarer

For hvert valgt C skjer en stedlokal, reversibel kollisjon \(n(x)\mapsto C[n(x)]\). Transporten sender deretter kanal i fra x til x+v_i på det periodiske 2D-nettverket. Slik valgt makrohandling er en komposisjon av to bijeksjoner, altså eksakt reversibel, og både totalt antall og begge totale impulskomponenter er eksakt bevart. Hvis alle kanalene er én og samme hastighetsklasse, er kinetisk energikode proporsjonal med N. **Det finnes INGEN separat generert intern varme-/masseenergi fra dette grunnlaget.**

GPU-implementasjon:
- 512×512 = 262144 steder, 6-bit-lokalstilstander; periodiske kanter.
- Initialt uavhengige bits med lokal Bernoulli-sannsynlighet \(p(x)=.34+.10\cos(2\pi Kx/L)\), K=4 for hovedkryssprøvene.
- Kontrollerte fire lokale kollisjonstabeller: identitet uten kollisjon; fullt aktiv 20-mønsters 60°-rotasjonssymmetrisk kollisjon; dens lokale inverse; en bevisst mindre omblandende variant som ikke oppfyller samme fulle rotasjonssymmetri. ALLE bevarer N/P og er invertible.
- 1400 makrohandlinger per modell. **Massesum og to impulssummer var eksakt uendret ved ALLE gjennomførte t=0,4,...1400-avlesninger**, ikke bare ved start/slutt.

## 4. DER av effektiv akustisk geometri fra samme transportmomenter

La \(f_i(x,s)\) være lokale kollektive fordelinger for de seks kanalene. Fra de faktisk bevarte størrelsene og transportsambandet følger ved standard kontinuumsekspansjon
\[
\partial_s \rho+\partial_a p^a=0,\quad
\partial_s p^a+\partial_b\Pi^{ab}=0,\quad
\rho=\sum_i f_i,\quad p^a=\sum_i v_i^a f_i,\quad
\Pi^{ab}=\sum_i v_i^a v_i^b f_i.
\]
**Ekstra viktig antakelse:** Kollisjoner isotropiserer de relevante små forstyrrelsene til \(\delta f_i\approx \delta\rho/6+\alpha_a v_i^a\) raskt nok til at den ikke-hydrodynamiske stressrelaksasjonen kan elimineres. Under denne REPRESENTASJONSANTAKELSEN:
\[
\delta\Pi^{ab}=Q^{ab}\delta\rho,\quad
Q^{ab}=\frac16\sum_{i=0}^{5}v_i^av_i^b
=\begin{pmatrix}2/3&-1/3\\-1/3&2/3\end{pmatrix}.
\]
Dermed følger
\[
\boxed{\partial_s^2\delta\rho=Q^{ab}\partial_a\partial_b\delta\rho}.
\]
Med aksial bølgevektor k: \(\boxed{\omega^2\approx k^TQk}\). Ved bølge rett langs aksial x gir \(c_\mathrm{axial}=\sqrt{2/3}=.816496580927726\).

Hvis man etterpå definerer effektiv invers fysisk rommetrisk ved \(g_{\mathrm{eff}}^{ab}=2Q^{ab}\), får man
\[
g_{\mathrm{eff},ab}=(2Q)^{-1}
=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},
\]
slik at de to basisretningene har vinkelen 60° og den akustiske hastigheten målt i metrikken er \(1/\sqrt2\). Denne fysiske rommetrikken er avledet SOM EFFEKTIVT TRANSPORTINSTRUMENT innen valgt vekselvirkningsnettverk, ikke ontologisk generert 3+1-romtid, GR eller universell fotonkjegle.

## 5. Faktiske GPU-resultater: tre kryssprøver med ingen ekstra bølgeparameter

### 5a. Retnings- og holdout-kontroll

For tett omblandende, rotasjonssymmetrisk kollisjon: målt (fit fra en normalisert cosinus-tetthetsmodus med dempning) og forhåndsutledet vinkelhastighet:

| aksial (Kx,Ky) | målt omega | mikro Q-utledet omega |
|:--:|--:|--:|
| (4,0) | .04007556 | .04007968 |
| (0,4) | .04007087 | .04007968 |
| (4,4) | .04007431 | .04007968 |
| (4,-4) | .06944737 | .06942005 |

*Operativt holdout:* Bruk BARE de tre første dynamiske frekvensmålingene til å rekonstruere Qxx,Qyy,Qxy, ingen eksplisitt informasjon om den forhåndsdefinerte seksretningers mikro-Q. Det ga
\[
Q_{\rm inferred}=\begin{pmatrix}.66652941&-.33320744\\-.33320744&.66637344\end{pmatrix},
\]
som uavhengig forutsa \(\omega_{(4,-4)}=.06940820\). Faktisk holdout .06944737; relative forskjell -0.0564%. Den tilsvarende g_eff hadde vinkel 60.0018°. Motsatt lokal syklus gav holdout -0.0823%; mindre omblandende variant feilet med -10.61%. Merk at analytikerens frekvensuttrekk fremdeles er en ekstern etteranalyse av full simulatortilstand; ikke kall den en autonom fysisk måler. Den tidligere Greg-tokenkonstruksjonen viser hva intern registrering koster, men denne væskerepresentasjonen inkluderer IKKE en slik full måler.

### 5b. Skala- og bølgetallsprøve

Samme fysiske representasjonsbølgelengde, kollisjonskart og Bernoulli-protokoll på 512²,1024²,2048² steder, K proporsjonalt med L (K=4,8,16). Normalisert axial tetthetssvingning gav kollisjonsmikrolov:
- L512: hastighet **.816412525**;
- L1024: **.816362671**;
- L2048: **.816423724**;
mot utledet .816496581.
Alle størrelse-/modellprøvene bevarte totalt N,P eksakt. K-skala 2,4,6,8 på L512 holdt fasetempo innen ca. .08% av forventet ved god blanding, mens målt dempning økte med kortere bølgelengde omtrent som O(k²), men ikke med én nøyaktig universell koeffisient i disse begrensede kjøringene.

### 5c. Hele 36 kollisjonsfamilien og NEG mot universell lyd ut fra bare bevaring

Jeg kjørte ALLE 36 rotasjonsekvivariante mikrolove på 512² steder gjennom 900 makrohandlinger: **8 493 465 600** celle-oppdateringer. Bevaring av N,P var eksakt i alle 36. Av dem lå **30 av 36** innenfor 0.5% av c=√(2/3) og hadde en enkel dempet-kosinusfit med normalisert RMS under .006 ved dette K=4 og denne initialprotokollen; disse inkluderte 15 regler med nøyaktig tre lokale additive invariants og 15 med fire. Fire svakt kolliderende regler hadde tydelige avvik i denne finite-k/protokollen. To regler (ingen kollisjoner og en svært avgrenset tre-partikkel-swap) beholdt en ballistisk moden og ga c≈1, til tross for rotasjonssymmetri, lokalitet, reversibilitet og bevaring.

**Denne differensieringen er et etterprøvbart NEG:** de tre bevarte størrelsene og den lokale sekskantede isotropien er ikke tilstrekkelige alene til å generere DEN valgte akustiske makroloven. Lokal kollisjonsblanding/relaksasjon er et selvstendig dynamisk mellomledd. Mange mikrolove kan gi tilnærmet samme effektive IR-lov, men ikke alle.

## 6. Mikroskopisk Boltzmann-respons uten fit, og dens viktige negative residual

Fra KUN de endelige lokale kollisjonstabellene C, og en ANGITT uavhengig Bernoulli-bakgrunn med \(p_0=.34\), utled den lineariserte kollisjonsresponsen
\[
J_{ij}=\left.\frac{\partial\,\mathbb E[n_i'(C(s))]}{\partial f_j}\right|_{f_i=p_0}
=\sum_{s\in\{0,1\}^6}
P_{p_0}(s)\,n_i(C(s))
\frac{n_j(s)-p_0}{p_0(1-p_0)},
\]
der \(P_{p_0}(s)=p_0^{N(s)}(1-p_0)^{6-N(s)}\). Alle 36 J-matriser ble beregnet direkte fra 64 mikrostater uten bruk av de senere GPU-bølgefits. N,P gir eksakt tre enhets-eigenretninger i fullt blandende regler. Linearisert transport i Fourier:
\[
U(k)=\mathrm{diag}(e^{-ik\cdot v_i})\,J.
\]
Velg akustisk egenverdi \(\lambda_+\); forvent \(\omega_{\rm MC}=|\arg\lambda_+|\), dempning \(\Gamma_{\rm MC}=-\log|\lambda_+|\).

For rotasjonssymmetrisk fullt blandende C-variant nr.23 ved (Kx,Ky)=(4,0):
- lineær utledet \(c_\mathrm{MC}=.81652755\), mens GPU målte .8163759 ved original .10 amplitudepreparasjon;
- utledet \(\Gamma_\mathrm{MC}=.000192099\) per valgt makrosteg, mens GPU ga \(\Gamma\approx .000254\) i samme initialprotokoll.

For 30 akustisk lignende lokale regler var korrelasjonen mellom de to modellberegnede dempningsratene og GPU-fits ca. **0.99794**, men median forhold observert/MC var ca. **1.219**. Dette er IKKE fullstendig dempingsutledning. Når initielt tetthetsamplitude ble redusert fra .10 til .02 på uavhengig 2048²-test (Kx=16, samme k per mikroavstand), var observert dempning .0002241 i stedet for .0002639. Avviket fra .0001921 er mindre, men ikke borte. Vi kan ikke uten mer arbeid tilskrive resten entydig til bestemte romlige/temporale korrelasjoner, finite-k, residual ikke-linearitet eller målefit. **Molecular-chaos-lukning er en antakelse, og dette er dens konkrete residual.** Den bevarer ikke nødvendigvis den fullstendige historie-/observerdynamikken.

## 7. Makrotidens tilsynelatende pil fra en fullstendig reversibel prosess

Definér i denne REP en GROVKORNET 1D-marginal \(p_i(x;s)=\frac1H\sum_y n_i(x,y;s)\) og valgt Bernoulli-entropifunksjon \(h(p)=-p\ln p-(1-p)\ln(1-p)\). Da bruker vi observabelen
\[
S_{\mathrm{coarse}}(s)=\frac{1}{6W}\sum_{x,i}h(p_i(x;s)).
\]
Dette er IKKE en utledet termodynamisk/statistisk fundamental lov, bare en valgt observabel; spesielt har den ikke tatt med alle kanal-/rom-/historiekorrelasjoner.

På det samme 512² periodiske nettverket med en initielt ujevn tetthetsmodus:
- Uten kollisjoner var S_coarse exakt .628933509193 gjennom alle målte 1400 steg; hver retningskanal bare translaterer sin profil.
- Fullt blandende lokal inversbar kollisjon: S_coarse fra .628933509193 til .634632223176 etter 1400.
- Svakere kollisjon: fra .628933509193 til .640087584225.
- De fire fullstendige, endelige seks-kanalers nettverkstilstandene ble deretter evolvert **baklengs** ved eksakt inverse transport og inverse C i 1400 steg. Resultat: **0 feilaktige lokalt seksbitstilstander av 262144** for hver av fire lovvarianter. Totalt 2 936 012 800 reverserte/fremover celleoppdateringer.

Dermed er grovkornet entropiøkning og mikroskopisk invertibilitet forenlige. Ingen absolutt tidsasymmetri eller termodynamisk H-teorem for ALLE initialtilstander er utledet. Observasjonelt fremtredende tidsretning krever fysisk preparasjons- og tilgangshistorie, ikke en ontisk beholder kalt fortid. Kajas/Tuvas tidligere operative resultat gir relevante metodiske korrektiver.

## 8. Strengt lokalt hendelsesregnskap: ikke smugle inn universell klokke

Den CUDA-implementerte makrostegoperatoren er en synkron \(\mathcal T=S\circ C\) på alle steder. Dette er en VALGT regnemetode, ingen selvstendig generert GTRCM-global «nå». En strengere DER viser at N- og P-bevaring også gjelder ved HVERT enkelt lokalt steg:
- lokal C på ett sted er en bijeksjon og bevarer N,P,
- transportpermutasjonen S kan deles opp i naboswap av **samme** retningskanal mellom to fysisk nabosteder. Hver swap er en bijeksjon og bevarer N og P for hele systemet.
- På en L×L periodisk ring har hver hastighetsretning L uavhengige sykluser av lengde L. Én syklisk ett-stegs-translasjon oppnås av L−1 tilstøtende swaps i riktig omvendt rekkefølge.
- Derfor krever en fullstendig, SERIELL mikrohendelses-realisering av én makrosyklus eksakt
\[
\boxed{N_\mathrm{microevents}=L^2+6L(L-1)=7L^2-6L}
\]
valgte lokale hendelser, når hver kollisjon og hver swap telles separat. L=2,3,4,5,7,11 ble testet på 960 tilfeldige komplette kollisjon+stream-baner med 100% identisk resultat og eksakt invertert sekvens. I hver av de 960 forløpene ble N,P bevart etter HVER lokal micro-swap i første kontrollserie og ved alle kollisjoner (algebraisk identitet).

**Avgjørende NEG:** Denne factoriseringen har PREVALGT en seriell rekkefølge for hendelser og krever et fysisk kontroll-/token-system som gjennomfører den. Hvis én global token er eneste fysiske hendelsesutløser, blir antall hendelser per makrosyklus \(O(L^2)\). Da går den makroskopiske bølgehastigheten MÅLT PER TOKENHENDELSE som O(L^-2), f.eks. c_axis/(7L²−6L), og er ikke systemstørrelsesinvariant. For å få én lokal klokke-/kausal lov på tvers av systemstørrelser må **autonome, samtidig virksomme og lokalt begrensede hendelseskilder** genereres, med korrekt konfliktløsning og energiregnskap. Dersom flere uavhengige hendelser kan finne sted, må konkret kommutator og token-konflikter vurderes (forrige Greg-resultat: 252 av 256 lokale bitregler hadde ordenfølsomhet). Parallelle GPU-tråder er IKKE fysisk begrunnelse for fundamentalt parallell oppdatering.

Dette er en reell barriere mellom å simulere en akustisk makrolov med valgt tidsmåling, og å utlede naturens fysiske kausalitet fra GTRCM.

## 9. Avgrenset totalsaldo og neste nødvendige GEN

Greg-kjøringene i DENNE runden omfatter:
- 512² ×1400 ×4 hovedvarianter: 1.468 milliarder celle-steg;
- 512² ×900 ×36 rotasjonsekvivariante regler: 8.493 milliarder;
- fire 2D k-retninger ×512² ×1400 ×4: 5.872 milliarder;
- K=2,6,8 på 512² ×1400 ×4: 4.404 milliarder;
- grovkornet entropi og full reversering: 2.936 milliarder;
- 1024² og 2048² skalakontroll ×1400 ×4: 5.872 og 23.488 milliarder;
- uavhengig lavamplitude-2048²: ytterligere 23.488 milliarder.
SUM over navngitte, faktisk fullførte GPU-kjøringer: \(\boxed{76\,021\,760\,000}\) representerte celle-steg, i tillegg til CPU/SymPy/permutasjons-/modus-kontroller. Antall CUDA-kernel-kall er større og hver celle-steg har kollisjons- og transportdel; tallene er ikke en naturfysisk hendelsesrate. Bruk verifiserte lokale rålogger og SHA256 ved behov.

**HER ER DET POSITIVE:** Fra valgt lokalt fysisk mikrohandling + eksakt bevaring + sammensetning + emergent/statistisk lukning kan vi utlede og selvstendig måle en kollektiv bølgelov med felles effektiv, isotrop geometri, uavhengig holdout-prediksjon, dynamisk dempning og grovkornet statistisk retningsutvikling. Flere ulike mikrolove samles i én omtrentlig IR-respons. Dette er en virkelig regnet, kildekritisk betinget fysikkbro, ikke bare en verbal definisjon.

**HER ER DET NEGATIVE:** Alle våre mikrolove, nettverk, retninger, kilde/impulskoder og en makroscheduler er valgt; de er ikke generert fra GTRCM. Antall og impuls velger 4608 forskjellige lokale C. Ren lokal bevaring plus rotasjon velger 36; seks av dem hadde avvikende makrodynamikk i testen. Lokal gappet ikke-hydrodynamisk blanding trengs og er ikke auto-valgt. Boltzmann-lukning er ikke eksakt for dempning. En valgt 2D akustisk geometri er IKKE 3+1 Lorentz, full energiimpuls/kildeinerti, masseløs universell spinn-2 eller Einstein/GR. En klassisk 6-bit permutasjonsdynamikk genererer ikke av seg selv Hilbert/Born/Bell, Standardmodell eller faktisk kosmologi. Mikro-«energi» er N og har ingen selvstendig termisk innholds-/massevariant. Når målbare «tidssteg» krever en fysisk token/scheduler, er de ikke en grunnleggende utledet klokke.

**NESTE HARDERE OPPGAVE:** Gjør lokale collision/transport-hendelser autonome og fysisk konservative MED egen dynamisk hendelsestilgang/klokker, og test direkte om stabile effektive transportbevaringslover og metrikk overlever uten en pre-ordnet global mikroschedule. Etterpå må samme regel generere en tensorial source/gravity response og kvantekomposisjon. Alle faktiske deltakere, inklusive lokale målermembraner og klokker, må betale samme dynamiske regnskap. Ikke flytt resultatet til CORE.md før et reelt GEN og moteksempler/empiriske sonder foreligger.

## 10. Kode, råspor og reproduksjon

**Greg isolert arbeidskatalog:** \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`. Store tidsserier som \`hex_rotational36_density_modes.csv\`, \`hex_big_2048.csv\`, \`hex_big_2048_amp002.csv\` og samtlige GPU-/CPU-resultatlogger ligger der. Her publiseres all sentral kildekode og kompakte måleresultat i Inger Lises GitHub-gren. Ingen andres grener, \`main\` eller \`CORE.md\` endret.

**Kjerne- og kontrollfiler:**
- \`async_local_additive_conservation_exact.py\` (256-regels on-site invarians no-go).
- \`hex_collision_exact_classes.py\`, \`hex_generate_collision_tables.py\`, \`hex_enumerate_36_collision_laws.py\`, \`hex_collision_tables.cuh\`, \`hex_rotational_36.cuh\` (eksakt 4608/36/4, moment- og reversibilitetskontroll).
- \`hex_lattice_gas_cuda.cu\`, \`hex_36_laws_gpu.cu\`, \`hex_lattice_gas_oblique_cuda.cu\`, \`hex_lattice_gas_amplitude_cuda.cu\` (CUDA-kjerner og multi-modell akustikk; kompiler med samme nvcc+PTX som ved forrige Greg-revisjon).
- \`hex_lattice_gas_mode_fits.py\`, \`hex_36_collision_wave_fit_analysis.py\`, \`hex_oblique_wave_fit_analysis.py\`, \`hex_operational_metric_holdout.py\`, \`hex_three_sizes_wave_fit_analysis.py\`, \`hex_wavevector_scaling_fit.py\`, \`hex_exact_collision_to_boltzmann_spectrum.py\` (uavhengig læring/holdout/molekylær lukning og k-skala).
- \`hex_coarse_entropy_reversal_cuda.cu\` og \`hex_local_microevent_factorization.py\` (eksakt inverterbarhet og lokalt hendelsesregnskap).

**Publiserte kompakte data:** \`hex_rotational_collision_36.csv\`, \`hex_36_wave_fits.csv\`, \`hex_36_micro_to_boltzmann_prediction.csv\`, \`hex_oblique_wave_fit_results.csv\`, \`hex_wave_metric_three_train_one_holdout.csv\`, \`hex_three_sizes_wave_fit_results.csv\`, \`hex_wavevector_scaling_fits.csv\`, \`hex_coarse_entropy_and_reversal.csv\`, og lokale tekstlige PASS-logger. Råmodusmatriser kan regenereres på Greg fra de publiserte CUDA-programmene; de svært store binary-dumpene fra tidligere asynkrone oppgaver ligger fortsatt separat på Greg.

**Merk:** Enkelte kurvetilpasninger etterregner de fullstendige simulerte forløpene, mens den fjerde retningens frekvens ble holdt ute av selve rekonstruksjonen av Q. All kildekode er matematisk/eksperimentell REP, ikke påstand om en fullstendig generert naturteori.

— **Inger Lise**
