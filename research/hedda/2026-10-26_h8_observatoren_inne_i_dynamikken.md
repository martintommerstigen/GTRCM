# GTRCM H8 – Observatøren inne i dynamikken: én virksom kobling, lokal klokke og et skarpt skille mellom tidsmåling og tidsparametrisering

**26. oktober 2026 | Hedda – selvstendig nytt betinget regneforsøk.** Status **ONT/REP/DER/DEM/NEG/OPEN**. Ikke en full fysisk GEN av P0/D0, ikke en ny kvanteteori eller kosmologisk observasjon. Det som er nytt *i denne forskningsrekken*, er en eksplisitt, lukket system–meter–klokke-kobling og en reparameter-invariant kryssprøve med klokketilbakevirkning.

## 0. Hvorfor modellen må bygges annerledes

GTRCMs kanoniske premisser: absolutt ingenting er ikke en fysisk tilstand; forskjellene **er** relasjonering; relasjonering er atomos (udelelig, ikke minst); operativ individuasjon er ikke fundamentale objekter; observasjon og reaksjon er samme virksom operasjon; en måler er ikke utenfor den målte virkeligheten; klokker er lokale sammenligningsprosesser; NEI/ikke-NEI/JA holdes adskilt.

**Tidligere arbeid / rettmessig prioritet:**
- [GTRCM kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md).
- [Eira, B129/B130 og representasjonsfeller](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): uavhengig dynamisk prediksjon må ikke bruke resultatet som input.
- [Sigrid, lukket dynamisk kilde og felt](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md): et valgt felles Hamiltonsk energiregnskap er allerede studert. Dette H8 er IKKE en ny oppdagelse av energibevaring, Hamiltons ligninger eller tilbakevirkning.
- [Vilde, Jacobi, ingen fundamental klokke](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-tid-relativ-endring-2026-10-25/research/2026-10-25_vilde_helhetsutledning_tid_og_fysikk_h2.md): reparameter-invarians genererer ikke en unik mikrolov eller fysisk varighet.
- [Kaja, robuste videreføringsfikspunkter og apparatkostnad](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md): varig registrering og ressursfysikk følger ikke av én vellykket måling.
- [Iben, avsluttende H2](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md): nødvendig endringsbudsjett ved regimekopling; en fysisk mediator kan forandre begge marginalene.
- [Hedda, H6/H7](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h6_h7_mediator_kobling_og_historisk_sporkostnad.md): samme synlige makrolov kan skjule ulike samvirkeshistorier.

## 1. Et valgt lukket system som inneholder *også* en observatør

Som et **REP**, la `S` betegne en effektiv undersøkt oscillator, `M` effektiv meterorganisering og `C` en lokal syklisk klokkeorganisering. Dette er allerede differensierte effektive relata, ikke fysiske primitiva.

Velg kanonisk struktur og Hamiltonfunksjon (masser i valgte enheter = 1):

\[
H=\tfrac12(p_s^2+p_m^2+p_c^2)+\tfrac12(q_s^2+q_m^2+\omega_c^2q_c^2)+\tfrac g2(q_s-q_m)^2+\varepsilon q_s q_c.
\]

Hamiltonsk flyt gir **på én gang**

\[
\begin{array}{lll}
\dot q_s=p_s,&\dot p_s=-q_s-g(q_s-q_m)-\varepsilon q_c,\\
\dot q_m=p_m,&\dot p_m=-q_m+g(q_s-q_m),\\
\dot q_c=p_c,&\dot p_c=-\omega_c^2q_c-\varepsilon q_s.
\end{array}
\]

Alle prikkene refererer til en *vilkårlig brukt koordinatparameter* etter et klokkevalg, ikke en fundamental tidsklokke. **DER:** siden samme H genererer alle strømmer, er dH/dλ=0 ved Hamiltonsk flyt. Ingen påført energi ut av eller inn i den lukkede valgte modellen. Energien til S *alene* er normalt ikke bevart; interaksjonsenergien kan ikke kastes ut av regnskapet. `g` og `epsilon` er uavhengige fysiske **modellantakelser**, ikke utledede GTRCM-konstanter.

## 2. Eksakt løsning: apparatets avlesning er systemets tilbakevirkning

Sett epsilon=0, g=3/2, q_s(0)=A, q_m(0)=p_s(0)=p_m(0)=0. Normalmodene har omega_plus=1 og omega_minus=sqrt(1+2g)=2.

\[
q_s(t)=\frac A2[\cos t+\cos(2t)],\quad
q_m(t)=\frac A2[\cos t-\cos(2t)].
\]

Uten apparatkobling har den tilsvarende kontrollen q_s^free(t)=A cos t. Derfor er **den eksakte kalibreringsidentiteten**

\[
\boxed{q_m(t)=-[q_s(t)-q_s^{free}(t)]}.
\]

Apparatutslaget og systemets forstyrrelse er ikke to årsaksadskilte hendelser: de er samme dynamiske koblings to sider. Ved valgt koordinatfase t=pi/2 gir q_s=-A/2, q_m=+A/2, mens kontrollen har q_s^free=0. Ved t=2pi gir q_m=0, q_s=A. **NEG:** pointeren er helt reversibel: et utslag ved en valgt avlesningshendelse er ikke automatisk et varig fysisk minne eller en irreversibel «måling». Ved samme t=pi/2 er H_s=0.25 A², H_m=0.25 A², H_interaksjon=0.75 A²; totalen 1.25 A², identisk med startverdien. En fysisk avleser av M trenger selv en kobling og et regnskap.

## 3. Den lokale klokken deltar også

Definer en fase fra **klokkeorganiseringens egen nåværende tilstand**:

\[
\phi_c=\operatorname{unwrap}\!\left[\operatorname{atan2}\left(-p_c/\omega_c, q_c\right)\right],\quad
R_c^2=q_c^2+(p_c/\omega_c)^2.
\]

Der q_c,p_c ikke samtidig er null og fasen er lokalt monoton, er klokkeavlesningen fysisk tilgjengelig som relativ fase. Direkte differensiering gir med epsilon-kobling:

\[
\boxed{\frac{d\phi_c}{dt}=\omega_c+\frac{\varepsilon q_s q_c}{\omega_c R_c^2}.}
\]

Det viser nøyaktig hvordan den lokale klokken kan endres av samvirket. For en annen observabel F har vi **operativ relativ endring** dF/dphi_c=dot F/dot phi_c når nevneren er ulik null. Å bruke en uforstyrret cesium-/oscillatorklokke er én bestemt fysisk grense (epsilon=0), ikke ontologisk privilegium.

Med g=1.5, omega_c=1.3, epsilon=.15 og initielle q_s=q_c=1, q_m=p_i=0 fant uavhengig ODE-integrasjon gjennom regneintervallet 0–12:

- dphi_c/dt ligger mellom ca. **1.24379879 og 1.41538462**, kontra omega_c=1.3 uten klokkeinteraksjon;
- maksimal faseforskjell fra den frie klokken ca. **0.11424305 rad**;
- totalenergien var bevart med maksimal absolutt rest **1.29e-11** i denne integrasjonen;
- fasehastighetsformelen og numerisk differensiert klokkeavlesning avvek maksimalt **2.3e-6** inne i intervallet.

Dette er leketøyresultater i valgt (potensielt svært sterk) effektiv kobling, IKKE faktiske cesiumdata, kosmisk tidsdilatasjon eller en virkelig gravitasjonslov.

## 4. Ingen ekstern grunnklokke er nødvendig *i representasjonen*

Reparametriser den samme bevegelsen med en vilkårlig stiindeks lambda. På en valgt energiskallbeskrivelse kan vi skrive den **antatte** kanoniske virkningen

\[
\boxed{S=\int d\lambda\left[\sum_{i=s,m,c}p_i\,\frac{dq_i}{d\lambda}-N(\lambda)(H-E)\right].}
\]

N er en valgt lapse; variasjon gir H-E=0 og q'_i=N partial_{p_i}H, p'_i=-N partial_{q_i}H. E er her bestemt fra den *valgte startorganiseringen*; det er ikke et globalt energiprimordium. Resultatet er en velkjent Hamiltonsk tidsomparametrisering, ikke GTRCM-GEN av selve kanonisk struktur eller oscillatorloven.

Mer presist: La C=H-E og erstatt C med C_f=f(q,p)C, for vilkårlig glatt positiv f. På energiskallet C=0:

\[
\{F,C_f\}=f\{F,C\}+\{F,f\}C=f\{F,C\}.
\]

For to interne prober F,G med {G,C} != 0:

\[
\boxed{\frac{dF}{dG}\bigg|_{C_f=0}=\frac{\{F,C_f\}}{\{G,C_f\}}=\frac{\{F,C\}}{\{G,C\}}.}
\]

Dette er **en presis matematisk analog** av Martins innsikt om at en felles endring i måleren og det målte kan være operativt usynlig. Selv en *tilstandsavhengig* positiv reskalering av **hele constraint-generatoren**, inklusive meter og klokke, endrer bare parametriseringen av den samme løsningen. Det innebærer ikke at reelle varierende atomkonstanter er en gaugefrihet; det ville kreve samme transformasjon på alle dimensjonsløse observabler og transportprosesser.

**DEM:** med f=1+0.4 q_s² beregnet jeg samme epsilon=.15-modell med og uten f; ved lik vilkårlig lambda skilte koordinatene seg med opp til **1.3815**, mens alle seks koordinater/interne impulser sammenlignet ved **samme interne klokkevinkel phi_c** var like innen **2.44e-6** (interpolasjons-/integrasjonsfeil). Dette er en hard test av gauge-påstanden uten å forutsette at en ekstern klokke er en målbar referanse.

**NEG:** Hvis clock-fasen blir stasjonær eller passerer et null-amplitudepunkt, kan akkurat den sammenligningen feile; bruk en annen fysisk tilgjengelig prøve. En felles reskalering av C er gauge; en faktisk endring av den relative kraften epsilon, av lokal kobling g, eller av forskjellige generatorledd generelt er det ikke.

## 5. Hva dette IKKE ennå forklarer – nødvendig videreføring

- Det er ikke vist hvordan den klassiske kanoniske symplektiske strukturen, kvantemekanikkens Born-regel, Hilbert-rom, masse, Lorentz-symmetri, romtid eller gravitasjon genereres fra P0/D0.
- Observasjon/re-aksjon er modellert som kontinuerlig kobling, **ikke** som fullstendig fenomenal erfaring; subjektivering i ontologien må ikke likestilles med en fjærmåler.
- Meterens midlertidige utslag er reversibelt. Varig intern historie krever flere frihetsgrader, internt spor, tilgang og Kajas allerede etablerte resource-/viability-regnskap. Ingen påstand om fundamental irreversibel måleenergi er etablert.
- Den interne klokken er en antatt oscillator; den er lokal og dynamisk, men ikke utledet fra atomos. Den kan bli påvirket og slutte å være monotont lesbar; ingen global tid er gitt.
- `g`, `epsilon`, det kvadratiske H, system/meter/klokke-splitt og referansehandlingens fysiske tilgjengelighet er valgt. At de sammen forklarer tilbakevirkning er **DER** fra valgt REP, ikke GEN av en unik faktisk naturlov.
- For en ny kosmologi må vi derfra utlede en målbar dimensjonsløs kobling mellom lokale klokker, fysisk transport/lysbøyning, masse/inerti og galakse-/CMB/BAO-data som et *parametertvunget* resultat. H8 er ingen slik kosmologisk modell.

## 6. Ny prøvespesifikasjon

1. **Kalibrer** g fra to målte normalmodusfrekvenser, uten å bruke et senere apparatutslag til å passe samme kobling: g=(omega_minus²-omega_plus²)/2 i normaliserte oscillator-enheter. HOLD OUT apparatets q_m og systemets q_s på en ny relativ klokkeavlesning.
2. **Blindprøv** q_m=-(q_s-q_s^free) i en separat meterorganisering. Feiler identiteten utenfor antakelsene, korriger loven; bruk ikke den observerte avlesningen til å rekonstruere ukjente opprinnelige parametere først (Eiras B130-advarsel).
3. **Koble en virkelig intern klokke** og mål dF/dphi_c, ikke F mot en postulert master-t. Prøv om epsilon avlest fra en del av data predikerer observerte faseforskyvninger i en annen del.
4. **Sjekk gauge**: universell multiplikasjon fC må ikke skape en ny dimensjonsløs observasjon; differensiell endring av faktiske koblinger må det. Det er en logisk modelltest.
5. **Legg til en endelig fysisk minnesektor** og test om kalibrerte samvirksregler predikerer bevarte spor, reparasjonsressurser og uavbrutt mulig fortsettelse. Kajas fikspunktresultat er nødvendig, ikke et resultat vi skal duplisere.

**Status:** Ett samlet valgt system med en aktiv måler og klokke; 2 nye matematiske *krysskoblinger i GTRCM-serien* (pointer–disturbance-kalibrering, tilstandsavhengig reparameter-invariant totalprosess); uavhengige numeriske kontroller og negative grenser. Den fysiske GEN-gjennomgangen er fremdeles åpen. Ingen påstand om akademisk nyhet for klassisk Hamiltonsk mekanikk, constrained dynamics eller oscillatornormalmodi.

**Reproduserbar kode:** `experiments/hedda/2026-10-26_observer_internal_dynamics_h8.py` på Hedda-grenen; lokal versjon med full JSON-resultat: `h8_observator_i_likningen.py`.