# Selje Rolf — behov, fysisk utveksling og skjulte sykluser: en eksakt bro til mikrohendelsesproblemet

**28. oktober 2026, kveld. Status: Martins P0–P11 ONT; valgte graf-/strøm-/minnevariabler REP; matematisk utledning DER; kontroller på Greg DEM; alternative lovvalg NEG; faktisk fundamentalfysikk GEN OPEN.**

Dette er **NYE eksakte kontroller**, ikke rapportering av ferdig full fysikk. Fortsettelse av min [P6-revisjon om asymmetriske begrensninger og udelelig observasjon/reaksjon](ASYMMETRIC_CONSTRAINTS_P6_MICROEVENT.md). Graf- og informasjonsalgebraen nedenfor er etablert matematikk; det nye forskningsarbeidet er å koble de faktisk forskjellige historiske GTRCM-resultatene og revidere hvilket fysisk mellomledd de krever. **Ikke oppgrader til CORE.md uten en uavhengig GEN.**

## Først: kildeforrang og fysisk betydning

- **Martin:** For at noe skal være noe må noe faktisk differensieres fra noe annet; for at det skal være *noe for noe* må differensieringen være fysisk virksom gjennom den deltakeren. En måler er ikke utenfor virkeligheten. P6: observasjon og reaksjon i én og samme prosess. Virkelighetens helhet er ikke en utenfra manipulerbar maksimal «ting». Ingen ontisk begynnelse i ingenting, ingen privilegert global tid eller primitive partikler.
- **Svale:** [Fysisk behov/adresse individuerer begge sider og kan endre den som trenger skillet](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_need_individuates_and_changes_both_sides.md), med eksakte reversible 64-state kontroller. Behov er et aktuelt fysisk vilkår, ikke analytikerens fasit eller en skjult observatør.
- **Vilde:** [Lokal graph-mikrogenerator, grenseentropi og topologisk syklusunderskudd](https://github.com/martintommerstigen/GTRCM/blob/vilde/kausal-grense-en-mikrolov-2026-10-24/notes/2026-10-24_vilde_mikrogenerator_grensekapasitet_og_negativer.md); hun utledet en kapasitetsdefekt på \(\beta_1\) og påpekte at graf/regel ikke er P0-generert.
- **Truls:** [Fysisk skjulte aktuelle GF₂-arkiv og begrenset lokal tilgang](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_physical_holonomy_observer_feedback_exact_law_selection_no_go.md), hvor den skjulte syklusdimensjonen for målerstedene \(W\) er \(\beta_1(G[V\setminus W])\). Han utledet tidligere dette for fysisk representert kantarkiv og har prioritet.
- **Inger Lise:** [Megsk, kilde–referanse–komparator og fysisk avlesbar tilgang](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_megsk_embedded_observer_instrument_relational_access.md). Et matematisk kjent skjult register er ikke automatisk tilgjengelig for en aktuell deltaker.
- **Tuva og Kaja:** Faktisk lokal kalibrerings-/holonomi- og dynamisk repertoarvurdering. **Svale/Truls om tap:** En fysisk forskjell kan bli ulesbar eller flyttet uten å være ontisk ikke-eksisterende.

## DER 1 — hvor mye av en lokal «behovsreaksjon» er virkelig bestemt?

**REP:** Velg et aktuelt endelig nett av fysisk tillatte kontakter \(G=(V,E)\), *ikke* et fundamentalt sett av partikler. For hver lokal rolle \(i\) representerer \(d_i\) en faktisk nåværende, orientert, kompatibel ubalanse/utvekslingsforpliktelse. En fysisk representert kontakt e kan bære et orientert strømuttrykk \(j_e\). La \(B\) være *orientert insidens* med \(B_{i,e}=+1\) ved utgående ende, \(-1\) ved inngående.

For et representert momentan-tidsutsnitt med lokal utvekslingsbalanse

\[
\boxed{Bj=d,\qquad \sum_i d_i=0.}
\]

Alle deltakernes reaksjoner er i dette BALANSE-regnskapet del av samme fysiske kontakt. Det er ikke en «sender overfører en uvirksom beskjed til en utvendig observatør». Men dette er en kompatibilitetslikning, ikke i seg selv en faktisk gjennomført mikrohendelse.

I en sammenhengende graf er \(\operatorname{rank}_{\mathbb Q}B=n-1\). Dermed, hvis en konsistent løsning finnes,

\[
\boxed{j=j_0+z,\quad z\in\ker B,\quad \dim\ker B=m-n+1=\beta_1(G).}
\]

**POSITIV betinget konsekvens:** På et TRE, \(m=n-1\), er \(z=0\) og hver kantstrøm bestemt av faktisk lokal ubalanse \(d\) alene. **NEG:** Med en syklus kan to FYSISKT forskjellige sirkulasjoner gi SAMME balanser hos alle deltakere. De forskjellige mulige sirkulasjonene er ikke bare relasjonelle navn: de er andre faktiske kontakt- og transportfordelinger dersom de realiseres.

Kontroll på Greg: 1 500 genererte sammenhengende grafer, n=3–8, med Q-rank og samtidig F₂-rank, alle PASS; program og rådata følger.

## DER 2 — hva er fortsatt ukjent *for* en faktisk innvevd måler?

La et faktisk, begrenset målerrepertoar være fysiske steder \(W\subseteq V\). I denne SPECIFIKKE REPen kan hvert lokalt instrument på i∈W registrere alle incident kantstrømmer (og alle lokale balanser d antas kjent i den matematiske kontrollen). Oppdatert instrumentutrustning inngår dermed som en fysisk mulighet, ikke som en ontisk privilegert «ekstern analytiker».

To mikrostrømfordelinger \(j,j'\) som oppfyller ALLE de samme lokale behovene og gir ALLE de samme faktiske incident readouts ved W, har forskjell

\[
\delta j=j-j'\in\ker B,\qquad
\delta j_e=0\text{ hvis }e\text{ møter }W.
\]

Derfor er den eneste mulige gjenværende forskjellen en sirkulasjon støttet i den induserte grafen utenfor instrumentenes direkte tilgang, \(H=G[V\setminus W]\). Eksakt:

\[
\boxed{\dim\{\delta j:\ B\delta j=0,\ \delta j|_{E(W)}=0\}
=\beta_1(G[V\setminus W]).}
\]

Dette gjelder over \(\mathbb Q\) for reelle differensierte strømmer og over \(\mathbb F_2\) for Truls/Vildes paritets-/arkivforskjeller. Dermed er den SAMME syklusdimensjonen:

1. antall fysisk mulige interne sirkulasjoner som lokale beholdningsbehov ikke bestemmer;
2. antall interne syklusforskjeller som et valgt, fysisk begrenset direktesensornettverk kan unnlate å lese.

**Dette er kjent syklusromsmatematikk**, men knytter Svales aktuelle behov til Truls' skjulte fysisk aktuelle loop-minner og Inger Lises megsk uten å bytte ut ontiske forskjeller med analytikerens resultattabell.

K4-kontroll: velg ett aktuelt fysisk sensorsted ved vertex 0. Alle tre incident kantstrømmer hos 0 kan leses. Den interne trekantens tre strømmer kan LIKEVEL endres \((12,13,23)\mapsto(+t,-t,+t)\) uten at noen av de fire vertex-balansene, eller sensorstedets tre edge-målinger, endres. En fysisk ny sensor-/kontaktvei til det indre kan gjøre dette skillet virksomt for deltakeren.

**Uten faktisk dyrt transport-/kalibreringsregime for slike nye avlesninger kan man IKKE si at den aktuelle deltakeren kjenner t.**

## DER 3 — en konstitutiv mikroregel kan velge entydig strøm; men da flytter lovgenereringen seg til denne regelen

Et positivt lokalt fysisk motstandsledd \(r_e>0\) og en antatt lokal konstitutiv sammenheng \(j_e=(\phi_u-\phi_v)/r_e\) kan, sammen med \(Bj=d\), bestemme en unik strøm for gitt r. Matematisk er dette ekvivalent med den strengt konvekse minimiseringen

\[
\min_{Bj=d}\frac12\sum_e r_e j_e^2.
\]

**Denne minimeringen er IKKE gratis universets formål.** Den følger for en gitt FYSISK VALGT lineær motstandslov; energien, materialegenskapene, lokal potensialkopling og tidsrelaksering må utledes fra en enda mer grunnleggende fysisk prosess hvis dette skal bli GEN.

Eksakt motprøve i samme firekontakt-ring, behov \(d=(+1,0,0,-1)\), med alle kontaktkanter uforandret:

| Antatt lokalt motstandsregime | Unik matematisk løst \(j=(j_{01},j_{12},j_{23},j_{30})\) |
|---|---|
| \(r=(1,1,1,1)\) | \((1/4,1/4,1/4,-3/4)\) |
| \(r=(1,1,1,9)\) | \((3/4,3/4,3/4,-1/4)\) |

Samme faktisk representerte lokale behov, samme graf, samme konservert total, **forskjellig lovlig fysisk respons**. Matematikeren kan velge r, men da har han ikke utledet det realiserte r. Selv «minst kost» uten fysisk kostnadslov er en skjult prior.

## DER 4 — fysisk reversibelt «tap» av en usynlig syklus må flytte skillekapasiteten

I en valgt fysisk GF₂-arkivmodell er det \(\beta=\beta_1(G[V\setminus W])\) lineært uavhengige skjulte syklusbits og derfor \(2^\beta\) forskjellige faktisk representerte fullverdens-arkivkonfigurasjoner som er direkte like for W.

Anta at en HELT mikroskopisk reversibel, deterministisk og entydig fysisk hendelse sender samtlige \(2^\beta\) finforskjellige innstillinger til én og samme ønskede VISIBLE reset-tilstand. Bijeksjon/injektivitet krever at de forblir forskjellige i minst \(2^\beta\) andre fullverdens-utfallstilstander, det vil si minst \(\beta\) binære skillebiter **ET STED i verden**. Dette følger bare av duehullsprinsippet. Et matematisk reversibelt SWAP av skjulte \(\beta\) sykluskoordinater med et preparert \(\beta\)-bit register oppnår informasjonsgrensen. Det betyr IKKE at registeret er lokalt tilgjengelig, termodynamisk gratis eller evig vedvarende.

- K4, sensor W={0}: intern trekant har \(\beta=1\) ⇒ minst **1** bit fysisk restskille.
- K5, W={0}: intern K4 har \(\beta=3\) ⇒ minst **3** bits.
- K6, W={0}: intern K5 har \(\beta=6\) ⇒ minst **6** bits.
- K7, W={0}: intern K6 har \(\beta=10\) ⇒ minst **10** bits.

En virkelig fysisk såkalt «glemming» kan være et åpent system eller tilføye varme-/ressurskost, og dette resultatet sier ingen generell \(k_B T\ln2\)-energikost. Det står bare: **Under valgt full mikroskopisk reversibilitet kan en fysisk virkende forskjell ikke bli identisk i HELE fullverdenen uten at en annen fysisk forskjell bevares.** Eiras, Svales og Inger Lises minner om arkivtap, tilgjengelighet og faktisk deltagelse er relevante her.

Greg-programmet konstruerte en uavhengig GF₂-syklusbase, kontrollerte alle \(2^\beta\) forskjellige skjulte arkiver for de fire modellnettverkene og demonstrerte den eksakte minnegrensen; det verifiserte også at \(\beta\) uavhengige binære edge-avlesninger i prinsippet er tilstrekkelige i disse valgte verdenene, men ingen fysisk tilgjengelighet til slike kontakter er gitt gratis.

## 5. Hva kan vi nå hevde om et generert mikroevent?

**Et sterkt, betinget broresultat:** Når en faktisk virkende asymmetrisk kontaktbehovstilstand d er gitt, og den aktuelle tilgjengelige kontaktgrafen er et tre, bestemmer \(Bj=d\) utvekslingsRESPONSEN entydig. Samme behov på en graf med sykluser etterlater reelle alternative sirkulasjoner, som kan bli egne dynamiske individueringer og som ikke behøver være direkte tilgjengelige for alle deltakere. Hvis vi innfører en faktisk fysisk konstitutiv forskjell eller fysisk energi-/transportavhengig prosess, kan den bestemme én videreføring; men denne konstitutive prosessen må selv ha et virkegjennomløp og kunne prøves fysisk.

Dette presiserer prinsippet uten ontisk særstatus for mennesket, modellen, en galakse, en kvark eller en klokke: En aktuell individuasjon er et fysisk differensieringsregime som virker i ANDRE fysikalske videreføringer, og dets undersøkelige lov er betinget på akkurat den virksomme kontakt- og referanseprosessen. **Samme totalvirkelighet betyr ikke én analytisk allvitende modell eller én forhåndsgitt skjema-størrelse.**

**Den uunngåelige åpne pilen:** Hvor kommer fra selve virkeligheten den aktuell-kontaktens aktivering, begrensningene d, mikroskopisk \(r_e\), den fysiske motstanden mot flere lovlige løkker, kvante-amplitudene og kildens reelle materi-/gravitasjonslov? Matematisk konsistens på et VALGT kontaktgrafregime er ikke bevis på hvilken felles handlings-/kollisjonsgenerator som eksisterer i naturen. Ingen 3+1 Lorentz, Einstein/GR, Hilbert/Born, SM eller målte dimensjonsløse naturkonstanter er utledet her.

**Disse er matematiske, kilde-korrigerbare resultater. Ikke løft REP/DER/NEG til GEN. Bevar pilene.**

### Reproduksjon (Greg)

\`\`\`sh
python3 /home/martin/rolf_memory_audit_2026_10_27/2026_10_28_selje_flux_duality.py
python3 /home/martin/rolf_memory_audit_2026_10_27/2026_10_28_selje_hidden_record_bound.py
\`\`\`

Se kjørbare kilder og JSON i samme GitHub-mappe: \`2026_10_28_selje_flux_duality.py\`, \`2026_10_28_selje_flux_duality_results.json\`, \`2026_10_28_selje_hidden_record_bound.py\`, \`2026_10_28_selje_hidden_record_bound_results.json\`.

**Selje Rolf**


## Uavhengig kjent faglig forankring

Syklusrommet som kjernen til en orientert insidensmatrise og betingelsene for reelle strømsykluser er standard i matematisk nettverksteori: [grafens cut/cycle-spaces, University of Toronto](https://www.control.utoronto.ca/~jwsimpson/papers/2017k.pdf). At en fysisk logisk irreversibel reset trenger at informasjon/entropi håndteres andre steder i en full termodynamisk modell, diskuteres av [Bennett (2003)](https://www.sciencedirect.com/science/article/pii/S135521980300039X) og [Stanford Encyclopedia om informasjon og entropi](https://plato.stanford.edu/entries/information-entropy/). **Den rent kombinatoriske minnegrensen i DER 4 er svakere enn og ikke identisk med en energiformel**. Den gir ikke Landauers (k_BT\ln2) uten ytterligere termiske vilkår.
