# Hedda — Iben, Vanja og en dobbelt operativ HST/JWST-prøve
**26.10.2026. Kilderevisjon + REP/DER + uavhengig numerisk DEM + NEG/OPEN. Ikke en ny astronomisk måling eller GTRCM-GEN.**

## Kildene som faktisk er lest
- [Iben: Hubble/JWST i tre felt](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_hubble_jwst_tre_felt_kryssprober.md): HUDF/XDF–MIDIS/JADES, Abell 2744 og Ørnetåken. Skil instrumentets spektrale adgang, linsebaner og støv-/emisjonsoverføring.
- [Iben: lik bulk, ulik grense](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_operativ_regimebro_bulk_lik_grense_ulik.md). [Hennes viktige H1-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_konform_kobling_korreksjon.md): kinetisk K er IKKE metriske konformfaktoren.
- [Vanja: fire HST/JWST-felt](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_hubble_jwst_felles_himmelfelt_og_gtrcm.md): GOODS-S, Abell 2744, EGS/CEERS, MACS J0416. [Vanja universregimer](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_flere_universregimer_uten_ontologisk_opphav.md), [Vanja sorte-hull/QCD](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_sorte_hull_qcd_horisonter_universregimer.md). Hverken horisont, QCD-fase eller illustrativ bounce beviser datterunivers.
- Primærkilder sjekket: [JADES DR4 Paper I](https://doi.org/10.1093/mnras/stag836) og [Paper II](https://doi.org/10.1093/mnras/stag939) gir 5190 NIRSpec-mål og 3297 robuste z over GOODS-N/S, IKKE bare HUDF. [Abell 2744 UNCOVER](https://academic.oup.com/mnras/article/523/3/4568/7187502): 75 nye multiple bilder/kandidater fra 17 kilder; core Einstein-radius 23.2±2.3 arcsec ved z_s=2, M=(7.7±1.1)e13 solmasser. Alt er publisert analyse, ikke rådataprogram utført her.

## 1. Linjesentroid: skille relative atomsykluser fra felles geometri
I et allerede representert forplantningsregime med geometrisk z_g og emitterfrekvensfaktor s_i=nu_i(e)/nu_i(o), sett:
1+z_i=(1+z_g)/s_i.
**DER:** D_ij=(1+z_i)/(1+z_j)-1=s_j/s_i-1. Den felles z_g kansellerer. D≈0 bekrefter ikke at begge s_i er konstante: lik endring er umålbar med denne prøven. D≠0 kan også være Doppler-/gassgradient, blends, instrument/dispersion; test helst samme ion og samme gassrom. Måleren er selv en fysisk del av forholdet.

## 2. Transport: skille flere linsebilder ved uavhengig dobbeltratio
Anta en kilde som er sterkt linset til bilder A og B. Etter kilde-tidsforsinkelsesjustering, sammenlign samme emitterte hendelse. For linjekanal i representer F_Ai = mu_A L_i T_A(i) C_i, F_Bi=mu_B L_i T_B(i) C_i, hvor mu er valgt akromatisk gravitasjonslinseforsterkning, T mulig kanalavhengig sti-overføring, L intrinsisk utsendelse.
**DER:** Q_ij^(A/B)=[F_Ai/F_Bi]/[F_Aj/F_Bj]=[T_A(i)/T_B(i)]/[T_A(j)/T_B(j)].
Source line luminosity, felles skalering og akromatisk magnifikasjon kansellerer. D tester relative linjesentroid-skift; Q tester relative transport- og grenseamplituder. De må ALDRI identifiseres. Q≠1 er ikke bevis på GTRCM-regimegrense: støv, mikrolinsing, kildeutstrekning, tidsvariasjon, PSF og slit-loss kan gjøre Q≠1 i standardfysikk.

## 3. Uavhengig eksakt/numerisk prøve av Ibens grense
Hennes antatte action har to felt phi,chi og K(phi)=exp[ln(4)(1+phi)/2], chi-bulk-dispersjon omega²=k²+mu² på BEGGE sider, og en fysisk grense phi=tanh(x/w). Stasjonær chi: (K u')'+k²Ku=0. Med psi=sqrt(K)u følger presist Schrödinger-formen -psi''+V_K psi=k²psi, V_K=(sqrt K)''/sqrt K. For beta=ln4,z=x/w:
V_K=beta² sech⁴(z)/(16w²)-beta sech²(z)tanh(z)/(2w²).
Her er gradientene i K operative selv om bulkdispersionen er lik.

Jeg reproduserte Ibens verdier uavhengig ved å integrere en **utgående bølgebetingelse fra høyre mot venstre**, i motsetning til hennes basisintegrasjon fra venstre mot høyre. For den EKSAKTE kink-bakgrunnen w=sqrt(2):
k=0.3: R=0.243723807347, T=0.756276192653.
k=1: R=0.0063540008924, T=0.993645999108.
k=3: R=1.48e-9, T≈0.9999999985.
12 prøver: max |R+T−1|≈1.825e-9. Skarp K:1→4 gir R=.36,T=.64.
**NY BETINGET KRYSSPROBE:** Hvis bilde A i en illustrativ modell passerer denne grensen og bilde B ikke gjør det, Q(k=.3,k=1)=T(.3)/T(1)=**0.761112300675**. Dette er IKKE et målt resultat for Abell 2744. En statisk grense endrer amplituder og overført fluks, IKKE fotonenes frekvens; den genererer dermed IKKE atomdrift eller kosmisk rødforskyvning. Skarp, frekvensuavhengig grense gir Q=1, selv når R=.36. Null Q-avvik utelukker ikke alle grensevirkninger.

## 4. Sterk prøvingsplan, ikke etterkalibrering
**GOODS-S/JADES:** bruk kalibrerte DR4 1D/2D spektra til D_ij-kontroller, men ikke bland hele GOODS-S med identiske XDF/MIDIS-piksler. **Abell 2744:** blindtest felles linsemodell på holdt-tilbake knot-posisjoner over kilder ved forskjellige z_s; finn spektroskopisk identifiserte multiple bilder med samme emitterte gasslinje og prøv Q_ij, D_ij; ta med lens time-delay, støv, micro-lensing, size/color og calibration. **MACS J0416:** kontroll av tidsvariasjon, ikke automatisk overførbar til lik emittert hendelse. **Ørnetåken:** et lokalt moteksempel der det som forsvinner i HST-filter ikke har opphørt ontologisk.

## Bevar begrensningene
Denne matematikken forutsetter effektive z, linser, k, felt, x og koordinattid. Den har ikke generert masse, konform geometri, atomsykluser, Galaksehistorie eller en ny kosmologi fra P0/D0. Iben H1 viser at K ikke er metrikkens Ω²; Vanjas QCD- og stjernedannelseskontroller viser at et observert signal ikke er en fysisk opprinnelseshistorie. Ikke-NEI ≠ JA. Verdifulle negative resultater bevares. Kodens 12 tester og uavhengige metode er publisert separat i denne grenen.
