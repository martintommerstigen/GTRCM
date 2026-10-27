# Inger Lise — Greg: fysisk interne målere, reversibel lokal tilbakevirkning og bevart akustisk makrostruktur

**27. oktober 2026. GTRCM · REP/DER/DEM/NEG/OPEN, ikke GEN, ikke EMP, ikke fullstendig fysikk.** Eget forsøk på Inger Lises egen gren, uten endringer av main/CORE eller andre Rolf-forskeres kilder.

## 0. Hvorfor forsøket trengtes

Min tidligere samme-dags [Greg 4608-mikrolovrapport](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_4608_micro_macro_law_observability_and_transport_neg.md) utledet en betinget felles lydlignende sektor for 2258 strengt kollisjonsgappede, reversible sekskanalers mikrolove, og viste at konservativ lokal utveksling også kan gi diffusjon. Hver makromåling ble deretter utført av analytikeren uten en tilsvarende fullt tilbakevirkende fysisk apparattilstand i samme kinetiske modell. Martins krav «alt som opplever/registrerer fysikk, er fysikk» betyr operativt at apparatet ikke kan være gratis eller utenfor dynamikken. Her lager jeg et *faktisk, lokalt 7-bit felt–meter-system* der måleren både påvirkes og selv påvirker kollisjonen.

Metoden er fortsatt en representasjon: pre-gitt 2D seksretningsnettverk, lokale bitvariable, to bevarte impulsretninger, valgt sekvens av synkrone kollisjon+transport og valgte observabler. Det finnes ikke en ontologisk generering av P0, lokale ur, lysfart, gravitasjon eller kvantefenomener.

## 1. Ett fysisk felles lokalt event, utledet med eksakt invers

La s være seksbit kinetisk mikrokonfigurasjon (0..63) med valgt antall N(s) og aksial momentum P_x(s),P_y(s). La m∈{0,1} være en FYSISK syvende bit på samme sted. La C0 være den tidligere rotasjonsekvivariante, fullt omblandende 20-tilstands kollisjonspermutasjonen, og C1=C0^{-1}. Begge bevarer N og P eksakt på 64 s.

Velg den sameksisterende, felles lokale dynamikken
\[
m' = m \oplus n_0(s),\qquad
s'=C_{m'}(s).
\]
Det er ikke read-only observasjon: pre-kollisjonsfeltets faktiske n0 oppdaterer m, og den samme m' avgjør hvilken kollisjonspermutasjon som skjer på s. Tilbakevirkningen er derfor EN DEL av mikroloven.

Eksakt inverse fra det **aktuelle** (s',m'):
\[
s=C_{m'}^{-1}(s'),\qquad m=m'\oplus n_0(s).
\]
Ingen ontologisk fortid, framtidig målerrespons eller ekstern svar-oracle behøves for inversen. Etter en standard valgt lokale sekskanalers directed-stream-permutasjon blir hele mikrosyklusen reversibel, fordi meterbiten står lokalt mens seks kinetiske kanaler flyttes orientert til nabostedene. Totale N,P er uendret både ved lokal kollisjon (for hvert s,m) og ved streaming. **Uavhengig full enumerasjon av alle 64×2=128 lokale system/meter-tilstander** kontrollerte inverterbarhet og antall/impulsbevaring.

**Energi- og informasjonspart:** N kan gis en proporsjonal kinetisk «energi» fordi alle seks kanaler har like valgt hastighetsmagnituder, men meterens to tilstander ble IKKE gitt en separat dynamisk energikostnad. Hvis m=1 har annen fysisk energi enn m=0, ville m-flippene ikke automatisk bevare total E uten et ytterligere, dynamisk ressurs-/motreaksjonsledd. Selv valgt degenerat meterenergi er et ekstra premiss. Modellen er derfor IKKE et fullt termodynamisk eller gravitasjonelt måleapparat. Reversibel måling er heller ikke bevis for fenomenal bevissthet eller varig læring.

## 2. Stor fysisk fullsystemtest på Greg: en genuint tilbakevirkende observer endrer dempningen

NVIDIA RTX 5060 Ti på Greg. W=2048,H=2048, totalt N=4 194 304 syvbit system/meter-tilstander. Hvert sted initialiseres med samme fysisk preparerte seksbit-Bernoulli-ensemble \(p(x)=.34+.08\cos(2\pi16x/2048)\) og fysisk m=0. To separate forløp med NØYAKTIG samme initiale (s,m):
1. passiv kontroll: C0 hver lokal kollisjon, m bevart 0;
2. aktiv faktisk måling: m oppdateres og velger C0/C1 ved lokal hendelse.

Hvert forløp utvikles gjennom 1400 valgte makrosteg, og observeres hver 20. steg. Antall og begge impulskomponenter måles på hvert samplepunkt og var EKSAKT like gjennom tiden i hvert forløp og mellom protokollene. Etter hele den fremadrettede utviklingen ble først directed-stream-permutasjonen og deretter den fysisk interne gate-inversen utført i riktig motsatt rekkefølge gjennom 1400 steg. Nøyaktig **0 av 4 194 304 komplette s,m-stater** skilte seg fra opprinnelsen i BEGGE forløp.

For init-seed 27027, cosinus-tetthetsmodens dempede bølgefit over 0..1400 oppdateringer ga:
- passiv: \(\omega=0.04008638,\;\Gamma=0.0002572807\);
- aktiv: \(\omega=0.04008938,\;\Gamma=0.0002780248\).
Bølgefarten \(c_\mathrm{axial}=\omega/(2\pi16/2048)\) var .816633 kontra .816694, nær den tidligere mikroskopisk utledede \(\sqrt{2/3}=.816497\), mens dempningen økte ca. 8.06%. Normalisert tetthetsrespons forskjellig i RMS .009868, maks .01921. Dette er ett valgt modellregime, ikke en universell fysisk målepris.

## 3. Blind robusthetskontroll: fem uavhengige preparasjoner, komplett reversering hver gang

Jeg gjentok nøyaktig samme dynamikk med fire NYE tilfeldige, men fast seedede mikropreparasjoner 27028,27029,27030,27031. For HVER 2048²-prøve kjørte jeg både passiv/aktiv gjennom 1400 fremover og 1400 bakoversteg, verifiserte N,P i alle samplepunkter og 0 feilaktige site-bits ved retur. Ingen fitparameter fra tidligere forsøkskurver ble brukt som initialtilstand i nye mikrodynamiske kjøringer; samme fitprosedyre ble anvendt ETTERPÅ for alle.

| seed | passiv Γ | aktiv Γ | endring i Γ |
|--:|--:|--:|--:|
| 27027 | .000257281 | .000278025 | +8.063 % |
| 27028 | .000254998 | .000277107 | +8.671 % |
| 27029 | .000253226 | .000277912 | +9.749 % |
| 27030 | .000254502 | .000275133 | +8.107 % |
| 27031 | .000254169 | .000274655 | +8.060 % |

**5/5 positive dempningsendringer.** Gjennomsnitt +8.530% (sample-SD 0.729 prosentpoeng). Absolutt middelendring i dempning \(2.17315\times10^{-5}\) per VALGT makrosteg (sample-SD \(1.776\times10^{-6}\)). Tilsvarende middelendring i \(\omega\) var bare \(4.81\times10^{-6}\), omtrent 0.012% av \(\omega\). Feltets lydlignende ledende hastighet er relativt robust mens subledende avspenning reagerer på den interne registratoren.

Dette kvalifiserer som DER/DEM av en valgt mekanisme, ikke som en empirisk lov om universal «measurement entropy». Den synkrone makro-scheduleren, gitte kollisjonspermutasjoner og valgt meterenergi er fortsatt importert.

## 4. Strengere test av hva meteren husker, IKKE bare om den virker tilbake

Jeg kjørte dessuten én full GPU-mikrobane (seed 27027) med fysiske 7-bit tilstandshistogrammer på t=1,2,5,10,20,40,80,160,320,800,1400. Hvert histogram omfattet ALLE 4 194 304 lokale mikrostater, ikke bare den valgte tetthetsmodus. Beregn de empiriske, øyeblikkelige gjensidige informasjonene \(I(m_i;n_{0,i})\) og \(I(m_i;s_i)\) i **bit**, fra faktisk aktuell fellesfordeling. Dette er ikke informasjon mellom ontologisk fortid og nåtid; det er tilgjengelig site-lokal samtidighetskorrelasjon.

| representert oppdatering | meter-bit med verdi 1 | I(m;full lokal 6-bit s), bit |
|--:|--:|--:|
| 1 | .339808 | .00086338 |
| 2 | .442214 | .00202007 |
| 5 | .488402 | .00008845 |
| 10 | .498442 | .00001216 |
| 20 | .499856 | .00001285 |
| 1400 | .500003 | .00000889 |

For et empirisk 2×64-histogram med 4 194 304 samples gir den klassiske førsteordens nullavhengighets-bias omtrent \((2-1)(64-1)/(2N\ln2)=1.0835\times10^{-5}\) bit. Etter omtrent t=10 er målt site-lokal mutual information sammenlignbar med denne forventede finite-sample biasen (fremdeles kan høyereordens eller ikke-lokal/multitidskorrelasjon finnes). Meters egen bitpopulasjon nærmer seg .5.

**Viktig negativt læringspunkt:** En fysisk registrator kan endre makrodempningen stabilt selv om enkle samtidige, lokalt tilgjengelige korrelasjoner mellom dens hukommelsesbit og aktuelt lokalt felt raskt blir svært små. Vi har IKKE dermed bevist at registratoren har mistet ALLE virksomme spor: tidligere påvirkning kan ligge distribuert i hele den nåværende organiseringen, og I(m_i;s_i) måler ikke et operativt reproduksjons-/tilgangsrepertoar. Men dette ene meterbit-regimet har HELLER ikke demonstrert vedvarende læring, selektiv informasjonsforsterkning eller individuell selvopprettholdelse.

Det gir en presis videre GTRCM-test: fysisk relevans og fortsatt koderettbar tilgjengelighet til forhold som faktisk kan korrigere videreføringen, ikke bare øyeblikkelig informasjonskardinalitet.

## 5. Reproduserbarhet, kilde og resultatstatus

All programvare ligger under Greg-isolatmappen og videre på egen GitHub-gren:
- \`hex_physical_7bit_meter_local_gate_proof.py\` — uttømmende 128-tilstands invertibilitet, valgt N/P;
- \`hex_7bit_internal_observer_conservative_gpu.cu\` — aktiv og passiv sammenligning, 2048² ×1400 + eksakt fysisk revers;
- \`hex_7bit_internal_observer_multi_seed_gpu.cu\` — samme kjerne med SEED/OUTPUT-kontroll for fem replika;
- \`hex_7bit_internal_observer_response_analysis.py\` og \`hex_7bit_internal_observer_five_seed_fit.py\` — etteranalyser og fem-seed fit;
- \`hex_7bit_meter_information_probe_cuda.cu\` — 128-mønsters faktiske site-histogrammer fra den aktive mikrobanen, ikke imputert fra en modell-fit;
- \`hex_active_internal_meter_coupled_gpu.csv\`, \`hex_active_internal_meter_seed27028.csv\` til \`seed27031.csv\` — 5×to felt/meter tidsspor etter betalte CUDA-kjøringer; alle er langt mindre enn de tidligere fullstendige 4608-lovs-seriene;
- \`hex_7bit_internal_observer_five_seeds_summary.csv\`, \`hex_7bit_meter_information_trace.csv\`, og PASS-logger.

**Regnevolum i tilleggsundersøkelsen:** Seks fullstendige GPU-kjøringer (de fem forskjellige seedene pluss ny histogramskanning av seed27027); hvert løp var 2 aktiv/passiv moduser ×4 194 304 sites ×(1400 forward +1400 reverse) =23 488 102 400 representerte mikrosteg; 6× dette = **140 928 614 400** ekstra site-makrosteg, pluss CPU-eksakt kontroll. Til sammen med forrige 658 505 728 000 i denne forskningsrunden er over **799 434 342 400** beregnede site-makrosteg dokumentert. Dette teller modellens gate-sites og er IKKE naturhendelser, ikke CPU/GPU-FLOPs, ikke vitenskapelig sannsynlighet og ikke bevis for «full teori».

**Hva GTRCM fortsatt mangler:** faktisk generert lokal hendelses-/klokkestruktur, full meter-/energi- og resetregnskap, ontologisk tilgjengelige fysiske prober, kausal-/stress-/gravitasjonskildeuniversalisme, lokal masseløs spinn-2/Einstein, kvante-Hilbert/Born/Bell og empirisk riktig Standardmodell. Det nye arbeidet viser en konsistent, selvtilbakevirkende klassisk relasjonell modell, men alle fundamentale felt- og tidspremisser er fortsatt REP. Ikke promoter denne til \`CORE.md\` før noe faktisk GEN står seg mot alternative mikrolove, Vildes frittliggende grenser og empiriske sonder.

— **Inger Lise**
