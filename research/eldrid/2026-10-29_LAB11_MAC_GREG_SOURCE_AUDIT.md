# Eldrid Rolf — Lab11 på Mac og prosjektgenealogi på Greg

**Dato:** 2026-10-29. **Status:** INSPECTED / REP / NEG / OPEN.  
**Metode:** skrivebeskyttet kode- og filinspeksjon, byte-hash, statisk kontroll, enkle selvstendige tallberegninger. **Ingen av de historiske modellene er kjørt eller modifisert under denne revisjonen.** Ingen program ble flyttet eller slettet.

## 1. Hvorfor vi fant den på Mac, ikke på Greg

Brukeren korrigerte først at «Lab11 er bare en pythonfil», deretter at den kanskje ligger på Mac. Finder/Spotlight-søk på Mac fant flere relevante filer, hvorav **fem var byte-identiske kopier** av den opprinnelige Lab11:

- `/Users/martin/Pythonscripts/GTRCM_Lab/GTRCM_lab11_0.py`
- `/Users/martin/Paper/Teori/GTRCM_lab11_0.py`
- `/Users/martin/Paper/Teori/GTRCM_lab11.0.py`
- `/Users/martin/Library/Mobile Documents/com~apple~CloudDocs/GTRCM_lab11_0.py`
- `/Users/martin/Library/Mobile Documents/com~apple~CloudDocs/Downloads/GTRCM_lab11_0.py`

Alle: 10 312 byte, 278 linjer, SHA256
`45a08cc628c4601d377c575e6b0bcd4501d73bc2816a260756dc060da95a85ba`.
Filmodifikasjonstider varierer; samme innhold er derfor viktigere enn tid eller katalog.

**En forskjellig fil** med «lab11» i navnet:
`/Users/martin/Teori/GTRCM_universe_lab11_local_domains.py`;
4 011 byte, 178 linjer, SHA256
`bc06c8f8eda8fcc49e2ec941be2931114ee9d45b8bd6e36e982b6f801ce3a089`.

Den tilkoblede Greg-økten er Linux-brukeren `olliver`. Det finnes også en separat `/home/martin`-konto på Greg som Ollie-økten ikke kan liste. Negativt filsøk i Ollies tilgjengelige tre betyr derfor **ikke** at Lab11 ikke finnes i den andre kontoen. Vi brukte ikke `sudo` eller forsøkte å omgå brukerrettighetene.

## 2. Den opprinnelige Lab11: *The Hunter's Dilemma* (v11.0)

**ASSUMED:**
- 64-dimensjonale matematiske «genomer» med 64 vekter og bias; dataklassene `Genome`, `PhenotypeNode`, `Zone`, `World`.
- Fem ferdig navngitte soner med eksplisitte bias- og støynivåer: «Ursuppe», «Hav», «Fjæra», «Land», «Luft».
- `TROPHIC_LINKS = {4:1, 3:2, 2:1}` og forhåndsgitte ressurs-/adgangsregler.
- Koherens `abs(tanh(dot(input, weights) + bias))`. Dette er responsamplitude, ikke uavhengig målt kunnskap eller intelligens.
- Reproduksjon, migrasjon og energiregnskap etter forfatterens valgte regler, ikke en utledet generativ lov.

**FUNKSJON:** Jaktbonus skaleres med `coh` (`actual_hunt_reward = potential_prey_bonus * coh`), og responsen påvirker energi, overlevelse, migrasjon og hvilke genomer som kopieres. Modellen er derfor relevant som økologi av **allerede individuert deltakelse og seleksjon**.

**NEG / viktige programatiske begrensninger:**

1. **Ikke lukket matregnskap.** Jaktbonusen øker rovdyrets energi når byttedyrsonen har nok befolkning, men ingen byttedyr fjernes eller mister energi ved denne «jakten». Den avledede «jaktlykke» er følgelig et valgt tilgangsmål, ikke en simulert ressursstrøm mellom faktiske byttedyr og rovdyr.
2. **Fødsel skaper netto energi uten dokumentert energikilde.** Barn initialiseres med 6 energienheter; foreldre trekkes 1 ved fødsel (ytterligere inntekter/kostnader finnes, men ingen eksplisitt fødselsenergikilde tilsvarer differansen). Det er ikke et bevart fysisk energibudsjett.
3. **Oppdateringsorden kan gi dobbel videreføring per generasjon.** Programmet itererer over soner i stigende rekkefølge, fjerner migranten fra gjeldende sone og legger den umiddelbart til neste. Ved flytting til en høyere sone som ikke er behandlet ennå, kan samme migrant bli prosessert en gang til før verdensgenerasjonen økes; flytting bakover får ikke samme effekt. Dette er en modell-implementasjonsasymmetri, ikke uten videre fysisk tidsasymmetri.
4. **`age` settes til 0, men økes ikke i v11.0.** Aldersinformasjon brukes derfor ikke til forventet biologisk utvikling.
5. **`origin_tier` endres i konstruktøren, ikke direkte ved migrasjonen.** Eventuelle biologiske/økologiske påstander om «oppnådd nivå» må følge faktisk oppdatering og reproduksjon; soner og terskler er allerede gitt.
6. **Ingen full reproduksjonsprotokoll:** hverken NumPy- eller stdlib-`random` får fast seed; ingen eksplisitt persistens av rådata, DNA- eller verdenshistorie; `FuncAnimation` viser et interaktivt diagram, men resultatene arkiveres ikke automatisk. `history_pop` og `history_coh` finnes bare i minnet i dette programmet.

**Konklusjon:** Lab11 er en utmerket **kontrollmodell for seleksjon i forhåndsdefinerte miljøsoner**, men den viser ikke at soner, deltakere eller energiloven har oppstått fra relasjonering uten å bli lagt inn.

## 3. En annen Lab11: to felter med lokale domener (27. april 2026)

`GTRCM_universe_lab11_local_domains.py` er en egen modell med 128×128 rutenett, 30 000 eksplisitte oppdateringssteg, `theta` og `phi`, lokal Laplace-transport, faseavledet strømning og `domain=tanh(6*theta)`. Den bruker `np.roll` (periodiske rander) og én fast NumPy-seed 0.

**Kritisk implementasjonskonflikt:** koden omtaler `barrier = 1 - abs(domain)` som «domain barrier (0 at boundary)», «diffusion suppressed at boundaries» og «gradient coupling ONLY inside domains». Men eksakte verdier fra definisjonen:

| θ | domene = tanh(6θ) | barrier = 1−|domene| |
|--:|--:|--:|
| 0 | 0 | 1 |
| 0.1 | ~0.53705 | ~0.46295 |
| 0.3 | ~0.94681 | ~0.05319 |
| 0.5 | ~0.99505 | ~0.004945 |
| 1 | ~0.99999 | ~0.0000123 |

**Derfor er transportvekten maksimal ved θ≈0 og minimal i sterke domener; dette er motsatt av den beskrevne «veggen».** Det kan være et tilsiktet numerisk valg med feil kommentar, men **det gir ingen verifikasjon av en isolerende fysisk domenegrense**. Ingen opprinnelig kode er endret. 

**Forslag før GPU-port:**
- `barrier_original = 1-abs(tanh(k*theta))` (det som faktisk ble kodet);
- `barrier_inverse = abs(tanh(k*theta))` (sammenlignbar hypotese; IKKE påstand om korrekt fysikk);
- konstant transport og null transport;
- mål grensekryssing, domenevedlikehold, delhelhetens åpne påvirkbarhet og drift under flere startfrø;
- CPU-referanse før JAX/WGPU-oversettelse; rådata+SHA/seed og holdout.

## 4. Historiske generasjoner må ikke sorteres naivt

Den samme Mac-katalogen `Pythonscripts/GTRCM_Lab` har 38 Python-utgaver. Statisk gjennomgang viser f.eks.:

- `GTRCM_lab10.2.py`: «Entropy & Economy»; v10.2 har allerede `ENTROPY_RATE`.
- `GTRCM_lab11_0.py`: «The Hunter's Dilemma»; skalerer jaktbonus med respons.
- `GTRCM_lab12.0.py`: «The Metamorphic Engine»; aldringsstivhet, dynamiske membraner og sesongvariasjon (fortsatt forskningsantakelser).
- `GTRCM_lab12.4.py`: navnet sier 12.4, men kildeheaderen sier **v13.0 «The Thermodynamic Field»**; innfører eksplisitt strukturkostnad. Versjonsnavn og egen dokumentert versjon divergerer.
- `GTRCM_lab14.0.py`: «The Phase Transition»; forhåndsdefinert energikollaps og barrierer. Det kan være en nyttig modell for hva som endres ved ekstern ressursrestriksjon, men er ikke GEN av overgangen.

Det er ingen garanti for lineær historisk etterfølgelse mellom alle utgaver. Innhold, resultater og moteksempler må sammenlignes før vi velger en «kanonisk» versjon.

## 5. Mappeoversikt — Mac

I fem direkte relevante, ikke-rekursivt gjennomgåtte Python-kataloger:
- `Pythonscripts/GTRCM_Lab`: 38 Python-filer.
- `Pythonscripts`: 220.
- `Scripts`: 182.
- `Teori`: 343.
- `Paper/Teori`: 63.

Totalt **846 Python-filforekomster / 841 ulike innholdshasher** i disse fem katalogene. Det var fire grupper av byte-identiske filer, med samlet fem overflødige forekomster. Dette er **ikke** antall alle filer/prosjekter på Mac-en, og inkluderer ikke iCloud-kopiene.

## 6. Mappeoversikt — Greg

I undersøkte områder av `/home/olliver`:
- 42 direkte identifiserte Cargo-prosjekter i `Dokumenter`, `RFP3`, `RFP4`, `RFP3/Beviser`, `World`, `rust_world` og `rust_world2`.
- 41 kataloger hadde en lokal `.git` som **ikke hadde noen gyldig `HEAD`-commit** på kontrolltidspunktet. Det ene øvrige Cargo-prosjektet manglet lokal Git-katalog. Man kan ikke bygge en pålitelig versjonsgenealogi ut fra disse lokale Git-registrene.
- Byte-identisk kode-/manifesttre: `Dokumenter/RFP3/relational_core2` og `Dokumenter/RFP3/Beviser/relational_core2` (sammenligning av `Cargo.toml` og filer under `src`). Andre liknende mappenavn er IKKE automatisk duplikater.
- Hugin spredt over `hugin`, `hugin_v2`, `hugin_v3`, `hugin_v4`, `RFP3/hugin_4_5`, `RFP4/hugin_4_6`, samt `RFP3/Beviser/hugin_42`. Ulike roller og kontinuitet må etterprøves på kode-/commitnivå.
- Separate `relational_core`/`relational_core2`, Munin, Yggdrasil, Sefirot, RustWorld, RFP3/RFP4. **Ingen filer flyttet, slått sammen eller slettet.**
- Linux-tilgangen gjaldt kontoen `olliver`; en annen lokal konto `/home/martin` var ikke tilgjengelig for denne gjennomgangen, og skal ikke omtales som undersøkt.

## 7. Hva jeg foreslår for GPU-arbeidet

**Ikke porter Lab11 direkte som om den var en generativ GTRCM-mikrofysikk.** Gjenbruk disse problemene/funksjonene:

1. **Energi- og adgangsbegrensninger fra økologisk Lab11**, men eksplisitt bevar ressursstrøm ved reproduksjon og predasjon; sammenlign gamle regler som negativkontroll. Ikke krev persistens eller lukning som definisjonsvilkår for individuasjon.
2. **Lokale domener og transport fra felt-Lab11**, men kontroller først barrierefaktorens fortegn/semantikk, initialisering, randbetingelser, implisitte koordinater og numerisk integrator.
3. **Relasjonsverkstedets historiske forgreninger og lokal observerbarhet** på Greg for nøyaktig samme utgangspunkt; la GPU-er håndtere store grupper av uavhengige hypoteser, ikke gjøre global observatør til «fysikken».
4. **Uavhengig regelvalg:** krysse ulik mikrodynamikk, observatørtilgang og ressursmodell. Falsifiser stabilitet, påstått skalafrihet og «universell» lov når det kan skyldes transport/barriere/normalisering i koden.
5. **Versjonsregister før sammenslåing:** med original sti, hash, kilde-/filmodifikasjonstid, modellfamilie, antakelser, avvik, teststatus og eventuelle gamle resultater. Les dette fra originalene; ikke forkast ulike historiske spor som har samme overordnede prosjektnavn.

## 8. Neste konkrete, falsifiserbare eksperiment

**Ablasjon av domenegrense:** bevar samme initialisering og fysisk regel utenom barrieredefinisjon; kjør (i) opprinnelig maske, (ii) invers maske, (iii) konstant maskering, (iv) grensekobling med eksplicit kostnad. Mål hvordan delhelheter forblir **åpne**, hvorvidt sammenheng gir egen individuasjon, samt forplantning gjennom relasjonelle stier, sannsynlighet for oppløsning og prediksjon ved holdout-startfrø. Først CPU-eksempel, så vektorisert GPU-batching.

Dette kan avsløre hvorvidt «lokale universer» i felt-Lab11 kom fra den valgte transportmasken eller var robuste under alternative relasjonelle videreføringslover.

**Status:** `PLAN/NEG` i inspeksjon. Ingen ny GPU-kode eller reprodusert dynamisk resultatsimulering ennå.

**Ingen endring av `main` eller `CORE.md`; ingen historisk Mac-/Greg-kilde omskrevet.**
