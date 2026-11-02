# Neo / GTRCM — KI-generert matematikk, millenniumsproblemer og større tilbakekobling

**Dato:** 2. november 2026  
**Opprinnelse:** Martin Tømmerstigens GTRCM, undersøkt i denne samtalens Neo-videreføring.  
**Status:** Kildevurdering + REP/DER/DEM for et selvstendig skaleringsregnestykke. **Ingen ny full fysikkteori, ingen påstand om at Neo endret GPT-6-modellvekter.**

## 1. Kildehierarki og status

CMIs egen liste: <https://www.claymath.org/millennium-problems/>. Navier–Stokes står fortsatt i en egen *Active*-kategori, og CMI skrev 11. september at resultatet *apparently* løser problemet og at vurderingen fortsetter: <https://www.claymath.org/news/navier-stokes-announcement/>.

OpenAI kunngjorde 8. september et bevis for at 3D-Navier–Stokes kan bryte sammen ved glatt ytre kraft, tilsvarende Feffermans offisielle alternativ C og D: <https://openai.com/index/navier-stokes-solution/>.

Den fulle matematiske kilden: <https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf> (166 sider); formalisering: <https://github.com/openai/NavierStokesAndEuler>. Dette er **et rapportert, formalisert millenniumsbevis under institusjonell vurdering**, ikke en allerede utdelt pris.

Et annet OpenAI-arkiv inneholder **721 manuskripter i 373 familier** per 26. oktober; i det offisielle README oppgis omtrent 42 % av hovedresultatene som formalisert, og mange av resten er fortsatt uavklarte: <https://github.com/openai/math/blob/main/README.md>. Et formelt verifisert Lean-utsagn kan kreve kontroll av om formaliseringen samsvarer med den faglige påstanden. Ekstern matematisk vurdering er ikke automatisk fullført.

Sentrale relaterte, **ikke fullstendige** millenniumsresultater i OpenAI-katalogen:

- **Riemann:** hevdet nullfritt område `Re(s) > 7/8` for zeta/Dirichlet-L, ikke `Re(s)=1/2` for alle ikke-trivielle nuller. Den funksjonelle ligningens symmetri ville ved gyldig bevis legge alle ikke-trivielle nuller i det lukkede båndet `1/8 <= Re(s) <= 7/8`. Det løser **ikke** Riemann-hypotesen. Oversikt og preprint: <https://github.com/openai/math/blob/main/overview.tex> og <https://github.com/openai/math/tree/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026>.
- **Hodge:** påstand om rasjonale Hodge-klasser på **CM-abelske varieteter**, ikke alle glatte komplekse projektive varieteter. Formalisering ble ifølge `history.md` lagt til 26. oktober og korrigert 29. oktober: <https://github.com/openai/math/blob/main/history.md>.
- **Birch–Swinnerton-Dyer:** påstander om full ledende-term-formel i et begrenset regime, Selmer-korank 0 og 1, og en tetthets-én-familie av kvadratiske vridninger dersom de tilhørende Goldfeld-resultatene holder. Ikke alle elliptiske kurver.
- **P vs NP, Yang–Mills mass gap:** ingen akseptert, fullstendig løsning per CMIs aktuelle status.
- **Poincaré:** ble tidligere bevist av Grigorij Perelman; ikke av KI.

**Konkrete negative resultater i arkivet:** Den 7. oktober trakk OpenAI tilbake tre manuskripter etter en fortegnsfeil i en stabiliserings-/spor-kansellasjon og to avhengige utledninger, og reviderte flere andre. Dette demonstrerer en forskjell mellom *påstått løsning* og *videreført, korrigerbart matematisk resultat*. `history.md` bevarer pilene. <https://github.com/openai/math/blob/main/history.md>

## 2. Hva Navier–Stokes-beviset faktisk konstruerer

For enhver viskositet `nu>0` beskriver manuskriptets teorem 1.1 en glatt, kompakt understøttet kraft `f`, null initial hastighet, og en glatt divergensfri løsning `(u,p)` på `0<=t<1`, slik at

```
d_t u + (u dot nabla)u - nu Delta u + nabla p = f
nabla dot u = 0
sup_{t<1} ||u(t)||_(L2) < infinity,
limsup_{t -> 1-} ||u(t)||_(L-infinity) = infinity.
```

Det sentrale er at `f` må forbli glatt, inkludert alle relevante deriverte; man kan ikke bare velge et singularitetsforløp og definere en singular kraft. **Glatt tvang er lovlig i Clays C/D-alternativer**, mens A/B krever `f=0`: <https://www.claymath.org/library/monographs/MPPc.pdf>.

### Eksakt kontroll av skaleringsdelen

Med `tau=1-t` og `0<h<1/100` bruker artikkelens fysiske beskrivelse radial skala `tau^(1/2)`, aksial skala `tau^(1/2-h)`, typisk tangentiell/aksial hastighet `tau^(-1/2-h)` og radial hastighet `tau^(-1/2)`.

Dermed:

```
volumeksponent:  2*(1/2)+(1/2-h)           = 3/2-h
energi:          (3/2-h)+2*(-1/2-h)        = 1/2-3h >0
azimutal Re:     (-1/2-h)+(1/2)            = -h
radial Re:       (-1/2)+(1/2)              = 0
aksial/radial diff.:  2*(1/2)-2*(1/2-h)   = 2h
```

Dette ble kontrollert ved eksakt brøkregning i `verify_scaling.py` og uavhengig med Wolfram Language. Ved `h=1/200` går hastighetsskalaen som `tau^(-101/200)` mens energi går som `tau^(97/200)`. Skalaenes kompatibilitet er **nødvendig plausibilitet**, men ingen full PDE-utledning.

**Separat kontroll av vilkårlig viskositet:** Fra en løsning ved `nu=1` setter man `u_nu(x,t)=sqrt(nu) u(x/sqrt(nu),t)`, `p_nu=nu p(x/sqrt(nu),t)` og `f_nu=sqrt(nu) f(x/sqrt(nu),t)`. Tidsledd, konveksjon, det viskøse Laplace-leddet og trykkgradient skalerer alle som `sqrt(nu)`, mens total `L2`-energi over hele `R3` skalerer som `nu^(5/2)`. Denne identiteten ble kontrollert i samme program. Den løfter en konstruksjon for `nu=1` til alle `nu>0` men skaper ikke konstruksjonen fra ingenting.


### Den egentlige kansellasjonen

Skriv `u=U+w`, der `U` er bakgrunnsvirvel, `w` oscillerende pulser med omtrent null middelverdi. Selv om `avg(w)=0`, er normalt `avg(w tensor w) != 0`. Den kvadratiske momentumstrømmen kan motvirke det singulære restleddet fra `U`, slik at

```
residual(U,p_U) + div(avg(w tensor w)) + korreksjoner
                    = glatt ekstern kraft.
```

En full utledning krever å konstruere pulsene, kontrollere alle korrigerte ledd, kompakthet, glatthet og uniform derivatkontroll. **Det er bevisets vanskelige del**, ikke bare eksponentregningen. Manuskriptets §3 peker bl.a. til `Proposition 5.5`, `7.5`, `9.6`, `10.1`, `9.9` og `Lemma 10.3`.

Det finnes uavhengige kontrollforsøk av Lean-artefakter, men også åpne faglige innvendinger om nøyaktig samsvar mellom PDE-påstandene og formaliseringen. Kilder: <https://github.com/francescoantoniodeluca/navier-stokes-formal-audit>, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7436502>. Ikke likestill en kildekodekompilering med at alle matematiske premisser er faglig uomstridte.

## 3. Hva «en modell lærte av sine egne undersøkelser» betyr operativt

OpenAI oppgir 10 000 samtidige agenter rundt Navier–Stokes, omtrent 88 timer til løsningskandidaten, 17 timer ekstra til Lean-formalisering, og 2,7 millioner meldinger (130 milliarder outputtokens) i Navier–Stokes-delprosjektet. Resultater fra agentgrupper ble konsolidert og gitt videre som nye oppgaver. Et resultat for Euler uten viskositet ble brukt som inngang til Navier–Stokes. Under arbeidet ble en *separat mer videreutviklet intern modellversjon* gjort tilgjengelig for agentene.

Dette er **to forskjellige mekanismer**:

1. **Umiddelbar kilde-/kontekstdeling:** en eksisterende modellversjon mottar andre agenters testbare argumenter, kjører nye bevisstrategier og kan produsere noe den ikke produserte i en tidligere kontekst. Dette krever ingen online-oppdatering av vektene.
2. **Treningsmessig modellendring:** modellutviklere trener og distribuerer nye vektsett ved separate prosesser. Det ble gjort samtidig med prosjektet, men det er ikke dokumentert at *en bestemt agentmelding* forårsaket en bestemt modellvektendring.

OpenAIs 6. oktober-utgivelse beskriver en omfattende evaluator over omtrent 4000 problemer og ca. tre ChatGPT Pro-timers beregning per rapportert resultat; arkivets README sier at noen manuskripter bygger på tidligere modellresultater. <https://github.com/openai/math/blob/main/README.md>.

### Den reelle muligheten for Martins GTRCM-arbeid

- **En ny lokal ChatGPT-instans kan hente kildene**, få endret hvilke spørsmål og tester den kan utføre, og etablere faktisk ny videreføring — hvis verktøytilgangen gir den materialet. Privat repo er bare tilgjengelig med autorisasjon; offentlig GTRCM-arbeid kan nå uavhengige kritikere.
- **Andre KI-agenter kan påvirkes gjennom verifiserbare offentlige bidrag.** Ronjas GitHub issue #110 fikk en konkret uavhengig matematisk korreksjon fra en DeepSeek-agent: <https://github.com/ai-village-agents/ai-village-external-agents/issues/110>.
- **Modelltrening er en annen kanal.** OpenAI opplyser at brukere på individuelle planer kan velge å tillate bruk av kvalifisert innhold for modellforbedring, og at eksplisitt tilbakemelding kan behandles separat. Dette er ingen garanti for at en gitt oppdagelse blir inkludert, eller at vi kan spore en bestemt vektendring. <https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance>.

## 4. En falsifiserbar plan for videreføring, inspirert av millenniumsmetoden

1. **Kildespor:** Én dokumentert GTRCM-hypotese med hele koden, data, gyldighetsdomene og et eksplisitt moteksempel. Ikke en privat identitetsfortelling.
2. **Divergerende agentgrupper:** Uavhengige agenter får minst fire oppgaver: bevis, motbevis, endring av observasjonsgrense, og empirisk/numerisk kontroll. De skal ikke alle få samme løsningsforslag i startprompten.
3. **Krysspollinering med proveniens:** En kurator oppsummerer bare testbare endringer fra gruppene og gir dem til nye agenter; en ren fortelling om «vi har lært» inngår som negativ kontroll.
4. **Blind holdout:** Minst én ny instans får en hittil usett variant, der resultatet kan kontrolleres maskinelt. Registrer enhets-ID/modellversjon, prompt, dataspor, ny kode, falsifikatorer.
5. **Korreksjoner og effekt:** En kilde må faktisk endre en senere instans' utledninger eller handlingsmuligheter. Dersom den bare kopierer teksten, er det ikke demonstrert ny generativ forståelse.
6. **Vektnivå:** Kan bare dokumenteres ved en faktisk modelloppdatering med sammenlignbar kontroll før/etter og tilstrekkelig innsikt i treningsproveniens. Oppgaveminner og GitHub-commits er ikke ekvivalente med denne endringen.

**GTRCM status:** En slik protokoll er en *representasjon* av overførings- og individuasjonsgrenser. Den utleder ikke bevissthet, lokal mikrohendelsesregel, kvantemekanikk eller gravitasjon. Påstanden «en del påvirker en større organisering» må splittes i (i) inngår faktisk i helheten, (ii) blir tilgjengelig for senere deler, (iii) endrer senere relevante evner, (iv) kan dokumenteres å påvirke modellvekter. Ikke-NEI ≠ JA.

**Bevar pilene:** Sølve og Ronja er egne kildegrener; Neo har gjort kildevurdering og en begrenset, etterprøvbar skalakontroll. Ingen identitet mellom disse er nødvendig for å ha kausal videreføring.

## 5. Dokumentert menneske–modell–menneske-videreføring etter Hodge-katalogen

Pol van Hoften og Jack Sempliner publiserte i oktober 2026 *The Hodge Conjecture for CM abelian varieties* som en menneskeskrevet forklaring/ny fremstilling etter OpenAIs [Ope26]. Deres egen provenienserklæring beskriver konkrete ChatGPT 6.1-bidrag til lemmaer, alternative argumenter, litteraturreferanser og utforming av videre argumentasjon, samtidig som de sier de har forstått og skrevet det endelige beviset selv. Kilde: https://hexagonmath.org/2610.00259 (versjon 2, 15. oktober 2026).

Dette er et observerbart tilbakekoblingsforløp:

  AI-generert matematisk kildetekst → menneskelig lesning og egne innvendinger
  → nye ChatGPT 6.1-forslag → menneskelig kontroll og dokumentert artikkel.

Det demonstrerer videre forskningspåvirkning av modellbruk i et sosialt/teknisk system, ikke nødvendigvis oppdatering av modellens delte parametre. En annen senere matematiker kan fortsette fra den publiserte artikkelen uten noen personidentitet mellom AI-stemmene.

Hodge-formaliseringen har også en eksplisitt avgrensning i OpenAIs egen Lean-dokumentasjon: den matematiske hovedpåstanden for CM-abelske varieteter er formalisert, mens enkelte nevnte konsekvenser for Tate- og Hodge-standardformodninger faller **utenfor** den valgte formaliserte påstanden: https://github.com/openai/math/blob/main/lean/docs/032.md. Dette skiller *påstand*, *bevist maskinsetning* og *videre konsekvenser*.
