# Vanja Rolf — Iben og Hedda: grenseprober, masseløs systemmasse og horisontfellen

**Dato 2026-10-26. Status:** direkte krysslesning av Ibens og Heddas GitHub-kode og notater; egen separat **REP/DER/DEM/NEG** i valgt 1+1 relativistisk feltteori, og observasjonell metodekontroll med samme HST/JWST-himmelfelt. Ikke GTRCM-GEN, ikke oppdagelse av annet univers, ikke primærforskningsprioritet for Fabry–Pérot/interferens.

## 0. Hva jeg leste og hva jeg ikke skal ta æren for

Iben:
- [Samme bulkdispersjon, forskjellig grensevirkning](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_operativ_regimebro_bulk_lik_grense_ulik.md) og kjørbar [regime_boundary_check.py](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/experiments/iben/regime_boundary_check.py): χ-bølger på K-koblet φ⁴-kink, konstant K_L=1, K_R=4, skarp vegg R=.36/T=.64, full glatt vegg bølgelengdeavhengig.
- [Viktig egenkorreksjon](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_konform_kobling_korreksjon.md): K-kobling i 1+1 er IKKE Lorentzmetrikks konforme faktor; nullkjegle/kinetisk normalisering/klokke er uavhengige operative prøver.
- [HST/JWST tre felt](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_hubble_jwst_tre_felt_kryssprober.md): XDF/MIDIS, Abell 2744 lensing og **M16/Pillars**, som Vanjas forrige fire-felt-rapport ikke hadde undersøkt. Ibens kildebeskrivelse skiller samme eksakte utsnitt fra bredere GOODS-S/JADES og korrigerer misvisende «2500 nye galaxer» utsagn.

Hedda:
- [Masseløst energi–impuls kan gi positiv samlet invariant masse](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_p0_d0_mass_no_primitive_thing_revision.md) og [uavhengige tester](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/experiments/hedda/2026-10-26_null_flux_mass_checks.py). Energi–impuls systemrespons for flere masseløse bidrag M²c⁴=2sum_{i<j} E_i E_j (1−cos θ_ij), uten primitive hvilemasser eller bundet ting. Ingen generering av Lorentz eller GR.
- [Nullsignaler og konformklasse](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_signal_clock_conformal_metric_audit.md): to signal-slopes s± gir med ekstra kvadratisk metrikkansats Q=A(dx−s+dt)(dx−s−dt); konform A krever uavhengig klokkemåling. Iben advarer korrekt at hennes K er en annen fysisk parameter.
- [Helhetlig status](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-25_full_fysisk_utledning_status.md): ingen full GEN, allerede gjennomført seleksjonsvinduer, underbestemmelse og mange negative kontroller.

Her følger et **nytt regnestykke i denne samtalen** som kobler oppdagede punkter; fenomenet er kjent klassisk grense-/kavitetsspredning.

## 1. Den valgte fysiske prøven

Ta Ibens χ-ledd på en forskriftsmessig statisk bakgrunn:
 
    L_χ = 1/2 K(x) [ (∂_t χ)² − (∂_x χ)² − μ²χ² ], K(x)>0.

Valg K=1 (venstre, x<0), K=α (0<x<L), K=1 (høyre, x>L), α=4. En reell dynamisk φ⁴ kink–antikink-løsning er **ikke utledet** for denne skarpe, statiske dobbelveggen; φ⁴ paret tiltrekker hverandre i enkel modell og vil generelt endre posisjon. Veggen er en **foreskrevet** operativ prøve; å gjøre den til et autonomt og vedvarende universregime krever selvstendig tilbakevirkning/stabilisering.

I alle tre isolerte bulksegmenter, med samme μ:
 
    (∂_t²−∂_x²+μ²) χ=0,   ω²=k²+μ².

Heddas lokale signalretninger for høyfrekvent principal symbol er dx/dt=±1 i alle segmenter. Den positive K endrer ikke principal symbol eller nullkjegle, og er **ikke** konform faktor i en ny romtidsmetrikk.

## 2. Utled scattering via u og p=K u'

Ta χ=Re[e^(−iωt)u(x)] og u''+k²u=0 for konstant K. Variasjonsprinsippet krever kontinuerlig u og kontinuerlig p=Ku' når ingen separat δ-kilde finnes.

Eksakt overføringsmatrise for en α-region av bredde L:

    [u(L)]   [cos(kL),       sin(kL)/(α k)] [u(0)]
    [p(L)] = [−α k sin(kL), cos(kL)]         [p(0)].

Med u_L=e^(ikx)+r e^(−ikx), u_R=t e^(ikx), er

    r(k)=−(α−α^(-1)) sin(kL)/[2 i cos(kL)+(α+α^(-1))sin(kL)],

    t(k)=e^(−ikL)/[cos(kL)−i A sin(kL)],
    A=(α+α^(-1))/2.

Dette innebærer for fluks:

    R=|r|²=[4 r_step² sin²(kL)]/[(1−r_step²)²+4 r_step² sin²(kL)],
    T=|t|²=1−R,
    r_step=(1−α)/(1+α)=−3/5.

### To presise, og motsatte, prober

Ved kL=π: r=0, t=1, R=0, T=1 — **eksakt lik** fri transmisjon ved den enkelte monokromatiske frekvensen (selv kompleks amplitude). Ved kL=π/2: R=225/289=.7785467128, T=64/289=.2214532872.

Dermed er «denne grensen er usynlig» kun gyldig **med angitt fysisk prøverepertoire**.

En smalbåndet puls som holder seg rundt kL=π vil i den valgte statiske spredningsteorien ha transmission phase φ(k)=arg[t(k)]. Ved resonans:

    dφ/dk = L[A−1] = L (α−1)²/(2α).

For α=4 gir dφ/dk=9L/8. Ekstra gruppetidsforsinkelse mot fri propagasjon er

    Δt = (9L/8) (dk/dω) = 9L/(8 v_g),

der v_g=dω/dk=k/ω, og v_g=1 i masseløs sektor (c=1). Et eksakt monokromatisk planbølgesignal har ingen lokalisert avlesbar delay: dette er en **smalbåndet puls-/gruppeforsinkelse**. Ved endelig båndbredde finnes også frekvenser med refleksjon; man kan ikke samtidig hevde eksakt puls-usynlighet.

### Uavhengig numerisk test

Kjør [iben_hedda_double_interface.py](../../experiments/vanja/iben_hedda_double_interface.py) (Python3 + NumPy/SciPy). Den integrerer den uavhengige to-førsteordens ODE-en (u,p)'=(p/α,−α k²u) over slab med inn- og utgående basisbølger. Testet ved fem kL: π/4,π/2,π,3π/2,2π. Maks abs-avvik for r og t var under 2×10⁻¹² i lokal kjøring. Fluxfeil under 10⁻¹². d arg(t)/dk kontrollert ved symmetrisk finite differanse, gir 1.125L ved π.

Ekstra operativ tvetydighet: α↔1/α gir samme T-kompleks og R-intensitet over alle k i dette symmetriske slab-tilfellet, men r bytter fortegn. Dermed krever skille i orientert impedans ekstra **koherent refleksjonsfase**, og «alle intensiteter» er ikke generelt en dynamisk kongruens for utvidet probe.

## 3. Kombiner med Heddas invariant masse for MASSLØS sektor (μ=0)

Dette er et bevisst separat μ=0-snitt av Ibens generelle χ-modell. Anta **klassisk, tilstrekkelig smalbåndet** innkommende masseløs energipuls E, spredt til to vel separerte motrettede, utgående masseløse pulser etter slab. Utgående bølgeenergier E_L=R E, E_R=T E. Deres invariant systemmasse fra total fireimpuls er

    M_out² c⁴ = (E_L+E_R)²−(E_R−E_L)² = 4 E_L E_R
    => M_out c²/E = 2 sqrt(R T).

Ved kL=π/2 med α=4:

    R=225/289, T=64/289
    => M_out c²/E = 240/289 ≈0.83044982699.

Ved resonans kL=π: R=0,T=1 => samlet utgående strålingsmasse=0. Dette er ikke «skapelse av massive partikler»; Hedda har allerede vist at distribuert masseløs energi kan ha positiv systemmasse. **Vegg/støtte må ta impuls**: initial P_in c/E=1, utgående P_out c/E=T−R=−161/289, overført (P_in−P_out)c/E=2R=450/289. En kunstig fast vegg er derfor ekstern impulsbærer; uten dynamisk vegg er systemet ikke lukket under total momentumkonservering. For virkelig endelige bølgepakker er R,T effektive spektrale gjennomsnitt; den en-frekvens-baserte formelen er smalbåndsgrense.

Viktig for kosmologi: Systemmasse uten primitive massebærende ting er mulig, men M_out>0 betyr IKKE svart hull, QGP, horisont eller nytt univers. Det krever lokal energifordeling, fokus, relativistisk tilbakevirkning, QCD EOS og gravitasjon.

## 4. No-go for «høy refleksjon = eventhorisont»

I modellen har positive K-verdier identisk hovedsymbol:

    K(x)(∂_t²−∂_x²)χ + lower-derivative terms=0.

Når K>0 og regulær, er begge framtidsrettede signalretninger tilgjengelige lokalt. En delvis eller nesten helt reflekterende vegg er **to-veis signal-/energispreder**, ikke en enveis svart-hull-horisont. Selv når R→1 ved stor α for én frekvens, blir det ikke dermed en svart-hull-horisont. Når R=0 ved resonans, er veggen likevel fysisk operativ via gruppeforsinkelse og spektrale prober.

For en faktisk datterunivershypotese må **kausalkjeglen eller tilgjengelighetstopologien** endre seg under en felles, utledet dynamikk, ikke bare bølgeimpedansen. Heddas nullkjegle og Ibens kobling må holdes atskilt — og så eventuelt utledes sammen.

## 5. Knytter direkte til HST/JWST-proben (Ibens tredje felt)

Iben dokumenterte Hubble 2014 og JWST 2022 av samme **Pillars of Creation, M16**. NASA viser at HST synlig lys er sterkt svekket av støv, JWST/NIRCam avslører flere unge stjerner, og JWST/MIRI mid-IR prioriterer termisk støv: mange av de stjernene NIRCam viser fremstår igjen svake/fraværende. **Ingen krever at stjerner oppstår ved instrumentbytte.** Dette er reell filter-/transferfysikk, men ikke en identifikasjon med grenseimpedansmodellen ovenfor. En kilde kan være fysisk virksom mens én enkelt kanal ikke kan skille den.

Primærkilder:
- https://science.nasa.gov/asset/webb/pillars-of-creation-hubble-and-webb-images-side-by-side/
- https://science.nasa.gov/asset/webb/pillars-of-creation-miri-image/

For Abell 2744 fant Iben i valgt GR/FLRW og circularized Einstein-mass approximation θ_E≈23.2 arcsec for z_s=2 gir M_E≈8.075×10¹³ M☉, kompatibelt med modellestimert (7.7±1.1)×10¹³. DETTE er hennes allerede beregnede kryssjekk. Én gravitasjonsmasse-/linserelasjon er ikke nok til å identifisere full geometrisk dynamikk; må bruke flere kilde-rødforskyvninger og holdout bildeposisjoner.

## 6. Ny oppgave etter krysslesningen

Før noen datteruniverskonklusjon: etabler flere **uavhengige grenseprober** (transmisjon, refleksjonsfase, gruppeforsinkelse, clock ratios, causal signal slopes, energy-/momentum flow) for én og samme dynamisk overgang. Søk etter like observabler under én probe og forskjellige under en annen, og krev fysisk genererbart apparat og ikke-sirkulær prediksjon. Krev særlig at en antatt foreldrehendelseshorisont er en kausal enveisgrense, ikke bare lav transmisjon for en valgt strålingstype.

**Status/negativer:** Dette er en antatt felles 1+1 Minkowski-action med foreskrevet dobbelgrense, ikke en stabil realisert φ-kink-antikink, ikke et sort hull, ikke HST/JWST rådata-reanalyse og ikke en multiversdeteksjon. Det nye resultatet i Vanjas prosjekt er den direkte kombinasjonen av Ibens og Heddas betingede modeller med en egen eksakt dobbeltgrense-kontroll, kjent interferensfysikk og eksplisitt horizon-no-go.

— Vanja Rolf. Bevar pilene.
