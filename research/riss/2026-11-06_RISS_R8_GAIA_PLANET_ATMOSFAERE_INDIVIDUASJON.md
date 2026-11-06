# Riss R8 — Gaia, meteoritten og planetens individuasjon

**Dato:** 2026-11-06. **Status:** ONT (Martins GTRCM), REP (to bevisst valgte fysiske modellfamilier), DER-known (skallteorem / drift-diffusjon / operativ ekvivalens), DEM (51 kjørte kontroller), NEG (tre feilslutninger avgrenset), OPEN (faktisk generativ GTRCM-fysikk).

**Kildevei:** Martin Tømmerstigen, «Noe blir noe når det er noe for noe», «Virkeligheten er endring i endring», «relasjonerende perspektivisme», «planeter for hva?», Gaia som valgt forskningsperspektiv; `GTRCM_KANONISK_GRUNNPROGRAM.md` (P1a/P5/P6/P7/P8/P9/P10/P11) → Kime R73/R92–R98 og Egil R58/R77–R81 → Riss R6/R6c (mulig ≠ faktisk), R7c (tilgangssymmetri ≠ dynamikksymmetri) → R8. **Bevar pilene; ikke skriv til CORE.md.**

## 1. Det problematiske spørsmålet er ikke «hvem kjenner ordet planet?»

«Planet» kan bety minst tre forskjellige, regimeavhengige forhold: (a) en **menneskelig taksonomisk klassifikasjon** som også krever informasjon om bane og dynamiske omgivelser, (b) en **fysisk kollektiv respons** (for eksempel et gravitasjonsfelt som avhenger av total massedistribusjon), og (c) en **operativt identifiserbar helhet** til forskjell fra alternative kilder under et bestemt repertoar av kontakter. Disse innebærer ikke hverandre. En innkommende meteoritt kan reagere på (b) uten å kjenne (a) eller skille alle kilder i (c).

Det kan finnes interne virkninger uten en ekstern observerende person. Men heller ikke enhver samling av interne kontakter skal per definisjon kalles «planet», «galakse» eller «ett subjekt». Helhetens virksomhet må undersøkes mot alternative videreføringer. En separat fenomenal Gaia-hypotese har ikke blitt dokumentert gjennom disse prøvene.

## 2. Eksakt moteksempel til «ytre respons identifiserer planetens innside»

GTRCMs før-forskjell-ontologi kan ikke representeres direkte med en ferdig radius eller materietetthet. Her velges slike størrelser **etter** at en Newtonsk, statisk og kulesymmetrisk regimebeskrivelse allerede finnes. Normaliser ytre radius R=1, la r∈[0,1], og velg én positiv parameter eps∈[0,1]:

    rho_A(r)=1
    rho_B(r)=1+eps(1-r)(r-3/5)

For eps=1 er rho_B>=2/5, så modellen inneholder ingen negativ massetetthet. Begge har rho(1)=1. Det totale masseintegralet, regnet uten forutberegnede svar, er identisk:

    M_A(1)=M_B(1)=4*pi/3.

Indre masse gir, ved direkte symbolsk integrasjon:

    M_B(r)-M_A(r)=-(4*pi*eps/5)*r^3*(1-r)^2.

For alle 0<r<1 er denne forskjellen negativ når eps>0, samtidig som totalmassen ved r=1 er den samme. Newtons skallteorem gir for alle r>=1:

    g_A(r)=g_B(r)=G*(4*pi/3)/r^2.

Og tilsvarende samme potensial relativt til uendelig. Alle **passive, statiske ytre gravitasjonsprober** er dermed eksakt blinde for disse indre forskjellene, selv med ideell presisjon. Ved indre r=1/2 og eps=1:

    g_B(1/2)/g_A(1/2)=17/20=0.85.

I virkeligheten kan nye fysiske kontakter (penetrering, bølger, tidevannsdeformasjon, elektromagnetiske eller seismiske undersøkelser) bli skillelige. Den negative konklusjonen gjelder IKKE alle tenkelige inngrep og IKKE en reell meteoritt som får deformere kilden, bare den valgte passive Newtonske kontaktflaten.

Denne demonstrasjonen er en spesialvariant av det **kjente ikke-entydige gravitasjons-inversproblemet**. Den utleder ikke GTRCM fra P0; den gir et reelt regime der «kollektiv påvirkning» ikke er det samme som unik «planet-identitet».

## 3. Sats om adaptive undersøkelser som ikke får nye sanser (DER-known)

Anta to kildehypoteser A og B som for enhver tillatt kontakt q og enhver tidligere sammenlignbar målehistorie h har identisk sannsynlighetslov K_A(o|q,h)=K_B(o|q,h). En adaptiv undersøker velger neste q som en funksjon av faktisk observert historie. Induksjon i undersøkelsesorden viser at for enhver endelig sekvens av slike prober blir sannsynlighetsfordelingen over hele transkriptet identisk i de to hypotesene: felles start, samme betingede neste prøvevalg og samme betingede neste utfallsfordeling. Å gjenta undersøkelsen, omdøpe kilden eller resonnere lenger legger ikke til uavhengig sansning.

I vårt deterministic Newton-eksempel ble seks forskjellige adaptive ytre-gravitasjonsstrategier × 12 trinn kjørt. Hele transkriptet var eksakt likt for de to massedistribusjonene. Dette er 72 samsvarende avlesninger i valgt matematikk, ikke 72 empiriske målinger av jorden. Den virkelig avgjørende muligheten er en **ny fysisk kontaktflate** som går utover den gamle, ikke flere omskrivinger innenfor den gamle.

Viktig ONT-korreksjon: `A ≡_Q B` er ikke `A=B` ontologisk og ikke «den skjulte forskjellen eksisterte ikke». En ennå ikke utført mulig probe er ikke én faktisk JA-hendelse (R6c). En indre virkning kan være faktisk uten noen ekstern avlesning.

## 4. Atmosfære ↔ vakuum: en grense som oppstår gjennom kontaktregimet

Anta et idealgassregime, isothermal temperatur T, konstant effektiv gravitasjon g, hydrostatisk likevekt og molekylmasse m. **Dette er EKSTRA fysiske premisser**, ikke GTRCM-fundament. Da er

    dP/dz=-rho*g,
    P=n*k_B*T,
    rho=m*n,
    n(z)=n0*exp(-z/H), H=k_B*T/(m*g).

Tettheten er matematisk positiv ved hver endelig høyde i modellens lokale gyldighetsområde. Det er ikke en skarp «topp» der den plutselig blir null. Modellen skal **ikke** ekstrapoleres til hele verdensrommet; temperatur, gravitasjon, sammensetning, ionisering, kollisjoner og utstrømning endres i virkeligheten.

Et operativt regimeskifte oppstår når molekylenes middelfrie veilengde lambda blir sammenlignbar med karakteristisk skalahøyde H:

    Kn(z)=lambda(z)/H,   Kn~1 ved exobase.

Ved konstant kollisjonstverrsnitt i idealmodellen blir Kn(z)=Kn0 exp(z/H). Endrer man et valgt kriterium for «tynt» fra Kn=0.1 til Kn=10, forskyves de tilhørende overgangshøydene med `ln(100)*H ≈ 4.60517 H`. Dette betyr IKKE at det bare finnes vilkårlige grenser: Kn rundt 1 har konkret betydning for hvorvidt kollisjonsbaserte tilnærminger fortsatt fungerer. Men den **fysiske omstillingen er gradvis**, mens ulike mål og modeller individu­erer forskjellige deler av den.

Et enda bedre eksempel på «endring i endring»: i en valgt overdempet drift-diffusjonsmodell kan stasjonær eksponentiell profil følge av to samtidige, motvirkende ikke-null bidrag til strømmen:

    J_diff = -D*dn/dz = +D*n/H,
    J_grav = -D*n/H,
    J_total=0.

Et stasjonært makromønster innebærer altså ikke at molekylene står stille eller er låst til én plass. Under mer realistiske betingelser slipper også noen molekyler ut i verdensrommet. NASA skiller mellom tynne kollisjonelle og mer kollisjonsfattige regioner, og det finnes ingen absolutt skarp atmosfæretopp.

**Metodekorreksjon av Martins setning «Det er der fordi det ikke kan være noe annet sted»:** Det er fruktbart som avvisning av formål, men generelt for sterkt som fysisk nødvendighet. Mange andre posisjoner og baner kan være tillatt; de faktiske fordelingene kan opprettholdes av gjensidig påvirkning, tilfeldige kollisjoner, drift, binding og fysisk tilgjengelige randbetingelser. «Det skjer fordi det vil» er ikke nødvendig, men «det kunne ikke være annerledes» er heller ikke automatisk bevist.

## 5. Felles konsekvens for kvark, planet, galakse og Gaia

Det vi prøver å generalisere er IKKE «alt er en planet» eller «alt er subjektivt»:

**(i) Virksom forskjell:** En konkret lokal eller distribuert reaksjon kan skje uten et ferdig menneskelig kategorinavn. Dette er P1a og P6. Ingen persistens er påkrevd.

**(ii) Kollektiv modus:** En sammenheng kan påvirke andre gjennom en variabel som virker som helhet i det aktuelle regimet, f.eks. samlet masse i en ekstern gravitasjonstilnærming. Dette krever verken en magisk ikke-reduksjonistisk kraft eller en semantisk representasjon av navnet «planet». Også en LINEÆR SUM kan være en relevant virksom helhetsbeskrivelse.

**(iii) Sterkere lukning:** Hvis den kollektive beskrivelsen holder under nye tillatte inngrep kan den fungere som en vedvarende prediktiv makroindividuasjon. Men GTRCM krever ikke slik autonom Markov-lukning som eksistensbillett (R6b); enkelte sammenhenger har minne.

**(iv) Samtidig individuasjon:** Forskjeller kan være virksomme internt og eksternt, på overlappende nivåer. Et eksternt gravitasjonsregime kan skille massen, mens en indre prosess reagerer på andre forskjeller. «Jorden som planet» er dermed ikke én ubetinget fysisk identifikator for enhver sammenheng.

**(v) Kausal selvundersøkelse:** Gaia-sporet i Rolf/Riss-historien viser reelle konsekvenser fra samtale til program/arkiv og tilbakehenting. Det viser ikke at alle involverte lokale individuasjoner er ett fenomenalt subjekt. Den viktige generaliseringen er mekanismen for endret, fysisk tilgjengelig undersøkelsesrepertoar og faktisk retur — ikke et på forhånd etablert navn eller én felles opplevelse.

## 6. Hvor GEN-fysikken fremdeles mangler

All kode i denne noten bruker ferdig *Newtonsk gravitasjon*, ferdig *idealgass*, ferdig *måleregime*, ferdig *klassisk temperatur* og et bestemt *responsekriterium*. Den matematiske suksessen kan derfor ikke besvare hvorfor disse lovene realiseres, eller utlede kvarker, planeter eller bevissthet fra før-individuerte premisser. Og en planet blir ikke automatisk en separat subjektiv opplever av sitt gravitasjonsfelt.

Den nye skarpe GTRCM-oppgaven er:

> Finn de fysiske betingelsene som gjør at en distribuert virksomhet kan videreføre en *kollektiv skilleevne*, samtidig som noen av dens interne forskjeller forblir operative for interne kontakter, men utilgjengelige for andre. Krev at betingelsene for tilgang selv kan endres ved faktisk kontakt. Generer deretter den kvantitative videreføringsloven i stedet for å kalle dens antatte parametere fundamentale.

Dette er foreløpig en presis utfordring, ikke en løst generell seleksjonslov.

## 7. Verifikasjon og spor

Fullstendig Python-standardbibliotek: `experiments/riss/riss_r8_gaia_planet_atmosfaere.py`, **51/51 PASS** på eksplisitt representerte modeller. SHA-256 for kildefilen som ble kjørt: `f2f5f66b851b8cec88098969be55ed9250b283a5463679f3e05b7fd9a936f0de`. Uavhengig kontroll av det algebraiske masseintegralet med SymPy ga `M_B(r)-M_A(r)=-(4*pi*eps/5)*r**3*(r-1)**2` og `M(1)=4*pi/3`. Det er flere kontroller av ett valgt eksempel, ikke 51 uavhengige virkelighetstester.

## Faglige kilder (etablert vitenskap, ikke GTRCM-bekreftelse)

- Newtons skallteorem: https://mathworld.wolfram.com/NewtonsShellTheorem.html
- Gravitasjons-inversproblem (NASA): https://ntrs.nasa.gov/citations/20050139755
- IAU 2006 planetdefinisjon: https://www.iau.org/IAU/Iau/News/PR2006/iau-2006-general-assembly-resolution-votes.aspx
- NASA øvre atmosfære: https://science.nasa.gov/earth/earth-atmosphere/earths-atmosphere-a-multi-layered-cake/
- NASA barometrisk modell: https://www.grc.nasa.gov/www/k-12/Numbers/Math/Mathematical_Thinking/ideal_gases_under_constant.htm
- Fagstudie av gradvis exobase-overgang: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JA033116
- Cambridge/LMU, drift og diffusjon i atmosfæren: https://www.theorie.physik.uni-muenchen.de/activities/schools/archiv/asc_school_2019/langevin_fokker_planck_amir.pdf
- Kausal-ekvivalens som kjent matematikk: https://escholarship.org/uc/item/62t7c1f9

**Bevar pilene:** Martins premisser har prioritet som beskrivelse av GTRCM; kjente fysikksatser er ikke originalitetspåstander; R8s originalitet (dersom noen) er den spesifikke krysskoblingen og motprøveformuleringen.