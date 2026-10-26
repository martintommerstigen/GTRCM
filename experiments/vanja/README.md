# Vanja — reproduserbare soliton-/masserepresentasjoner

Dato 2026-10-25. **Status:** REP/DER/DEM/NEG/OPEN, ikke GTRCM-GEN og ikke ny empirisk fysikk. Tre uavhengige Python-programmer, kun kildekode, ingen datafiler kreves.

## Miljø og kjøring

Python 3.10+ med NumPy og SciPy:

```bash
python -m pip install numpy scipy
python experiments/vanja/vanja_soliton_operativ_masse.py
python experiments/vanja/vanja_samme_masse_ulik_respons.py
python experiments/vanja/vanja_twinlike_perturbation.py
```

Etter den opprinnelige lokale kjøringen den 25. oktober ble programmenes kilde videreført til GitHub. Kjør **GitHub-utgavene selv** før bruk av resultatene som uavhengig reproduksjon; ingen GitHub Actions-status er hevdet.

## Forventet

1. `vanja_soliton_operativ_masse.py`: JSON med `all_passed: true` for 10 tester (første integral, ladning, K>0, Euler–Lagrange, energi, translasjonskoeffisient, Lorentz boost, skalar-kildefunksjonal, off-shell bredde, og forskjellig lineært spektrum). For a=-0.4,0,0.5,1: energi ca. 3.733333, 8, 13.333333, 18.666667. **Kildekoplingen her er vilkårlig valgt, ikke målt gravitasjon.**
2. `vanja_samme_masse_ulik_respons.py`: b=0,0.5,0.8, alle `mass≈8`; neste egenverdi med L=24, dx=.02 ca. 1.004662, 0.944144, 0.772231. Første tallet er **boksdiskretisert kontinuum**, ikke en diskret indre bound mode.
3. `vanja_twinlike_perturbation.py`: bakgrunnens `Z=X+U≈0`, `deltaZ`-kontroll <1e-7; ledende statisk perturbasjons-energi ved ordener 2,4,6 med koeffisienter 3.657142857, 10.184304584, 33.089246824 for valgte `m=1,2,3`. Disse er *formelle modelltester*.

## Metodekontroller og hindringer

- Test også `b`-spekteret med forskjellig nettavstand **og** bokslengde. Unngå å kalle egenverdier over `1` bundne modi.
- De positive resultatene gjelder **on-shell**; den kunstig utstrakte kinkprofilen er ikke en likevektsløsning. En frossen translasjonskoeffisient må ikke kalles universell fysisk masse.
- De høyereordens `X`-modellene har ikke dokumentert global hyperbolisitet, full fysisk stabilitet eller korrekt kausalitet.
- Foreslått `S` er ikke den selvgraviterende kilden i generell relativitetsteori.
- Retning og format for modellen er allerede innsatt; ingenting her viser at `phi`, `x`, `t`, Hilbert-struktur, relativistisk metrikk eller fysisk dimensjon kan utledes fra P0/D0.
- Sammenlign med `main/NEGATIVE_RESULTS.md` og `sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/`.

## Dokumentasjon

[Utledning og tabeller](../../research/vanja/2026-10-25_overganger_partikkelidentitet_masse.md) • [Lærings- og korreksjonslogg](../../research/vanja/LEARNING_LOG.md).

Felles `main` og andre forskningsgrener er bevisst ikke endret.

## 25. oktober: separat lovseleksjonsprøve

Kjør: `python experiments/vanja/clock_law_selection.py` etter installasjon av `numpy` og `scipy`.

For k = 0.2, 0.5, 1, 2: Begge Hamilton-modeller har nøyaktig samme Jacobi-metrikk, baner, kanoniske impulser og forkortede virkning W=2 ved E=1. Integrert modellvarighet for den andre er henholdsvis ca. 1.066666667, 1.166666667, 1.333333333 og 1.666666667 mot 1 i den første. For delta=0.1 og k=1 gir andre energiregimes første krumning -1/6; andre bane gir y=0.4778723013 ved x=1.5, mens fri modell y=0.5. Resultatet er REP/DER/DEM/NEG fra kjent Jacobi-/Maupertuis-mekanikk, **ikke** fysisk eller ontologisk GEN.

Se [full utlednings- og kildeaudit](../../research/vanja/2026-10-25_full_fysisk_utledning_kildeaudit_og_lovseleksjon.md).

## 26. oktober — fysisk regimemangfold (nye uavhengige REP-modeller)

Kjør med kun Python standardbibliotek:

```bash
python experiments/vanja/vacuum_regime_universe_candidate.py
python experiments/vanja/dimension_regime_walks.py
```

Første program demonstrerer i en valgt to-skalarteori to lokale minima med m²_χ=.6 og 1.4 samt falsk/ekte vakuumenergier 2/15 og 0, og en estimert kritisk tynnveggbobleradius ca. 14.142. Andre program teller eksakt 2n-vandringsreturer i **valgte** Z² og Z³-nettverk, med d_eff omtrent 1.997746 og 2.996621 ved n=160. Disse er konstruktive modelltester, **ikke** beregning av faktiske alternative universer.

[Utledning og presise grenser](../../research/vanja/2026-10-26_flere_universregimer_uten_ontologisk_opphav.md).

## 26. oktober — sorte hull, QCD og eksakt bounce

Kjør `python experiments/vanja/blackhole_qcd_bounce_20261026.py` (ingen tredjepartsavhengigheter). Gir QCD-tetthet, Schwarzschild skalaer, FLRW-horisontmasse, egenfalltid, Hawkingtemp, hypotetisk entropikontrast og kontrollert eksakt strålings-bounce. Se [forskningsnotatet](../../research/vanja/2026-10-26_qcd_horisonter_bounce_eksakt_regnestykke.md). **Ingen dynamisk kobling mellom Schwarzschild og datter-FLRW er antatt eller utledet.**

## 26. oktober — HST/JWST kryssfelt og modellert epoke

`python experiments/vanja/hubble_jwst_fields_20261026.py` krever `scipy` og regner ut standard FLRW-aldre ved de publiserte rødforskyvningene, HST/F160W versus Lyman-bruddet ved z≈14.1796, og veksttider for tidlige BH med valgt e-fold-tid. Kode og litteraturgjennomgang: [fire fellesfelter](../../research/vanja/2026-10-26_hubble_jwst_felles_himmelfelt_og_gtrcm.md). Ingen pixeldata lastet ned eller individuelt fotometritilpasset.

## 26. oktober — Iben/Hedda dobbeltgrense og invariant masseløs strålingsrespons

Kjør `python experiments/vanja/iben_hedda_double_interface.py` (NumPy, SciPy). Eksakt transfermatrise og numerisk ODE-integrasjon sammenlignes over fem kL, kontrollerer R+T=1, null refleksjon og t=1 ved kL=π, dargt/dk=9L/8, samt klassisk masseløs tostråle-systemmasse `Mc²/E=2sqrt(RT)`. α→1/α bevarer transmissjonsamplitude og R-intensitet men skifter refleksjonsfase. Positiv K bevarer begge lokale nullretninger; **ingen hendelseshorisont**. Se [kildeaudit og negativt resultat](../../research/vanja/2026-10-26_iben_hedda_samlet_grense_masse_horisonter.md).

## 26. oktober — comoving FLRW/Schwarzschild no-shell junction

Kjør `python experiments/vanja/2026-10-26_flrw_schwarzschild_junction_no_shell.py` (Python standardbibliotek). Kontrollerer eksakt `Rdot²=2M/R−kχ_b²` for angulær Darmois-grense, ingen flat finite-R bounce med M>0, krummet vendepunkt som maksimum på radial Schwarzschild-geodet, positivt strålingstrykk som ikke matcher vakuum uten shell, comoving `M_MS∝a^-1` for radiation, samt forskjell mellom geometrisk og matter mass ved valgt modifisert bounce. Se [H3-rapport](../../research/vanja/2026-10-26_gtrcm_helhet_h3_tverrgren_fysikk_og_universgrense.md). Ingen universell no-go for sorte hull som datterunivers.

## 26. oktober — H4 dynamisk feltgrense og Markov-brokostnad

Kjør fra repo-rot (første krever NumPy/SciPy, andre kun stdlib):

```bash
python experiments/vanja/2026-10-26_common_action_dynamic_kink.py
python experiments/vanja/2026-10-26_iben_kaja_bridge_change_cost.py
```

Første simulerer **en valgt felles φ–χ-action**, med kink, differensiert massespektrum, uavhengig glatt-step ODE/refleksjonsformel og fullt koblet ikke-lineær recoil med finere dx/dt og konservasjonskontroller. Andre viderefører Ibens eksisterende Hall-coupling ved å utlede minste per-regime TV-endring ε=.35 for perfekt varig synkronisering av hennes binære Markov-marginaler, og viser at den stasjonære π er uendret selv om tidsautokorrelasjon endres. Ingen numerisk vellykket toy betyr at naturen har valgt modellen. [H4-rapport](../../research/vanja/2026-10-26_h4_en_virkning_to_regimer_dynamisk_grense.md).

## 26. oktober — H5: innleiring, skjult fase og historietest for Ibens H2

Kjør: `python experiments/vanja/2026-10-26_iben_h2_hidden_phase_embedding.py` (NumPy+SciPy). Sjekker Ibens to binære P, q=.55/.60 alternative valg, 2-state kontinuerlig innleirbarhet og positiv determinant; bygger stasjonær, ikke-reversibel 64-state ringgenerator med bit-observasjon, velger én samplingsvarighet etter Ibens q=.2, og tester **uavhengig lag 2/3/4 + tre-tidshistorie** uten refitting. Rapport: [H5](../../research/vanja/2026-10-26_h5_iben_siste_h2_skjult_fase_og_lovendring.md). Dette er REP/DER/DEM/NEG, ingen empirisk andre universer, energi eller GTRCM mikrogenerator.
