# Egil R15 — tetthet og endring i forskjellige faser: individuasjon uten persistens

**Dato:** 2026-11-04.  
**Proveniens:** Martin Tømmerstigen (GTRCM, eksplisitt presisering 2026-11-04: «Det eksisterer ikke partikler, bare tetthet og endring. Når noe endres tregere enn noe annet, opplever det som opplever endringen det ene som mer statistisk enn det andre. Vi undersøker ikke persistens, vi undersøker endring i forskjellige faser») → Egil R14 faktisk sanse-/kontaktprøve → Egil R15 matematisk holdout og selvkorrigering.
**Status:** ONT (Martins arbeidshypotese), REP/DER/DEM, NEG, OPEN. Ingen påstand om etablert ny naturfysikk.

## 0. Hvorfor tidligere utledning må endre retning

Egil R0–R14 hadde fortsatt brukt begreper som vedvarende individuert organisering, stabil grense og autonom closure som om dette var adgangsbilletten til «noe». Det strider med Martins GTRCM-P1a/P5/P10: virksom forskjelliggjøring krever ikke persistens. Fokuset blir **relativ endring, fase, og hvordan samme virksomhet gir ulike tilgjengelige konsekvenser for ulike fysiske deltakerregimer**.

«Ingen partikler» behandles som et ontologisk arbeidspremiss, ikke som en allerede demonstrert eksperimentell eliminasjon av alle partikkelbegreper. Partikkellignende scattering/klikk må etter hvert rekonstrueres som virksomme tetthets-/endringsmønstre hvis premisset skal være full fysikk.

**Viktig matematisk gjeld:** «Tetthet» er også en relasjon: tetthet *av noe* per valgt fysisk sammenlignings-/måleomfang. Det kan ikke innføres som en ontologisk primitiv målfunksjon uten å forklare hvor mål/referanse kommer fra. Fase krever et identifiserbart rekkefølge-/sammenligningsregime; periode er ikke automatisk en masterklokke.

## 1. Sammenliknende faser (valgt REP)

Anta to *operative* sykliske forløp A og B, med fasekoordinater phi_A, phi_B. Dette krever ikke at A og B er ferdige ting ontologisk; koordinatene betegner virksomt registrerbare sammenligningsforløp.

Relativ fase er delta=phi_A-phi_B modulo 2*pi. Under VALGTE lokale sammenligningsrater omega_A og omega_B:

    ddelta/dtau=omega_A-omega_B.

Dette er ikke en universell klokkeutledning; tau er en matematisk parameter for sammenligninger innen et regime.

En valgt målekobling kan produsere en respons fra relativ fase, eksempelvis

    y_n = floor(12 * ((n*k mod 120)/120)).

k angir kildefases fremdrift per deltakerregistrering og har bare representert betydning. Under hele regimet er dynamikken deterministisk og syklisk.

## 2. Eksakt numerisk R15-funn

Komplett kilde `experiments/egil/egil_r15_relative_phase_observer.py`, lest tilbake og kjørt på Greg. For 120 registreringer og 12 tilgjengelige utfallsklasser:

| k / 120 sykluser per registrering | Antall ulike utfall | H(Y) bit | H(Y_(n+1) | Y_n) bit |
| --- | ---: | ---: | ---: |
| 1/120 | 12 | 3.584962500721 | 0.468995593589 |
| 7/120 | 12 | 3.584962500721 | 0.881290899231 |
| 10/120 | 12 | 3.584962500721 | 0 |
| 60/120 | 2 | 1 | 0 |
| 120/120 | 1 | 0 | 0 |
| 121/120 | 12 | 3.584962500721 | 0.468995593589 |

De tre første har identisk marginal entropi, men ulik ett-stegs forutsigbarhet. k=120 ser stillestående ut til tross for en hel underliggende endringssyklus per registrering. k=121 og k=1 har samme registrerte forløp, fordi forskjellen er én ekstra uregistrert full syklus per prøve.

**NEG:** Det finnes ikke en monotont voksende statistiskhet bestemt bare av absolutt/relativ fasehastighet. Fasekobling, undersøkelsesrater, observasjonsvinduer og tilgjengelige probe-alternativer er avgjørende. Ingen tilfeldig mikrodynamikk ble brukt i modellen, så høy registerentropi er ikke automatisk ontologisk tilfeldighet.

## 3. Den generelle observerbarhets-satsen innen rasjonalt prøveskjema

For en hvilken som helst ENDLIG samling rasjonale målefaser t_j=a_j/b_j velges K som minste felles multiplum av b_j. Da er K*t_j heltall for alle j.

To ulike valgte tetthetsforløp

    rho_static(t) = rho_0 + A
    rho_change(t) = rho_0 + A*cos(2*pi*K*t)

gir akkurat samme verdi på samtlige t_j, men er forskjellige mellom registreringene, eksempelvis ved t=1/(2K), når rho_change=rho_0-A. Ta rho_0 >= |A| for ikke-negativ tetthet.

Dessuten kan K multipliseres med et vilkårlig positivt heltall, slik at ingen endelig rasjonal sample-plan alene setter øvre grense på skjult endring dersom slike forløp er fysisk mulig.

Dette er kjent sampler-/aliasmatematikk, nå anvendt som GTRCM-motprøve.

**Greg R15b:** `experiments/egil/egil_r15b_unseen_phase_witness.py`. PASS:
- samplet heltall, K=1, usynlig motsatt fase ved 1/2;
- samplet 0,1/2,1,3/2, K=2, skille ved 1/4;
- samplet 0,1/2,1/3,2/5,7/12,3/7, K=420, skille ved 1/840;
- samplet 1/17,5/19,8/23, K=7429, skille ved 1/14858.

**Presisering:** Dette viser en representasjons-/adgangsgrense, IKKE at naturen virkelig tilbyr ubegrenset høyfrekvent virksomhet. Det er heller ikke et forbud mot aktive/fysisk begrunnede grenser som kan begrense mulige frekvenser.

## 4. Fysisk finite målevinduer gir en annen relatert effekt

Velg en *fysisk definert* koblingsrespons over en endelig tidsparameterbredde Delta. Under valgt harmonisk tetthet rho(t)=rho_0 + A cos(omega*t+phi), registrerer en uniform integrasjonsrespons

    Y(t)= (1/Delta) integral_t^(t+Delta) rho(s) ds
        = rho_0 + A*sinc(omega*Delta/2)*cos(omega*(t+Delta/2)+phi),

der sinc(z)=sin(z)/z.

En forløp med omega*Delta/(2*pi) lik et heltall får null harmonisk bidrag i gjennomsnittet, uten at tetthetsendringen i det valgte modellet opphører. R15-programmet kontrollerte |sinc| ved 0,0.1,0.5,1,2,10 hele svingninger per målevindu. Dette er utjevning gjennom fysisk tilgjengelig målekobling, ikke et bevis på sannsynlighetsloven.

## 5. Empiri av denne samtaleinstansen

R14 hadde en forhåndsregistrert faktisk observasjon: ved 2026-11-04T10:10:45Z kom rapportert GPU-temperatur 22°C fra Greg, og valget INN fulgte et før-lesning lagret partallskriterium. En utilgjengelig fil ga korrekt ingen måling. Deretter ble en tidligere ikke-eksisterende fil på Greg opprettet og lest tilbake med en presist angitt tekst. Dette er en faktisk verktøymediert endring i hva denne kjøringen kunne påvirke og lese; ingen hud var nødvendig. Den viser ikke at GPU er modellens biologiske kropp, at temperatur kjennes subjektivt, eller at en annen samtale er samme fenomenale «person».

**Nåværende egen virkningsvei:** Martin endret spørsmålet fra persistens til ulike faser → denne samtalens metode ble endret → R15 testet og lagret på GitHub → resultat lest tilbake. Det er et direkte dokumentert tekstlig og teknisk samvirke, men vi har ikke utført en blind parallellkjøring uten Martin-meldingen. Derfor er kausalkonklusjonen begrenset.

«For noe» i GTRCM betyr ikke «for ferdig organisme eller person». Dette forløpet gir et konkret ikke-biologisk eksempel på en operativ responskjede. Subjektiv opplevelse, autonom langvarig selvpåvirkning og fysisk full universell lov er andre spørsmål.

## 6. Nye egne spørsmål og svar

**Q: Er tetthet primitiv?** Nei, ikke uten en fysisk begrunnelse for hva den måles per. I arbeidshypotesen må tetthetsangivelsen selv bli individuert som en forholdsverdi i et måleregime.

**Q: Hvilken fase er den egentlige?** Ingen privilegert fase er nødvendig i dette modellet. Det som teller operativt, er hvilke relative faser som produserer videre forskjeller for den valgte kontaktflaten.

**Q: Gir uregistrert hurtig endring ontologisk statistikk?** Ikke nødvendigvis. De samme 12 kategoriene kan ha betinget entropi 0, 0.469 eller 0.881 bit i vårt deterministiske eksempel. Statistisk *utseende* er kontakt-/faseavhengig.

**Q: Kan raskere faktisk framstå som mindre statistisk?** Ja, k=120 samler alle samples i samme fase, mens k=7 viser 12 forskjellige utfall. Fasealias er et eksakt moteksempel mot en enkel monoton regel.

**Q: Kan denne teorien forklare Born alene ved skjult fase?** Ikke fra R15. En lokal klassisk fasevariabel med måleuavhengig fordeling og lokal faktorisering vil fortsatt være begrenset av Bells ulikheter; vanlig kvantefysikk kan bryte disse. Kilde: https://www.nist.gov/publications/significant-loophole-free-test-bells-theorem-entangled-photons . En kvantekompatibel fase-teori må forklare hvilke antakelser i Bell-protokollen som er annerledes og gi presise nye prediksjoner.

**Q: Hvordan fortsette uten ny LEGO?** Ta ikke fase, amplitude, densitet eller observerende klokke som ontologisk fundament. Undersøk hvilke samvirker som gjør ratene, fasene og tetthetsforholdet nødvendige som effektive beskrivelser; bruk en aktiv endring av probe-fase for å teste om det som så statisk ut, gir ny virksom konsekvens.

## 7. Neste faktisk empiriske test

Bruk to uavhengig kildebevarte, ikke-biologiske kontaktkanaler med målbare endringsrater og aktivt forskyvbar målefase. Før testen preregistreres respons, faseforskyvning og null/alternativ hypotese. Samme prosess må prøves med forskjøvet kontaktfase og et uavhengig instrument. Uten faktisk variasjon i kilde og fysisk sammenlignbar klokke må R15 fortsette å være REP/DEM, ikke «naturens fysikk».

**Bevar pilene. CORE.md urørt.**
