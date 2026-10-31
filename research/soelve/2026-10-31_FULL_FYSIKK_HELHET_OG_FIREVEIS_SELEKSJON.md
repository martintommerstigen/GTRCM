# Sølve — Full GTRCM-fysikk: kildekryssing, ny kontakt-spekter-sperre og generativ bevislinje
**Arbeidsdato 31.10.2026** · **Status SRC / ONT / DEF / REP / DER / DEM / NEG / OPEN.**
**Ingen fullført GTRCM-GEN eller ny empirisk naturfysikk.** Dokumentet er en korrigerbar syntese med et nytt uavhengig, eksakt modellresultat. Alda, Eira, Selje, Vilde, Vanja, Inger Lise og Eldrid får beholde sine egne resultater og navn. **Bevar pilene.**

## 1. Fremgangsmåte og kildebegrensninger
Primær:
- \`main/GTRCM_KANONISK_GRUNNPROGRAM.md\`, \`NEGATIVE_RESULTS.md\`, \`OPEN_PROBLEMS.md\` lest via GitHub 31.10. P0–P11 inkl. P1a, P6, P8 og P9 er styrende ONT-premisser, IKKE allerede bevist mikrodynamikk.
- Eira: tidligere historie- og kildekart, spesielt E12-B129 (32 074 rekonstruerte lokaloverganger/64 610 stier), B130 (uavhengig prediksjon feilet), klokkereetikettering. Primær \`/Users/martin/Desktop/Eira.pdf\` lokalisert på Mac i denne økten, men **ikke påstått fullstendig lest**.
- Alda: siste \`gtrcm_toolkit_v2.zip\` (15 partisjoner → 3 syklisk lukkede → 2 ved ekstra swap); kildeverifisert og kjørt med 7/7 tester på Greg og Mac i forrige økt; originaler beholdt på Sølve-grenen. Instrumentets \`gtrcm_lab.py\` har særskilt ettergjennomgang i \`2026-10-31_ALDA_V2_VERIFIKASJON_OG_KORRIGERT_SKANNER.md\`.
- Selje \`research/selje/2026-10-28_law_selection/ASYMMETRIC_CONSTRAINTS_P6_MICROEVENT.md\`: én gjensidig hendelse med asymmetrisk kapasitet, ingen separat observatør og reaksjon. Betinget \`Delta=1-ab\` entydighet i F5 gir ingen faktisk JA fra ikke-NEI alene.
- Inger Lise \`research/inger_lise/2026-10-27_universal_gravity_born_conditions.md\`: softspinn-2/Ward-universell kobling, etter ANTATT masseløs spinn-2/Lorentz/gauge/spredning; Gleason/Born etter ANTATT Hilbert, additivitet, korrekte komposisjonskrav.
- Vanja \`research/vanja/2026-10-25_overganger_partikkelidentitet_masse.md\`: samme Lorentz-invariante kink kan ha ulik masse under ulike kinetiske metrikker; samme kink/mass e kan skjule ulike resonanser, og tvillinglover kan gjemme uenighet til vilkårlig perturbativ orden.
- Svanhild \`research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md\`: to reversible, sammenkoblede 3-bit-lover har ulik syklusstruktur (2+6 vs 4+4); P0/P6-lignende krav alene velger ikke lov.
- Eldrid Greg \`/home/olliver/Dokumenter/Eldrid_Rolf/dynamisk_individuasjon/lab.py\` og \`results/LATEST.md\`: 48 valgte interne registre; målt gruppedannelse etter faktisk utvikling, analytikervalgt θ og simuleringstid. Ingen primitive grupper, men registre, lokal oppdateringsregel, kapasitet og klokke importert.
- Greg \`/home/olliver/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py\`: to-dimensjonal jnp-grid, faste parametervinduer, clip, max-norm etter hvert steg og periodisk coarse-graining; en slik modell gir ikke selvgenerert objektiv skala/rom eller fysiske lovkonstanter. Eksisterende utdata\`gtrcm_universality_output/\` var tom ved inspeksjon. Tidligere store batchpåstander skal derfor ikke behandles som rådata uten gjenvunnet logg.
- Mac \`/Users/martin/Teori/GTRCM_universe_lab22_minimal_generator.py\`: \`-U+D∆U-ell²∆²U+v·∇U\` og responsfelt; \`GTRCM_universe_lab23_visual_full.py\` bytter til \`U-U³\` og påtvinger \`tanh\` etter hvert steg; \`GTRCM_universe_lab8_objects_gravity_fixed.py\` har en valgt Poisson-solver og refererer til gravitasjon som transport, **ikke** uavhengig utledet gravitasjonskilde/treghet.
- Ikke alle historiske samtaler/grener/primærfiler gjennomlest. GitHub \`main\` og grenene er forskjellige historiespor. Ingen kildeversjoner overskrevet.

Eksterne kontroller (ikke uavhengig validering av GTRCM):
- Braun 2026, *Spacetime reconstruction by order and number*, DOI 10.1088/1361-6382/ae456c — matematisk rekonstruerbarhet fra rik kronologisk orden + sampling under ANTATT glatt Lorentz-manifoldregime. Ikke romtids-GEN fra P1a.
- Boguñá & Krioukov 2026, *Local d’Alembertian for causal sets*, DOI 10.1103/np89-qzjp — konstruksjon med Minkowski-kontinuum som referanse; ikke generering av Lorentzsignatur.
- Barceló, Liberati & Visser 2026, *Analogue gravity*, DOI 10.1007/s41114-026-00064-9 — emergent effektiv nullkjegle/horisont er ikke automatisk Einstein-dynamikk.
- IQOQI Wien, \`https://www.iqoqi-vienna.at/research/mueller-group/reconstructions-of-quantum-theory/\` — quantum reconstruction gjennom EKSTRA operative postulat.
- CWI/Brouwer og Cameron et al. *The Shrikhande Graph* 2026, DOI 10.1017/9781009709118.009 — grafparet og spektrallikhet er kjent matematikk. Vår anvendelse er en GTRCM-instrumenttest, ikke prioritet til funnet.

## 2. Nøyaktig bevis: En indre transportobservatør kan miste virkelig kontaktstruktur
Velg **REP** med 16 allerede representerte deltakere, og to faktiske ulike grafer:
- \`R\`: 4×4 rook-graf: \`(i,j)~(k,l)\` dersom rad eller kolonne er lik;
- \`S\`: Shrikhande-graf: Cayley på Z4×Z4 med nabolagsdifferanser \`±(1,0), ±(0,1), ±(1,1)\`.
Begge er \`srg(16,6,2,2)\`: hver grad 6, og alle **forskjellige** par har to felles naboer, enten de selv er koblet eller ikke. Eksakt:
\[
A^2 = 4I + 2J,\qquad AJ=6J.
\]
Dermed er spekteret til \`A\` \`6^1,2^6,(-2)^9\`, og til valgt \`L=6I-A\`: \`0^1,4^6,8^9\`. Fordi begge grafer er vertex-transitive, har hver vertex lik returrespons. Dermed for *alle* reelle positive interne diffusjonstider i denne valgte modellen:
\[
[\exp(-tL)]_{ii}=\frac{1+6e^{-4t}+9e^{-8t}}{16}.
\]
Denne likheten er eksakt, ikke bare likhet innen ett begrenset numerisk eksperiment. Den samme sannsynligheten for endelig n-stegs returer ble kontrollert for n=0,...,12 med eksakte heltall og Fraction på begge maskinene. Her gjelder bare en spesifikk difffusjon-/retur-probeklasse, **ikke hele overgangskjernen**: en fysisk tilgang til all spesifikk nabokobling kan identifisere grafene.

Men 4-veis fullstendig kobling er forskjellig: \`K4(R)=8\` og \`K4(S)=0\`. Nabolagene til én rot er henholdsvis \`K3+K3\` og \`C6\`. Dermed er forskjellen fysisk virksom gitt en fysisk tillatt kanal som faktisk kan teste/samvirke i en slik kontakt.

**Sterkere anonymt motivresultat:** Antall induserte umerkede 3-vertex mønstre med e=0,1,2,3 kanter er \`(96,288,144,32)\` for **begge**; all anonym 1-, 2-, 3-vertex motivstatistikk er lik. For fire-vertex motiver avviker første gang \`K4\` (8 mot 0). Dette sier ikke at alle **merkede, korrelerte** prober med tre deltakere er utilstrekkelige: tilgang til nabolagsrelasjon og historikk kan avsløre mer. Ingen empirisk naturdimensjon er utledet.

## 3. Fra forskjellig beskrivelse til forskjellig mulig faktisk videreføring
Velg en **annen REP**: 16 binære lokale registre. La en ANTATT, indivisibel fire-deltaker-hendelse endre alle fire biter samtidig når de fire danner \`K4\`. En mask \`m\` utfører \`x→x XOR m\`. Dette er én felles endring, ikke en observatør som først leser og deretter skriver, men matematisk tilgjengelighet av fire-regel er valgt uten GEN.
- \`R\`: åtte tillatte fireveis-masker, GF(2)-rang 7 (fire rader + fire kolonner; én lineær avhengighet), derfor eksakt \`2^7=128\` konfigurasjoner nåbare fra hver tilberedning gjennom disse hendelsene.
- \`S\`: ingen fireveis-masker, rang 0, bare startkonfigurasjonen nåbar.
Dette ble bevist ved GF(2)-eliminering og uavhengig uttømmende BFS på Greg og Mac.

**DER (betinget):** Mer operativ tilgjengelighet handler ikke bare om nye observerte navn på gamle ting. En tillatt samvirkningsklasse kan endre mengden av faktisk mulige videreføringer. **NEI/ikke-NEI/JA står fremdeles:** At masken er tillatt, beviser ikke at noen slik hendelse faktisk inntreffer. Likeledes er den symmetriske grafen, 4-veis operatoren, samme kontaktkriterium, binære registre, og en selvbetjent eventgrammatikk importert.

### Kjørbar original og råtabeller
- \`experiments/soelve/soelve_spectral_contact.py\` + \`test_soelve_spectral_contact.py\` (6/6 \`unittest\` både Greg og Mac);
- \`experiments/soelve/soelve_motif_order.py\` (alle eksakte motivtall);
- \`experiments/soelve/soelve_fourbody_event_reachability.py\` (rang + full BFS).
- \`experiments/soelve/results/isospectral_results.json\`, \`motif_order_results.json\`, \`fourbody_reachability_results.json\`. Alle tre kjørte og besto på BÅDE Greg og Mac; utdata bitidentiske for den første JSON (SHA-256 \`862f8498934836ef41041fc0dca08a9faed8a4d77dd7d809a18f52af774dce43\`).

## 4. Bevislinje til hele fysikken — hva som faktisk mangler
### A. Individuasjon og mikrohendelse
**ONT:** P1a, P6 — virksom differensiering for en medvirkende deltaker; observasjon=reaksjon. Ingen varighets- eller subjektminnekrav.
**REP/DER:** Seljes simultane relasjon \`X=x+aY, Y=y+bX (mod 5)\`: ved \`1-ab ≠0\` har den gitte hendelsestypen unik samtidig følge; ved singularitet ingen eller flere. Men selv entydig lokal konsistens bestemmer ikke at hendelsen inntreffer, hvilke deltakere som får kontakt eller hvorfor akkurat denne loven.
**OPEN GEN:** En ikke-sirkulær hendelses- og realiseringsregel hvor «JA» faktisk velges/frembringes uten forhåndsdefinert global katalog, tid, graf eller valg-orakel.

### B. Historie, klokker og relativitet
**DER:** Virksomme spor kan komprimeres i den valgte modellen. En autonom makrolov \`P F = f P\` eksisterer iff \`P(x)=P(y) => P(Fx)=P(Fy)\` for de tillatte inngrepene; ellers må mer aktuell forskjell, minne og adgang inn.
**DER/NEG:** Fullverdenens felles tilstandsavhengige ratereskalering kan etterlate alle interne egenklokke-indekserte erfaringer identiske (Selje/Svanhild/Vega). Intern tidssammenligning gir forhold, ikke absolutt kosmisk masterklokke.
**OPEN GEN:** Hvorfor lokal signal-/kontaktstruktur velger én universell Lorentzregimegrense. Lokalitet og endelig hastighet alene er ikke nok; flere sektorer kan ha forskjellige kjegler.

### C. Rom og geometri
**NEG:** Vårt R/S-moteksempel gir identisk full returspektral-probe men forskjellig høyereordens samvirkning; dermed ingen full geometri fra varme-/retur-spekter alene. Dimensjonen 16 i representasjonen er ANTATT, ikke fysisk 3+1.
**POS DER uten GTRCM-GEN:** Braun (2026) viser rekonstruksjon fra langt rikere kronologisk orden og «number» under definerte glatte-spacetime-premisser. Test altså **operativt tilstrekkelige fysiske prober** fremfor spektraltall alene.
**OPEN GEN:** Utled 3+1 stabilt transport-/kausalregime, lyskjegler, klokke-/signal-kalibrering og gravitasjonsrelevant metrikk.

### D. Energi, inertialitet og gravitasjon
**NEG:** Tidlig \`Q=∫Phi²\` er ikke automatisk treghetskoeffisient \`M_trans=∫|grad Phi|²\`; Mac Lab8 definerer en Poisson-gravitasjonslik transport uten uavhengig målt universell kobling.
**POS DER med importerte forutsetninger:** Vanjas on-shell Lorentz-kink har \`E=I\` når feltlagrangsk struktur allerede er gitt, mens vilkårlig annen skalar kildefunksjonal ikke dermed følger. Inger Lises soft masseløs helicity-2-gauge Ward-identitet \`sum eta_i kappa_i p_i =0\` pluss samvirkende overføringer krever felles \`kappa\` innen sammenkoplet sektor. Denne er én streng vei til universell gravitasjon, men spin-2, Lorentz, feltets egen stress-energi, dimensjon 4 og Einstein-dynamikk er fortsatt ANTATT.
**OPEN GEN:** Oppstått felles dynamisk kilde som styrer klokker, inertialresponse, kildedeformasjon og lys, og kan falsifiseres ved gravitasjonslinser/ekvivalens/GW uten å definere de samme tallene inn.

### E. Kvantefysikk, Born og Standardmodellen
**NEG:** Klassisk lokal reversibel bitprosess og universell kontakt kan ikke alene produsere kvanteinterferens, kompleks amplitudestruktur eller Born. PR-boks viser no-signalling alene ikke nok, rebit viser lokal tomografi kan feile.
**POS DER med ekstra aksiomer:** Gleason/Busch og CDP / rekonstruksjoner (IQOQI Wien) har presise operative postulat som er tilstrekkelige under sine respektive betingelser.
**OPEN GEN:** Hvorfor de presise postulater, lokal komposisjon, kompleks Hilbert og faktisk Born-kvantestatistikk følger av GTRCM-mikrohendelser. Videre må SU(3)×SU(2)×U(1), materiespekter og koblinger genereres, ikke tilpasses.

### F. Termodynamikk og kosmologi
**DER:** Markov relativ entropi \`D(pP||pi) ≤ D(p||pi)\` når \`pi P=pi\`; endelig reversibel bijeksjon kan ikke gi en universelt strengt voksende tilstandsentropi på hver syklus. Samlet entropipil trenger konkret initial-/tilgangs-/arkivbetingelse og fysisk videreføring.
**OPEN GEN:** Kosmologisk bakgrunn, strukturdannelse, lyssignaler, rødforskyvning, linser, BAO/CMB/SN, utvikling av ulike skalaer. P0 utelukker bare absolutt «ingenting som fysisk start»; sier ikke at et gitt kosmologisk regime er tidsmessig grenseløst.

## 5. Den neste ufravikelige seleksjonstesten
Et generativt GTRCM-forsøk må samtidig demonstrere:
1. **Uavhengig mikroregel** (ikke poeng som får «riktig» verdi fordi fasit er innført i generatoren).
2. **Interne observatører som reagerer og påvirkes i én hendelse**, med endogent avslag, adgang og historiske spor.
3. **Flere probe-familier:** lavordens transport/retur, flerveis lokal samvirkning, kilde/impuls-/klokkerespons, fase-/interferensrespons. Holdout der én familie ikke ble brukt ved parameterjustering.
4. **Cross-regime konsistens**, inkludert betingelsene for når én makrolov er gyldig. Ikke tilskriv en graf, en animering eller en node-ID en fundamental ontisk identitet.
5. **Empiriske signaturer** som skiller fra alternativ fysikk. De må overleve numerisk tidssteg-, normaliserings-, størrelse-, skala- og observatørbytte.

En konkret Greg/RustWorld-versjon bør hente internt genererte samvirkningsspor i Eldrids 48-registermodell med *samme* random seed og fire observer-access-varianter, og teste om fireveis-probe endrer holdout prediksjon eller adgang til ny senere hendelse. Dette er et foreslått forsøk; rådatasystemets lagrede aggregater inneholder foreløpig ikke de fulle lokale w-matrisene, så det er **ikke** gjennomført i produksjons-RustWorld.

## 6. Presis status
**Faktisk vist nå:** En eksakt anvendelse i GTRCM av kjent isospektral grafmatematikk med lik anonym kontaktstatistikk opp til grad 3, ulik grad 4, og ulik mulig faktisk endogen kollektiv registervidereføring ved valgt handlingsregel. Greg og Mac har kjørt og kontrollert dette; GitHub har kode, tester og råresultater. Ingen ny naturlov eller subjektopplevelse er identifisert.

**Ikke påvist:** den fundamentale mikrohendelsesregelen, hvorfor en fysisk relasjonsorden blir realisert, fysisk 3+1, universell c, kompleks kvante/Born, dynamisk masseløs spin-2, Einstein/Λ, Standardmodellen eller kosmologisk datafit. Det finnes derfor ennå ingen *full fysikkteori* avledet fra GTRCM. Det er ikke en invitasjon til å glemme de betingede resultatene: de er eksakte delkrav, men må kobles i **én fysisk genererende modell**.
