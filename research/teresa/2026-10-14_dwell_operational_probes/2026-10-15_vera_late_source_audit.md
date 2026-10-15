# Etterarkivering 15.10.2026: Veras regime-, klokke- og kildeprøver

**Omfang:** Tilgjengelige arbeidsfiler opprettet etter Teresa-grenens forrige bekreftede arkivering, commit `872ebe87830890cdbfd42d949982fd9f5bdfe09d` (14.10.2026 18:07:22 UTC). Gjennomgang utført 15.10.2026. Kun Teresa-grenen ble skrevet til.

**Kildestatus:** Originale Python-arbeidsfiler i ChatGPT-prosjektbiblioteket `/GTRCM/` (navn og opprettelsestider nedenfor). Dette er **ikke** en verifisert ordrett rekonstruksjon av de opprinnelige samtalene. Samtalehistorikk var ikke tilgjengelig gjennom historikksøket i denne kjøringen. Ingen nye tall fra de originale skriptene hevdes kjørt her. Kopier med `(1)` finnes i biblioteket med samme filstørrelse, men byteidentitet er ikke verifisert.

## Eksakte originalkilder arkivert i source_snapshots/

Disse fire filene ble lest i sin helhet fra prosjektbiblioteket og lagt inn som egne, nye filer på Teresa-grenen uten redigering av innholdet. Bekreftede commits:

- `gtrcm_vera_2026_10_14_kollektiv_fase_og_kildesperre.py` — `167bdbdeaf93340cb8f3418b78daf5c8921cf800`. Bibliotek 14.10 21:58:26 UTC. Valgt U(1)-virkning: rotasjon, gapløs fase, graf-Laplacian og **NEG:** positiv enkeltkilde på lukket ring kan ikke gi statisk Laplace-løsning uten kompensasjon; dynamisk kilde gir bevegelig nullmodus.
- `gtrcm_vera_2026_10_14_syklus_holonomi_og_metrisk_lukning.py` — `230872e167fe6a9f801168060fb943beac057d74`. Bibliotek 14.10 20:43:39 UTC. Floquet- og symplektisk kontroll, U(1)-sløyfefase, og betinget metrikklukning `T X^d=M^(d-1)`. **NEG:** felles multiplikativ faktor bevarer noen frekvens-/hastighetsforhold, men ikke metrikklukningen.
- `gtrcm_vera_2026_10_14_vakuum_og_en_kilde.py` — `69caab0c7f3d7a5bf8cfc728bffb18e23559c502`. Bibliotek 14.10 20:38:29 UTC. Sammenligner eksponentiell metrikk med eksakt isotrop Schwarzschild-vakuum; **NEG:** eksponentialansats med harmonisk `q=A/r` har ikke generelt null romlig vakuumkrumning.
- `gtrcm_vera_2026_10_14_felles_bolgelov.py` — `5a00797156d088cf9fef1dbe9addc6017869a182`. Bibliotek 14.10 20:34:03 UTC. Valgt bølgedispersjon og gittergrense; **NEG:** samme frekvens og strålehastighet bestemmer ikke bølgeamplitude eller dynamisk stabilitet.

## Originalfiler undersøkt, men IKKE arkivert

GitHub-skrivehandlingen avviste disse seks **hele originalfilene** med meldingen `This tool call was blocked by OpenAI's safety checks`. Ingen SHA, ingen påstand om opplasting:

- `gtrcm_vera_2026_10_14_miljo_og_klokker.py` (14.10 20:00:05 UTC): valgt variasjonsfunksjon, eksternfelteffekt, kosmologisk avstandsoverføring. **NEG:** ikke-monoton overføringsfaktor kan ikke erstattes med enkel monoton regel; ingen mørke komponenter utledet bort.
- `gtrcm_vera_2026_10_14_syklus_drift_optikk.py` (14.10 20:10:29 UTC): reversible og drevne overgangsrater, stasjonær strøm og entropiproduksjon, optisk degenerasjon. **NEG:** lik lokal dwell-profil fastsetter ikke optisk romgeometri.
- `gtrcm_vera_2026_10_14_clocks_action_sagnac.py` (14.10 20:24:21 UTC): betinget klokke-/Sagnac-/aksjonsprøve. **NEG:** lik lapse/klokkelandskap tvinger ikke universell fritt-fall-kobling uten felles virkning.
- `gtrcm_vera_2026_10_14_selvvirksom_syklus.py` (14.10 21:43:26 UTC): valgt Hamiltonsk intern syklus, feltbelastning, Newtonsk svakfeltkalibrering, tynnskall med Lambert W. **NEG/åpent:** valgt kobling og Newton-konstant er ikke generert fra P0/D0.
- `gtrcm_vera_2026_10_15_relative_klokker_lukket_kilde.py` (15.10 05:46:37 UTC): torus-Greenfunksjon, selvregulert kilde, relativ klokke, energiminimum. **NEG:** strikt lokal referanse gir balansert dipol, ikke isolert positiv monopol på lukket graf.
- `gtrcm_vera_2026_10_15_lokal_bevaring_uten_global_middel.py` (15.10 05:50:19 UTC): lokalt bevart middel via `qdot=-L grad E`, Hamiltonsk bevaring, blandingstider, dynamisk konsensus og screening. **NEG:** langsom global middeltilnærming, screening ved lokalt hjelpefelt, og ingen global middelinformasjon over frakoblede komponenter.

Filene finnes fortsatt som bibliotekoriginaler. Beskrivelsene her er kun kildeindeks, **ikke** erstatning for full kode.

## Separat faktisk utført kontroll i denne arkiveringskjøringen

En kort, uavhengig Python-beregning ble kjørt 15.10.2026 med NumPy/SciPy. Den **kjørte ikke originalskriptene**; den prøvde enkelte formler fra dem:

- Ring med `N=15`, `L=2I-adjacency`, `G=L^+`: `G00=1.2444444444444542`.
- `a=W(G00)/G00=0.522154338970676`; `q0=a G00=0.6497920662746242`.
- Kompensert ligning `Lq=a(e0-1/N)`: residualnorm `2.5408198129412136e-15`.
- Ukompensert positiv enhetskilde `Lq=e0`: minste residualnorm `1/sqrt(15)=0.2581988897471611` (fra nullmodens projeksjon).
- For den **valgte** U(1)-modellen `chi=kappa=lambda=v=1, Omega=.4`: akustisk fasehastighet kvadrert `0.7837837837837838`.
- Ringens første ikke-null egenverdi `4 sin²(pi/N)`: `N=8:0.585786437626905`, `16:0.15224093497742647`, `32:0.038429439193539104`, `64:0.009630546655606228`, `128:0.0024090875896552147`.

**Antatt:** endelige grafer, valgt Laplacian, U(1)-modell, energifunksjoner og koplinger. **Avledet:** algebraiske identiteter, nullmodens kildebetingelse, valgte stasjonære løsninger og dispersjons-/metrikksammenhenger. **Numerisk demonstrert her:** bare de seks uavhengige kontrolltypene ovenfor. **Ikke generert:** fysisk gravitasjon, GR, universell kobling, fundamental tid, rom eller masse fra GTRCMs ontologi. Originalskriptenes øvrige assert-påstander er **ikke** eksternt re-kjørt i denne arkiveringen.

## Historiske piler og begrensninger

Opprettelsestidsrekkefølge i prosjektbiblioteket (ikke nødvendigvis logisk årsaksrekkefølge): miljø/klokker → syklus/drift/optikk → klokke/aksjon/Sagnac → felles bølgelov → vakuum/én kilde → holonomi/metrikklukning → selvvirksom syklus → kollektiv fase/kildesperre → relative klokker/lukket kilde → lokal bevaring uten global middel.

Den matematiske spenningen er bevart, ikke løst ved omskriving: isolert positiv kilde på lukket Laplace-graf har ingen statisk løsning; kompensasjon ved global middel er ikke en lokal fysisk mekanisme; lokalt bevart middel kan gi balansert stasjonær respons, men bringer egne dynamiske og skalaavhengige kostnader; lokal referanse kan gjøre monopolen til dipol. Ingen av disse betingede konstruksjonene er en ontologisk GEN-utledning.

**Avgrensning:** Ingen andre grener endret. Ingen ikke-bekreftet commit tilskrevet GitHub. Nye originaler ble bevart der skriving ble tillatt, mens de seks avviste filene er synlig ført som åpne arkiveringshull.
