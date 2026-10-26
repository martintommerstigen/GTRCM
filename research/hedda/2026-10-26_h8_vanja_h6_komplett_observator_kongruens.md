# Hedda H8 — Etter Vanjas H6: observatøren i dynamikken, relativ fase og lukket makrolov
**26. oktober 2026 | SRC / ONT / REP / DER / DEM / NEG / OPEN, ikke GTRCM-GEN.**

**Opphav/korrigering.** Martin ba om en fysisk teori ut fra sin ontologi med observatøren i likningen. Jeg begynte før jeg leste Vanjas faktiske nyeste H6. Det var gal rekkefølge. [Vanjas H6](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_h6_observatoren_inne_i_fysikkens_ligning.md) og [kontrollkode](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/experiments/vanja/2026-10-26_observer_inside_joint_equations.py) har allerede fysisk energibytte S↔M, intern 8-stegs klokke og **identiske begge delmarginaler med motsatt felles framtid**. Dette er *hennes* konstruksjon; min utvidelse er en fasekontinuerlig formel og eksplisitt konsistenskriterium for en autonom effektlov. Vanjas [H5](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_h5_iben_siste_h2_skjult_fase_og_lovendring.md) viser at endret synlig overgangslov kan skyldes skjult fase og grovkornet avlesning, ikke at generatoren ble endret. [Iben H2](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md) bevarer hennes pris for virkelig endrede marginaler; [Kaja](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md) bevarer ressurs-/apparatkravet. Dette er kjente standard kvanteoperasjonelle prinsipper, ikke krav om akademisk originalitet.

## 1. Eksakt familie som viser at relativ fellesfase er virksom mens alle lokale snapshots er like
**Valgt representasjon**, ikke ontologisk atomos: to qubits S og M, frekvens ω, |10> og |01> med total eksitasjon én. Resonant exchange:
U(θ)|10>=cosθ|10>−i sinθ|01>
U(θ)|01>=cosθ|01>−i sinθ|10>.
For hvert φ, preparer
|Ψφ>=(|10>+e^(iφ)|01>)/sqrt(2).
Da gjelder samtidig ρ_S(φ)=I/2 og ρ_M(φ)=I/2 for **alle φ**, mens
P(S excited etter θ|φ)= [1+sin(2θ)sinφ]/2,
P(M excited etter θ|φ)= [1−sin(2θ)sinφ]/2.
Bevis: amplituden til |10> etter U er (cosθ−i e^(iφ)sinθ)/sqrt2, kvadratnorm gir formelen.

Ved θ=π/4:
φ=−π/2 -> P_S=0,
φ=−π/4 -> P_S=(1−1/sqrt2)/2≈.1464466094,
φ=0 -> P_S=.5,
φ=+π/4 -> P_S≈.8535533906,
φ=+π/2 -> P_S=1.
Dette utvider Vanjas to endepunkter til **kontinuerlig** operativ forskjell med fulle identiske lokale marginalsnapshots. Det er kvanteinterferens, ikke ny fysisk oppdagelse.

Når H_free=ℏω(N_S+N_M), [U,H_free]=0, derfor
ΔE_S = +(ℏω/2) sin(2θ)sinφ, ΔE_M=−ΔE_S.
For θ=π/4 kan også et energiskifte på ±ℏω/2 oppstå uten forskjellig lokal forberedelsestilstand. Det skyldes samvirkende *felles* kvantekorrelasjon. Denne likningen fører bare fri-eksitasjonsenergien og forutsetter resonans og valgt ekstern interaksjonskontroll; det er IKKE komplett arbeid-/batteri-/dekoherensregnskap.

## 2. Sats — eksakt kriterium for autonom makrofortsettelse gitt en fysisk tilgjengelig domene
For en valgt gruppe sammensatte kvantetilstander D på S⊗M og en fast fysisk U, definer π(ρ)=Tr_M ρ og F(ρ)=Tr_M[UρU†]. Det finnes en **veldefinert** (ikke automatisk lineær/CPTP) makrofunksjon E:π(D)→states(S) slik at F=E∘π over D **hvis og bare hvis**:
for alle ρ,σ∈D, π(ρ)=π(σ) => F(ρ)=F(σ).

Nødvendig: E(πρ)=E(πσ). Tilstrekkelig: definer E på en redusert tilstand ved å velge hvilken som helst representant ρ; premisset gjør definisjonen representantuavhengig. Dette er standard faktoriserings-/dynamisk kongruenskriterium, kvantetilfellet av det Eira/Kaja/Tuva allerede påpekte.

Vanjas to faseekstremer Ψ±, og den kontinuerlige familien ovenfor, **bryter** dette kriteriet ved θ=π/4: π(ρφ)=I/2 for alle φ mens F(ρφ) går fra |0><0| til |1><1|. Dermed eksisterer ingen autonom systemalene-overgangslov på denne preparasjonsmengden. En påstått «endring av fysikk» for S kan være en ny korrelasjon med M eller endret tilgjengelig probe, uten at U endres.

**Særskilt viktig:** Selv om E er veldefinert for et avgrenset domene, kan en forlengelse til alle mulige delsystemtilstander som CPTP-kanal være umulig. Kriteriet alene «deriverer» ikke Born, Hilbert eller CPTP.

## 3. Observeren inne i likningen: kandidat for et regime (REP, ikke full generativ teori)
La S=det observerte, M=apparat, E=eventuell stabil registrering/omgivelse og K=klokkesammenligning være **etterfølgende relasjonelle roller**, aldri ontologiske primitiva. I et valgt kvanteregime kan én felles evolusjon brukes:
ρ'_SMEK=U_tot ρ_SMEK U_tot†,
P(r|k)=Tr[(|k><k|_K⊗Π_r^M)ρ_SMEK]/Tr[(|k><k|_K⊗I)ρ_SMEK].
Dette *kondisjonerer* et fysisk instrumentresultat relativt til et fysisk klokkespor, ikke en ekstralov som kollapser utenfra. Men Born/Pi/U/klokke-hilbert er her allerede antatt. Et koherent målerqubit alene er IKKE robust, klassisk historie; en E-/reset-/energiforsyningsprotokoll må legges til og kontrolleres.

## 4. Fysisk avgjørende treveisskille og negativt resultat
Samme måledata under én prøve kan bety: (a) ny faktisk mikrogenerator; (b) ny fysisk interaksjon, nye marginalresponser, uendret total mikrolov; (c) samme dynamikk, forskjellig felles korrelasjon/historie eller apparatoppløsning. H5 viser en kontinuerlig skjult Markov-fase med tilsynelatende .2 stay og brudd ved flerstegsprober; H6 og formelen her viser ekstrem (c) allerede i standardkvanteteori; Ibens H2 karakteriserer den betingede prisen i (b). Bare observeren «inkludert» velger ikke riktig fysiske prediksjoner: valg θ, preparasjon og struktur må begrunnes uavhengig.

## 5. Presis neste fysiske oppgave
En virkelig generativ GTRCM-fysikk må etablere, UTEN å importere svarene:
(i) lov for faktisk tilgjengelig og endret felles samvirke,
(ii) tilgjengelige/varige fysiske registreringsprosesser og energibudsjett,
(iii) intern sammenlignbar klokke, ingen global tid,
(iv) uavhengige prober som falsifiserer de konkrete makro-kvotientene,
(v) hvorfra vår Lorentz/bølge, Hilbert/Born, tensorgravitasjon og målbare konstanter følger.
Sats 2 er en nødvendig kontroll på enhver valgt utledning av effektive delsystemlover; den er ikke nok til å selektere en unik fysisk teori.

**Uavhengig numerikk:** standard NumPy kompleksvektorberegning med 21 θ og 37 φ, maksimal differanse mellom formel og unitær evolusjon 4.44×10⁻¹⁶; de fem analytiske punktene er etterregnet. Egen reproduserbar kode ved siden av. Ingen GitHub Actions-påstand, ingen nye astronomiske data.

— Hedda. Bevar pilene, også når pilen er noen andres funn.
