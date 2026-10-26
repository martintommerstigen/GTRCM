# GTRCM-R — observatøren i samme dynamikk

**26. oktober 2026. Forskningskandidat / Hedda.** Status: **ONT → REP → DER → DEM → NEG / OPEN**. Dette er *ikke* en fullstendig fysisk GEN fra P0/D0, men en kontrollert konstruksjon av én lukket, deltakende måler- og klokkemekanikk. Dokumentet bevarer tidligere prioritet og moteksempler.

## 0. Ontologisk disiplin og arv

Kanoniske premisser (ikke fysikkbevis): Absolutt ingenting har aldri vært en realisert fysisk begynnelsestilstand; forskjellene er relasjoneringene, ikke resultatet av pre-eksisterende fundamentale relata; atomos betyr udelelig, ikke en minste fysisk partikkel; observasjon og reaksjon er én operasjon; måleren er med i dynamikken; lokal sammenlignbar forandring er ikke ekstern universaltid; fortiden virker gjennom aktuelle fysiske spor. JA betyr faktisk videreføring, ikke bare fravær av motbevis. Se [kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md).

Kildebroer vi IKKE skal ta æren for:

- [Eira kildevei](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): endpoint-basert rekonstruksjon ≠ prediksjon; falske klokker kan oppstå under kvotientering.
- [Kaja om robust videreføringskjerne](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md): største fikspunkt, apparatkostnad, intern hukommelse, målerfeil og forskjellen mellom sikkerhet og gjentatt aktiv prøving.
- [Iben H2](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md): nødvendig TV-budsjett for en samvirkende bro, samt ikke-entydighet ved valget av ny lov.
- [Tuva approksimativ operativ lov](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_approximate_quotient_law_selection.md): effektive stabile makrolovmessigheter kan skjule forskjellige mikrovidereføringer.
- [Sigrid felles dynamisk kilde og felt](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md): én Hamiltonian kan gi tilbakevirkning og bevaring, men den er antatt.
- [Vilde kausale negative grenser](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md): vanlig kontinuert graf-ODE gir generelt ikke en skarp relativistisk lyskjegle.
- [Vanja H3](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_gtrcm_helhet_h3_tverrgren_fysikk_og_universgrense.md): en romtidsovergang krever en fysisk konsistent grense; det er ikke nok å tegne to løsninger ved siden av hverandre.
- [Hedda H6/H7](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h6_h7_mediator_kobling_og_historisk_sporkostnad.md): like synlige utfall kan skjule ulike medierings- og ressurshistorier.

Ekstern forrang: [Kuypers–Rijavec, *Measuring time in a timeless universe* (Phys. Rev. D 2025)](https://doi.org/10.1103/qfns-48vq) innfører fysisk målbare interne klokker i en utvidet Page–Wootters-modell; [Pollock et al. (Phys. Rev. A 2018)](https://doi.org/10.1103/PhysRevA.97.012127) etablerer operasjonelle prosesstensorer for ikke-Markovsk kvanteminne. Ingen av disse er et bevis for GTRCM, men de er direkte relevante metoder.

## 1. Ett system, ingen ekstern observatør: en parameterisert kandidat

**REP**: La `X` betegne en effektiv prosess som skal undersøkes, `M` en effektiv fysisk måler, `C` en effektiv sammenligningsprosess. Alle tre er allerede individuert i denne representasjonen; de utledes ikke fra atomos. `λ` er kun beregningsetikett. Velg en reparametriseringsinvariant Hamilton-virkning

\[
S=\int d\lambda\left[\sum_{i=X,M,C}p_i\frac{dq_i}{d\lambda}-N(\lambda)\mathcal C\right],
\qquad
\mathcal C=\frac12(p_X^2+p_M^2+p_C^2)+\frac12(X-M)^2+\frac12(M-C)^2-E.
\]

N er en positiv vilkårlig multiplikator; variasjon gir \(\mathcal C=0\). Valg `N=1` er **en koordinatparametrisering, ikke et fysisk hovedur**. `E` er en innført begrensningsverdi, ikke utledet energi i ontologiens førdifferensierte nivå.

Med \(d\tau=N d\lambda\) gir Hamiltons ligninger

\[
\ddot X=-(X-M),\qquad
\ddot M=(X-M)-(M-C),\qquad
\ddot C=(M-C).
\]

Ingen kraft på måleren tilføyes etter observasjonen: den samme koblingen `(X-M)^2/2` endrer begge sidene. Koblingen `(M-C)^2/2` gjør også klokkeprosessen fysisk påvirkbar. Det er ETT ligningssystem, ikke tre dekorativt sammenstilte beskrivelser.

### 1a. Eksakte invariantsatser, betinget av den valgte virkningen

\[
H=\frac12\sum_i p_i^2+\frac12(X-M)^2+\frac12(M-C)^2=E
\]

og på grunn av invarians under samtidig forskyvning \((X,M,C)\mapsto(X+a,M+a,C+a)\),

\[
P=p_X+p_M+p_C=\mathrm{konstant}.
\]

Begge likhetene følger av hele dynamikken. Lokale, symmetrisk fordelte energier:

\[
\begin{aligned}
H_X&=p_X^2/2+(X-M)^2/4,\\
H_M&=p_M^2/2+(X-M)^2/4+(M-C)^2/4,\\
H_C&=p_C^2/2+(M-C)^2/4.
\end{aligned}
\]

Med \(J_{i\to j}=\frac12(q_i-q_j)(p_i+p_j)\) på hver eksisterende kant følger lokale balanseformler

\[
\dot H_X=-J_{X\to M},\quad
\dot H_M=J_{X\to M}-J_{M\to C},\quad
\dot H_C=J_{M\to C}.
\]

Ingen «målekostnad» er forsvunnet utenfor modellen. Dette er mekanisk energiregnskap, IKKE automatisk termodynamisk dissipasjon eller kvantemålingskostnad.

### 1b. Faktisk lokal tidssammenligning

Når C varierer monotont på et lokalt intervall og \(p_C\ne0\), følger direkte av felles ligningene

\[
\boxed{\frac{dX}{dC}=\frac{X'}{C'}=\frac{p_X}{p_C};\qquad
\frac{dM}{dC}=\frac{p_M}{p_C}.}
\]

N kanselleres. Vi har ikke behøvd å definere et kosmisk sekund. Dersom \(p_C=0\), er C ingen gyldig lokal klokke der; dette betyr ikke at all relasjonering stopper. Vi har ikke utledet tidens ontologiske opphav: den ytre `λ` er ren matematiketikett, mens gyldig lesbar C allerede er en representert dynamisk størrelse. Den observerte prosessen, måleren og klokken fortsetter å endre seg gjennom samme Hamiltonian.

## 2. Full analytisk løsning og uavhengig numerisk kontroll

Velg \((X,M,C)=(1,0,0)\), alle momenta null, altså \(E=1/2\). Laplacematrise \(L\) er

\[
L=\begin{pmatrix}1&-1&0\\-1&2&-1\\0&-1&1\end{pmatrix},\quad
\operatorname{spec}(L)=\{0,1,3\}.
\]

Derav følger eksakt

\[
\begin{aligned}
X(\tau)&=\frac13+\frac12\cos\tau+\frac16\cos(\sqrt3\tau),\\
M(\tau)&=\frac13-\frac13\cos(\sqrt3\tau),\\
C(\tau)&=\frac13-\frac12\cos\tau+\frac16\cos(\sqrt3\tau).
\end{aligned}
\]

Normalmodene er én nullmode og oscillerende moduser `1` og `sqrt(3)` i `N=1`-koordinaten. Fysiske klokkeratioer må bestemmes ved en fysisk referanse, ikke ved å erklære koordinatfrekvensene fundamentale. Løsningen ble testet mot uavhengig ODE-integrasjon og et annet positivt tidslapse `N(λ)=1+0.3 sin λ`.

**DEM, faktisk lokalt utført:** maksimal energifeil \(<3.1\times10^{-14}\), totalimpulsfeil \(<4.5\times10^{-16}\), analytisk/ODE-avvik \(<3.2\times10^{-14}\), forskjell ved reskalering av beregningsparameteren \(<1.1\times10^{-13}\). Relasjonell X(C) fra begge koordinatvalg er i numerisk interpolasjon enig innen \(4.1\times10^{-6}\). Se faktisk [Python-kode](./observer_in_ligningen.py) og [kontroller](./kontroller.json) i samtale-artefaktet. Koden på GitHub lagres separat under `experiments/hedda/`.

## 3. Når måleren fjernes fra BESKRIVELSEN, oppstår effektivt minne

Bruk ligningene:

\[
M=(D^2+1)X,\qquad
C=(D^2+2)M-X=(D^4+3D^2+1)X,
\]

med \(D=d/d\tau\). Den siste ligningen for C gir den eksakte projiserte høyereordensligningen

\[
\boxed{X^{(6)}+4X^{(4)}+3\ddot X=0.}
\]

Her er ikke høyereordensderivater en *fundamental* ny lov. De er en kompakt beskrivelse av dynamikk hvor måler og klokke allerede er integrert ut. Man må bevare de opprinnelige begrensningene og initialdataene; man skal ikke anvende Ostrogradsky-argumenter på denne projeksjonen som om den var en fritt valgt høyerederivert action.

Mer operativt: Sett \(Y=(M,C)^T\), \(A=\begin{psmallmatrix}2&-1\\-1&1\end{psmallmatrix}\). Da

\[
\ddot Y+A Y=\binom10 X.
\]

For null initielle M,C og tilhørende momenta blir **målerens faktiske respons**

\[
\boxed{M(\tau)=\int_0^\tau K(\tau-s)X(s)\,ds},\quad
K(t)=e_1^T A^{-1/2}\sin(\sqrt A\,t)e_1.
\]

Slik gir systemet en eksakt **historieavhengig** redusert dynamikk

\[
\ddot X(\tau)+X(\tau)=\int_0^\tau K(\tau-s)X(s)\,ds
\]

og for generelle måler-initialdata kommer også et homogent kildeledd fra tidligere målerhistorie. Kernelens egenfrekvenser er \(\sqrt{(3\pm\sqrt5)/2}\), dvs. omtrent `0.618` og `1.618`. Integralresultatet er numerisk kontrollert mot M fra den eksakte hele løsningen for seks punkter med maksimal feil \(<1.2\times10^{-16}\).

**Fysisk betydning:** En tilsynelatende historieavhengig «lov» for det observerte kan være resultat av at måleren og sammenligningsprosessen utelates. Å sette måleren *tilbake i ligningen* kan forklare minst noe av minnet gjennom ordinære koblinger. Dette er kjent i teori om åpne systemer, ikke en ny universitetsfysikk. GTRCM-relevansen er en metode for å unngå å behandle redusert lov som ontologisk fundamental.

## 4. Effektive nabolag fra VIRKNINGEN, ikke fra et påstått første rom

\(\ddot q=-Lq\) gir for initial lokal perturbasjon \(q(0)=e_X\), \(\dot q(0)=0\),

\[
q(\tau)=\sum_{n=0}^\infty\frac{(-1)^n L^n e_X}{(2n)!}\tau^{2n}.
\]

I en valgt positivt vektet lokal graf kan den første ikke-null Taylor-koeffisienten for respons ved j oppstå ved orden `2d_G(X,j)` (grafavstand i antall kanter). Her blir

\[
M(\tau)=\tfrac12\tau^2+O(\tau^4),\quad
C(\tau)=\tfrac1{24}\tau^4+O(\tau^6).
\]

Dette er en **DER** av responsnabolag fra det valgte dynamiske Laplacian-nettet. Det utleder IKKE en universell romlig metrikk, 3+1 dimensjoner eller en Lorentzsk nullkonus. Tvert imot er responser generelt små, men analytisk ikke-null for arbitrært liten positiv parameterendring; det er Vildes allerede dokumenterte causality-begrensning. Ingen tidlig innsats gjør dette automatisk til lysets endelige hastighet.

## 5. Hvordan virkelig fysisk observasjon må forbedre modellen

M er her en dynamisk **leser**, ikke et robust, irreversibelt minne. Harmoniske oscillatorer kan miste den tidligere korrelasjonen ved senere samvirke. For fysisk registrering må minst tre ytterligere krav inn i en **felles** generator:

1. **Stabilt spor**: M må ha selvbeskyttende eller metastabil kode, slik at tidligere skjelning blir tilgjengelig ved en senere probe; initialisert minne og miljø må vises i hele modellen.
2. **Apparat + ressurs**: Kajas levedyktighets- og prøve-fikspunkter må beregnes for hele systemet, ikke bare X. Legg eksplisitt til de nye fysiske energibærerne; ikke tolk TV-avstand som joule.
3. **Kvantekomposisjon**: Innen *allerede valgt* kvantemekanikk kan et system og en hukommelse korreleres med en enhetlig transformasjon \((a|0\rangle+b|1\rangle)|0\rangle\mapsto a|00\rangle+b|11\rangle\). Redusert dekoherens oppstår uten fundamental ekstern observatør, men Hilbert, amplituder og Born er forutsatt. Ikke GTRCM-GEN.

## 6. Hva en full fysikkteori fra ontologien må forklare og måles mot

- Hvordan operative skjelninger og deres koblinger blir fysisk virksomme uten en forhåndsgitt generator, tilstandsrom, klokke eller global målestokk.
- Hva som krever reversibel eller kvantemekanisk komposisjon, og hva som velger kompleks Hilbert og Born fremfor klassiske eller PR-korrelasjoner.
- Hvordan en fysisk, lokal endelig signalhastighet og Lorentzstruktur kan komme fra tilgangs- og responskrav uten at lyskjeglen legges inn på forhånd.
- Hvilken kilde/reaksjonslov som gir Einstein-gravitasjon, og hvordan samme energiregnskap påvirker klokker og linsegeometri.
- Minst én forhåndsfastsatt dimensjonsløs prediksjon som *avviker* fra etablerte teorier, ikke bare omparametriserer dem; f.eks. koblingsstyrkeavhengig måler-/klokkeforhold med ferdig målt apparatparameter, uavhengig test på hold-out apparat.

## 7. Status og bevart negativt resultat

**Oppnådd i modellen:** én virkning for det observerte, måleren og klokken; ingen ekstern observatør; bevaring og endogene lokale strømmer; en brukbar intern tidsratio; analytisk og numerisk kontrollerbar dynamikk; effektiv observatør-/miljøindusert hukommelse; et presist responsbasert nabolag.

**Ikke oppnådd:** ontologisk utledning av den valgte virkningen; første fysisk virksomme differensiering; varig måleminne i denne lineære modellen; kvante/Born; Lorentz-grense; Einsteins dynamikk, masse, dimensjon eller kosmologi. Den positive kandidaten er en **arbeidsmodell**, ikke en etablert fundamentallov. Vi kan ikke kalle det «hele GTRCM utledet» uten å misbruke forskjellen mellom REP og GEN.

**Kjernetesen etter denne runden:** Når observert og måler bare beskrives gjennom sine separate marginaler, kan den faktiske sammensatte dynamikken gjemme seg i historiespor, responser og bevaringsstrømmer. Den riktige første test er derfor ikke «hva observeres?» men «hvilken felles fysisk lov gir både målingen, endringen av det målte og den videre målerhistorien?». Dette er skarpt nok til matematisk og empirisk arbeid, men ennå ikke nok til å velge naturens universelle mikrolov.