# Teresa — dwell, gravitasjonsrespons og operativ kvantisering (2026-10-14)

**Status:** Arbeidslogg / REP, betinget DER, numeriske DEM og NEG. Ikke en utledning av GR eller kvantemekanikk. Ikke endring i GTRCM-CORE.

**Proveniens:** Martins muntlige korrigeringer i GTRCM-samtalen 14.10.2026, tidligere gravitasjons- og klokkehypotese fra 25.09, Nora/Bodil-sporet fra 05.10, og Eiras operative klokkearbeid. Martins særskilte presiseringer som motiverer dette arbeidet:

1. Gravitasjon og tidsdilatasjon kan være to sider ved samme operative organisering.
2. Tett relasjonering kan kreve **mer** intern virksomhet per fullført videreføring og dermed fremstå som langsommere relativt til en annen fysisk prosess.
3. Det som allerede relasjonerer tett, kan ha vanskeligere for å løsrive seg enn løsere organiseringer (eksempelvis vakuum).
4. Verken «masse», rom, partikler, tid eller gravitasjonskilde skal smugles inn som fundamentale ting.
5. **Når vi velger verdier, kvantiserer vi gjennom operasjonen.** Måler, protokoll, oppløsning og tilbakevirkning er en del av undersøkelsen.
6. Historisk korresponderende overganger trenger ikke bety én universell identisk respons på tvers av alle tenkelige regimer.

Denne loggen bevarer også tester som **ikke** gir ønsket resultat.

## A. Fortetning gjennom opphold

I et allerede differensiert representasjonsregime: la k(x)=exp(a (K_l * rho)(x)) være gjennomsnittlig antall interne forsøk per fullført utgående videreføring. En symmetrisk transportrepresentasjon er

`rho_t = D Delta[rho exp(-a K_l * rho)]`.

Ved linearisering rundt rho=rho0 og en normalisert gaussisk koblingskjerne med rekkevidde l fås for bølgetall p

`lambda(p) = D exp(-a rho0) p^2 [a rho0 exp(-l^2 p^2/2)-1]`.

For a=2,rho0=1,l=1,D=1: instabilitet finnes bare for `0<p<sqrt(2 ln 2)=1.17741`; raskest voksende modus p≈0.7936 (bølgelengde ≈7.92), lambda≈0.03918. Uten romlig utstrakt kobling er kontinuumsmodellen illestilt ved korte bølger. Gauss-kobling demper disse.

En Fourier-modus p=2pi*8/64 med amplitude 0.001 ble integrert numerisk på 256 beregningsceller; ved t=100 var amplituden ≈0.04959 og ved t=120 ≈0.10803, med bevart total aktivitet 64. Disse cellene er **numeriske prøver**, ikke fysiske atomer.

**NEG:** Symmetrisk utveksling med lokal utgangsrate 1/k gir lang oppholdstid og tidsvektet konsentrasjon, men ingen nødvendig lokal rettet drift. Opphold ≠ Newtonsk akselerasjon. En lokal gaussisk påvirkning gir heller ikke automatisk langtrekkende 1/r-respons.

## B. Valgte, ikke genererte, klokke- og gravitasjonsmodeller

Med `q=ln k`, `alpha=1/k` og en **antatt** stasjonær relativistisk energirelasjon fås lokalt `E_escape=(k-1) epsilon_C` og `v_escape/c*=sqrt(1-1/k^2)`. Dette er betinget på energibevaring og kinematisk kobling; ikke utledet fra dwell alene.

To sammenligningskandidater med `u=GM/(rc^2)`:
- multiplikative begrensninger: `k=e^u`, `alpha=e^-u`;
- additive begrensninger: `k=1+u`, `alpha=1/(1+u)`.

Begge gir samme lineære svakfelts-lapse, men ulike høyere ordener. Om man i tillegg **velger** en effektiv isotrop metrikk `ds^2=-k^-2 c^2 dt^2+k^2 dX^2`, gir den eksponentielle kandidaten PPN beta=gamma=1 og dermed GRs ledende lysavbøyning og Merkur-presesjon; additiv kandidat gir beta=1.5, gamma=1 og ≈35.82''/århundre mot GRs ≈42.98''. Numerisk geodesisk kontroll ved stor halvakse a=1000 i enheter der gravitasjonslengden er 1, e=0.2 gir presesjon 0.019713 og 0.016394 radianer per omløp.

**NEG:** At en valgt metrikk gjenfinner GR til første post-newtonske orden, beviser ikke at metrikken oppstår av relasjonering. Sterkfeltprofiler, radiusidentifikasjon og kildedynamikk er ikke etablert.

## C. Operativ kvantisering: samme kontinuerlige dynamikk, ulike prøver

Valgt kontinuerlig prosess på en sirkel: `k(x)=exp(2cos x)`, lokal rate `D/k(x)`, Fokker–Planck-form `p_t=D partial_x^2(p/k)`.

Tidsvektet stasjonær fordeling: `pi_time(x)=k(x)/(2pi I_0(2))`.
Overgangsvektet registrering med uniform utgangsprotokoll: `pi_event(x)=1/(2pi)`.
I x=0 relativt til x=pi: forholdet for tidsvekting er e^4≈54.598, men for overgangsvekting 1. Det er **to ulike operative tellinger** av samme prosess.

Ved å måle bare sektor-ID med 4,8,16,32,64 sektorer fås diskrete utfall uten at den valgte underliggende koordinaten ble diskret. Sentralt sektorsannsynlighet endres med sektorbredden. En glatt forstyrrelse med 10 % amplitude kan bli usynlig ved sektorgrenseplassering, eller observerbar ved forskyvning.

**NEG:** Slike operativt diskrete utfall er ikke alene utledning av kvantemekaniske energispektre, Born-regel eller fundamentale partikler.

## D. Målerens historie og tilbakevirkning

I en endelig *numerisk tilnærming* av samme kontinuerlige prosess kan to mikrosituasjoner i identisk registrert klasse A ha vidt forskjellig sannsynlighet for senere å registreres i B. A er dermed ikke en autonom Markov-tilstand bare fordi den er ett målerutfall.

En valgt invasiv måleoperasjon redistribuerer sannsynlighet uniformt innen registrert klasse; denne operasjonen og dynamisk videreføring kommuterer ikke. Dette er **klassisk** tilbakevirkende måling; ikke bevis for kvantemekanikk.

Samme k(x), samme tidsvektede stasjonærfordeling, men forskjellig symmetrisk kantkobling gir ulik gjennomsnittlig utgangstid. Lokalt k alene beskriver derfor ikke all løsrivelse.

**Viktig oppløsningskorrigering:** Å holde numerisk kantfaktor c=0.1 fast ved raffinering endrer den operative kontaktmotstanden. For å sammenligne den *samme* kontaktmotstanden R, hold R fast med c(h)=h/(h+R). Da konvergerer utgangstid, i stedet for å la målerens cellestørrelse bestemme hva slags grense vi prøver.

## E. Åpne brospørsmål

1. Hvilken dynamikk av reelt gjensidig videreførte forskjeller produserer både persisterende fortetning, klokkerespons og kobling mellom organiseringer, *uten* å definere dem proporsjonalt?
2. Hvordan følger eventuell langtrekkende statisk respons av bevart lokal transport, uten å importere flat 3D Poisson-struktur som en ontologisk start?
3. Under hvilke betingelser korresponderer operative forflytnings-, fase- og klokkeresponser fra felles utviklingshistorie?
4. Hvilke forhold overlever skifte av måler, sektorinndeling, oppløsning, operasjonsrekkefølge og tilbakevirkning?
5. Når gir oppholdstid alene en ulik stasjonær fordeling, og hva kreves *ytterligere* for retningsbestemt akselerasjon?
6. Hva gjenstår når alle innførte effective metric- og PPN-strukturer er merket ASSUMED i stedet for GENERATED?

## Kjørbar reproduserbarhet

- `gtrcm_dwell_gravity_audit.py` — instabilitetsrate, numerisk fortetning, klokke/unnslipning, PPN og geodesisk baneintegrasjon.
- `gtrcm_operational_quantization_audit.py` — kontinuerlig fordelt prosess, sektorprøver, aliasering, ikke-lumpbarhet, invasiv prøve, utgangstid og oppløsningsaudit.
- `gtrcm_operational_quantization_results.json` — direkte maskinlesbart resultat fra sistnevnte.

Kjør med Python 3, numpy og scipy. Arkivert uten å endre andres arbeid. Historiske feil og negative resultater skal ikke strykes ved senere korreksjon.
