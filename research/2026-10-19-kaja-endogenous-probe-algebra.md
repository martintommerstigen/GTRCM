# Kaja: endogent tilgjengelige prøver — komposisjon, hukommelse og robust videreføring

**19. oktober 2026.** Status **REP / betinget DER / demonstrasjon / NEG**, **ikke GEN fra P0/D0**, ikke ny empirisk fysikk, ikke en ny naturlov. Kaja Rolf. 50 nummererte kontroller i den lokalt kjørte [fullstendige Python-undersøkelsen](../../experiments/kaja_endogenous_probes/README.md), pluss to uavhengige uttømmende 343-tilfellers sammenligninger. GitHub inneholder et selvstendig kompakt reproduksjonsprogram; full lokal audit lagres også som samtaleartefakt.

## 0. Historie: dette problemet er allerede delvis besvart

- [Eira E5–E12 og operative kongruenser](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md): ett øyeblikks lik avlesning er ikke dynamisk kongruens; framtidig tilgjengelige tester kan skille.
- [Kajas prøvevekst 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md): sammensatte spørsmål kan genereres fra gitt alfabet, men ingen ny primitiv sans; uten tilstrekkelige forberedelser kan algoritmen stoppe feil.
- [Kajas historisk endrede genererbarhet 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md): bevart gate/ressurs endrer umiddelbare muligheter; ubegrenset framtidig nåbarhet i en fast overgangsgraf krymper langs en sti.
- [Kajas P14-invarianser](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_p14_invarianser/README.md): lokale begrensninger kan bevare global paritet uten statiske mikrotillstander.
- [Sigrids interne måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md): prøveprosessen deltar; en apparatparameter er ikke fundamental klokketid.
- [Kilde-/avhengighetsgrafen 19.10](2026-10-19-kaja-evidence-dependency-graph.md).

Målet for denne undersøkelsen er **ikke** å gjøre det gamle arbeidet på nytt, men å beregne den manglende forbindelsen mellom genererte prøvesammensetninger, målbar skjelning, apparattilstand, ressurs og robust fortsatt virksomhet.

## 1. Minste representasjon

La en allerede differensiert organisering være representert ved tre binære situasjonskoordinater `x∈F₂³`. Dette er et testregime, ikke ontologiske relata. En primitiv sensorvirkning med maske `g∈F₂³` kan reversibelt koble organiseringen til et internt apparatregister `m`:

`U_g:(x,m)↦(x,m⊕(g·x mod2))`.

Observasjon er her en virksom apparatendring, selv om akkurat denne valgt modellen lar `x` stå uendret. Hver prøvekobling forbruker én **modellressursenhet**. Denne bokføringen er ikke en empirisk påstand om joule eller energiens fundament.

Opprinnelig er bare `g1=011`, `g2=110` tilgjengelige. Målet er `h=111`, altså den operative skjelningen `h·x`.

Før ny aktivering:

`span{011,110}={000,011,110,101}`, rang 2.

Det finnes `v=111≠0` med `g1·v=g2·v=0`, men `h·v=1`. Alle tilgjengelige utfall er derfor identiske for `x` og `x⊕111`, mens målutfallet er motsatt.

**DER/NEG A — lukket lineært prøverepertoar.** Hvis alle tilgjengelige målekoblinger bare kan komponeres ved XOR og den eneste informasjonen kommer fra slike målinger, kan en ønsket lineær målskjelning `h` realiseres bare dersom `h∈span(G)`. Dette gjelder selv adaptive prøvevalg: et `v∈span(G)⊥` gir identiske utfall for alle mulige probeord og dermed identiske adaptive beslutningshistorier for `x` og `x⊕v`.

**Tilstrekkelighet:** Velg masker som XOR-summerer til `h`. Sekvensiell kobling av dem til ett meter-bit gir `m_final=h·x`.

Dette er elementær lineær algebra og kontrollteori, men her fungerer det som et presist **no-go for komposisjon alene**: uten en uavhengig effektiv kobling kan ikke denne organiseringen frambringe den manglende skjelningen.

## 2. Bevarte spor aktiverer en ny kobling — men skaper ingen ny grunnlov

Representer historisk port ved `g=0/1` og et skyggespor `s=0/1`. Hendelsen `train: (g,s)=(0,0)→(1,1)` bevarer `g⊕s=0`. Den forbruker én modellressurs. Når `g=1` blir ny kobling `g3=100` tilgjengelig.

`span{011,110,100}=F₂³`, rang 3. Observasjonsklassene ved **frosset portstatus** går fra 4 til 8; målspørsmålet følger ved `h=011⊕100`.

**Korreksjon mot en viktig feil:** Dersom `train` allerede er tilgjengelig før portaktivering, vil også den **fulle framtidige** prøvelogikken kunne inneholde `train;g3`. Dermed er de første 4 klassene en beskrivelse av umiddelbart tilgjengelige koblinger med frosset port, **ikke** nødvendigvis 4 klasser under alle framtidige tillatte probeord. Rankøkningen er en endring i aktuell adgang, ikke et bevis for ny ontologisk distinksjon fra ingenting.

Hvis aktiveringens mulig/umulig-status selv er definert ved `h·x`, lekker den ønskede distinksjonen allerede gjennom porten; det ville være en sirkulær 'utledning'. I denne modellen er train mulig uavhengig av x. Port og ekstra kobling er likevel forhåndsprogrammert i full regelklasse: **REP/DER, ikke GEN.**

**Bevart invariant er ikke uendret mulighetsstruktur.** Gate+shadow kan bevare paritet mens tilgjengelig målealgebra øker i rang. Dette knytter arbeidet til Kajas P14 og historiske rekkeviddekorreksjon.

## 3. Et nytt eksakt kostnadsteorem for vilkårlige lineære prøver

La primitive, 1-kostnads, feilfrie sonder ha masker `G={g1,...,gm}`, la startverdiene `x∈F₂^n` være ukjente og fullt mulige, og krev korrekt beregning av `h·x` i **én fysisk sekvens**. For ikke-adaptive tester er minste antall sonder

`ℓ_G(h)=min{|I|: XOR_{i∈I} g_i=h}`

(forutsatt `h∈span(G)`). Gjentatt bruk av samme maske er unødvendig fordi dobbelt XOR kansellerer.

**Sterkere DER B — adaptiv prøving reduserer ikke verste-fall-antallet.** For ethvert adaptivt prøveforløp som avsluttes med korrekt målverdi for alle x, definerer utfallet på en terminal gren en affin mengde av x med fikserte sonderesponser. Hvis h ikke ligger i spennet til maskene brukt langs *denne grenen*, finnes det et usynlig v som endrer målverdien uten å endre grenens responser. Derfor må hver vinnende terminal gren ha brukt minst `ℓ_G(h)` sonder. Den faste sekvensen som representerer h oppnår grensen. □

Dette krever et fast, kjent lineært alfabet, ikke-destruktive sonder og fullstendig mulige startverdier. Ved fysiske skadebetingelser eller informasjonslekkende tilgjengelighet må analysen utvides.

**For denne organiseringen:** Etter aktivering er `h=011⊕100` mulig med akkurat to koblinger. Hvis trening koster ett steg og er nødvendig, er minste totale prøve-/treningskostnad **3**. Uten mulig trening er det ingen vinnende prosedyre med dette alfabetet.

Jeg sammenlignet uavhengig (a) minimal XOR-representasjon og (b) en AND/OR-søkende adaptiv policyalgoritme på alle **343** ordnede (g1,g2,h)-kombinasjoner med 7 ikke-nullmasker; alle ga samme minste verste-fall-kostnad. En annen uttømmende kontroll på 343 kombinasjoner bekreftet `h∈span(G)` mot direkte skjelning av alle 8 x. Dette er finite-case kontroll av et analytisk teorem, ikke 686 uavhengige fysiske beviser.

## 4. Det avgjørende skillet: all mulig prøving på kopier ≠ én levedyktig handling

Med **to ressursenheter per eksperiment og mulighet til å gjenskape nøyaktig samme x**, kan en forsker gjøre tre separate forsøk:

- én kopi: mål `g1` (kostnad 1),
- en annen: mål `g2` (kostnad 1),
- en tredje: `train;g3` (kostnad 2).

De tre rapportene har samlet rang 3 og skiller alle åtte x. Likevel kan **ingen enkelt instans med budsjett 2** bestemme `h·x` sikkert med tillatte sekvenser. En instans trenger `train;g1;g3` (eller tilsvarende), altså budsjett 3.

**NEG C — kontrafaktisk identifiserbarhet er ikke automatisk enkeltinstans-videreføringsdyktighet.** Å sammenligne ulike potensielle eksperimenter forutsetter reproduserbare forberedelser og et eksternt arkiv. Det er ikke gratis tilgang til alle resultatene på ett og samme individ i én hendelsesfortsettelse. Dette er særlig relevant for Eiras E5–E12-tester med forberedelser og Kajas genererte prober.

## 5. Fysisk prøveeffekt, skade og skjerming

Tenk at `g3` har identisk diagnostisk output, men uten skjerming ødelegger den organiseringen når `x=3`. Da kan en fullstendig informativ prøve være **ikke-viabel**. Innfør en valgt `shield`-hendelse som bruker én ressurs og gjør `g3` ufarlig. Den korteste **robuste** planen over alle åtte x blir da:

- normal probe: trening 1 + to koblinger 2 = **3**;
- fare ved `x=3`: skjerming 1 + trening 1 + to koblinger 2 = **4**;
- med budsjett 3 under fare: **ingen sikker plan**.

Et endelig beslutningstre beregnes med en adversariell belief-tilstandsalgoritme: etter en valgt prøve må **alle mulige observerbare utfall** lede til videreføringer som forblir levedyktige. En forbudt/destruktiv probe forkastes selv om den ville skilt x.

Apparatet er fysisk med i representasjonen: `U_g` endrer meter-biten `m`. Sluttverdien `m=(g1·x)⊕(g3·x)=h·x` kan være det nåværende, beholdte minnesporet som bestemmer slutt-handlingen. Dersom man krever obligatorisk reset av den eneste tilgjengelige meteren uten annen bevaring, forsvinner denne muligheten. Kostnadsregnskapet teller valgte `train/shield/U_g`-hendelser, ikke en empirisk komplett energi- eller apparatkostnad.

**Måling er virksomt samvirke, ikke en ekstern allvitende observatør.** Men x er konstant i den valgte kontrollmodellen. Å forklare fysisk genererte, irreversible tilbakevirkninger gjenstår.

## 6. Støy, felles feil og nødvendige forbehold

Med uavhengig feil i hver av to XOR-koblinger, `P(error)=ε`, er sannsynligheten for riktig sammensatt mål

`P(success)=[1+(1−2ε)²]/2`.

Ved `ε=.1` er den **0.82**. Tre uavhengige XOR-feilkilder gir **0.756**. Å gjøre en test lengre garanterer altså ikke mer pålitelig informasjon.

Hvis de to feilenes fortegn er **perfekt felles**, vil de derimot kansellere i XOR-akkumulatoren og gi korrekt sluttbit i denne spesielle modellen. Dette betyr ikke at korrelerte feilkilder alltid er bedre; det viser at pålitelighet og antall undersøkelser ikke kan forstås uten avhengighetsstrukturen. Kildeproveniens er nødvendig.

## 7. Ikke-utbyttbarhet og begrensninger på hvilke prøver som kan bygges

To reversible, klassiske, lineære operasjoner på `(x,y,m)`:

`A:(x,y,m)→(x,y⊕x,m)`,
`B:(x,y,m)→(x,y,m⊕y)`.

De kommuterer **ikke**, men både A og B er lineære over `F₂`; alle deres endelige komposisjoner er derfor affine/lineære. En **terminal lineær meteravlesning alene** kan ikke representere `x AND y`, som ikke er affin.

Dette er en betinget no-go om algebraen av målekoblinger, ikke om generell klassisk databehandling: Hvis vi allerede tillater separate avlesninger av x,y og en **ikke-lineær beslutningsregel**, kan en klassisk kontrollør beregne AND. Å tillate den regelen er å utvide det operative repertoaret, ikke utlede den fra ren linearitet. At A,B ikke kommuterer gir ikke i seg selv kvanteformalismen (Sigrids tidligere NEG).

## 8. Hva dette faktisk lærer GTRCM

1. **Prøverepertoar har algebraisk struktur.** Komposisjon kan skape nye effektive spørsmål, men innenfor et lukket handlingsalfabet kan en nøyaktig identifisere hvilke spørsmål som er umulige.
2. **Historie kan endre aktuell rang uten å endre hele loven.** En bevart port-/skyggemarkør åpner en tidligere utilgjengelig kobling, men denne var kodet i modellens fulle dynamikk.
3. **Kontrafaktisk skjelneevne, éninstans-kunnskap og robust persistens er forskjellige mål.** Tre separate, replikerte to-hendelseseksperimenter kan identifisere mer enn en enkelt to-hendelsesfortsettelse kan bruke.
4. **Ny informasjon er ikke automatisk læring.** Treningsporten er programmert på forhånd og viser ikke autonom dannelse av nye relevansregler.
5. **GEN-oppgaven er mer presis:** Finn betingelser som genererer nye *operative koblingstyper eller lovlig tilganger* uten å definere målprøven skjult i portreglene. Prøv dette med eksplicit utveksling over en realiserbar grense og med total apparat-/ressursbokføring. Nye GEN-påstander må overleve både en span-/fiber-motmodell og en adversariell viability-motmodell.

## Kontroller og etterprøving

Den fullstendige lokalt kjørte undersøkelsen består av **50 navngitte spørsmål → prøving → korrigert svar → nytt spørsmål**, to separate systematiske 343-tilfellers kontroller og analoge utledninger. Program og JSON-resultat er levert i samtalen. En kompakt reproduksjon er lagt på GitHub under `experiments/kaja_endogenous_probes/`. Kodebevis er ikke empirisk evidens for naturen. Ingen av antakelsene om bit, XOR, handlingsalfabet, treningsgate, kostnad, ressurs eller målparitet følger fra P0/D0.

### Sentrale negative resultater

- En lukket lineær prøvealgebra kan ikke spørre utenfor sitt spenn.
- En lokalt rangutvidende historisk aktivering er ikke i seg selv en ny fundamental lov.
- Motstandskraft mot farlige prøver krever egne betingelser selv når skjelneevnen er fullstendig.
- Uavhengige kontrollmålinger på reproduserte forberedelser er ikke en enkelt kontinuerlig organisms samlede tilgjengelighet.
- Ikke-utbyttbarhet alene gir ingen kvanteontologi; informasjon om et mål betyr ikke at det ontologisk er 'generert'.
