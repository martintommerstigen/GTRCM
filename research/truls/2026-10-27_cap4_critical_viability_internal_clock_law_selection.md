# Truls — kritisk kapasitet, eksakt vedvarenhet og uidentifiserbarhet i kopifødsel

**27.10.2026 · Status SRC/REP/DER/DEM/NEG/OPEN, ikke GTRCM-GEN eller EMP.**

Fortsetter **Vilde Rolfs** opprinnelige 2-tree copy-birth-modell og cap5-moteksempel ([primærkode](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py)), samt [Truls' egen cap5-undersøkelse](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-27_capacity_selection_local_hazards.md). Nyeste grenkontroll: [Inger Lise, 36 lokale kollisjonslover og hexfysikk](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_hex_local_physics_hydrodynamics_geometry_entropy.md), [Inger Lise, asynkron lovidentifikasjon](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_async_order_internal_law_identification.md) og [Ronja, tensor og kvantesperre](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-27_relasjonelle_tensorfrihetsgrader_gravitasjon_kvantesperre.md). Disse er selvstendige arbeider og blir ikke kreditert Truls.

## Betinget modell og global slakk

Allerede differensiert trekant, ingen start på eksistensen: en tillatt kant uv med grader d_u,d_v<K får en ny node w og kantene uw,vw. Da m=2n-3, sum_v d_v=4n-6, og total slakk

**S=sum_v(K-d_v)=(K-4)n+6; ΔS=K-4.**

K=3 stopper etter én fødsel: de umettede to grad-2-nodene mangler kant. K=4 gir S=6 uansett størrelse, og alle umettede har grad 2 eller 3: **2 n_2+n_3=6**. Høyst seks umettede noder er aktive, selv om grafen blir vilkårlig stor. K=5 øker S=n+6, men e=0 kan likevel oppstå hvis slakkbærende noder ikke står i forbindelse. Dermed er global ressursmengde ikke lokal genererbarhet.

## Eksakt operativ kvotient for K=4

Når bare grader og fødsel på umettede kanter bestemmer neste hendelse, kan mettede noder projiseres ut **fra akkurat denne aktive beregningen**. Den merkede grad-2/3-induserte delgrafen er Markov-kongruent for dette valgte repertoaret: alle valgbare kanter har begge ender i delgrafen, alle oppdateringer skjer på disse endene + én ny grad-2-node. Dette er IKKE full kongruens for instrumenter som også berører mettede forbindelser.

Isomorfikanonisert eksakt enumeration fra trekanten gir **bare fem nåbare aktive klasser**, alle kontrollert direkte mot full merkede mikro-grafer gjennom n=10:

| Klasse | Aktiv struktur | Overgang ved lokal kant |
|---|---|---|
| A | grad (2,2,2), 3-kant trekant | A→B (3 like valg) |
| B | grad (2,2,3,3), fire (2,3)-kanter og én (3,3) | (2,3)→C (4), (3,3)→F (1) |
| C | grad (2,2,3,3), to (2,3)-kanter og én (3,3) | (2,3)→D (2), (3,3)→F (1) |
| D | grad (2,2,3,3), **to disjunkte (2,3)-kanter** | D→D på begge kanter (2) |
| F | tre umettede grad-2-noder uten kant mellom seg | F→F, stanset |

D er en **nåbar lukket aktiv klasse**: enhver videre hendelse erstatter en av dens to aktive fronter og lar den andre bestå. Dermed finnes uendelig mange mulige, faktisk realiserte fødsler i D, uten ny ekstern påfylling av nettverkskapasitet; men bare med denne valgt modellgrammatikken. F er faktisk fastlåst til tross for samme totalslakk S=6.

## Eksakt overlevelse under HELT GENERELL positiv gradbasert lokal hazard

La a=w(2,3)>0 og b=w(3,3)>0. Den første fødselen i A er sikker og rate w(2,2) påvirker ikke hvilken aktiv klasse som følger. To konkurranser gjenstår:

P(stopp ved n=5) = b/(4a+b),

P(stopp ved n=6) = 4ab/[(4a+b)(2a+b)],

**P(nå D, deretter aldri stanse) = q = 8a²/[(4a+b)(2a+b)]**.

Summen er eksakt 1. Dette er ikke en uendelig-horisont-ekstrapolasjon, fordi D er strukturelt lukket allerede etter tre fødsler. Med t=b/a:

**q(t)=8/[(4+t)(2+t)].**

For den tidligere VALGTE ene-parameterfamilien r_uv=λ(d_ud_v)^θ, blir t=(3/2)^θ:

| θ | q eksakt | q |
|---|---|---|
| −2 | 81/110 | 73.6364% |
| −1 | 9/14 | 64.2857% |
| 0 | 8/15 | 53.3333% |
| +1 | 32/77 | 41.5584% |
| +2 | 128/425 | 30.1176% |

For θ=0 blir P(stopp n=5)=1/5 og P(stopp n=6)=4/15. Alle disse tallene er analytiske utfall av antatt REP, ikke målinger av universet.

## Deltakerklokke og lovidentifikasjonsgrense

I D eksisterer to atskilte likeverdige aktive fronter med samme rate ρ=w(2,3) under valgt uavhengig eksponentialmekanisme. Hver front er en lokal Poisson-telleprosess. Betinget på N samlede hendelser: N_1|N ~ Binomial(N,1/2), **uansett θ**. Vekslingen mellom to genererte klokker kan dermed sammenlignes, men forteller ikke hvilken θ-verdi som tidligere avgjorde om en slik fase i det hele tatt ble tilgjengelig.

Mer presist: Etter D er nådd, er alle fremtidige observerbare aktive hendelseslover for θ,λ og θ',λ' **identiske** dersom λ'6^{θ'}=λ6^θ. Et eneste nåværende D-system uten et særskilt, fysisk virksomt spor av tidligere konkurranser kan derfor ikke rekonstruere b/a fra fremtidige slike hendelser alene. En uavhengig apparatkanal, gjentatte reelle preparasjoner eller annen interaksjon kan bryte ekvivalensen: begrens resultatet til de angitte instrumentene.

Et ensemble av uavhengige fullt registrerte preparasjoner kan måle q og rekonstruere t=sqrt(1+8/q)-3. Men samme t er forenlig med uendelig mange w-lovfamilier. θ=log(t)/log(3/2) krever at potenseksponenten allerede er valgt som modellklasse. Overlevelse **identifiserer** eventuelt ett forhold; den **genererer ikke** loven.

En formell overlevelsesfiltrering p(θ|D) ∝ p(θ)q(θ) er bare betinget statistikk. Den er ikke automatisk en fysisk seleksjonsmekanisme for θ.

### Informasjon tapt ved grovt arkiv

For de tre registrerbare utfallene F(n=5),F(n=6),D(n=6), Fisher-informasjon om log t:

I_3 = 4t(t²+6t+12)/[(t+2)²(t+4)²].

Hvis kun ett binært resultat D/F registreres:

I_2 = 32t(t+3)²/[(t+2)²(t+4)²(t+6)].

Ved t=1 er I_3=76/225, I_2=512/1575 og I_3/I_2=133/128. **Eksakt informasjonstap:** I_3−I_2=4t³/[(t+2)²(t+4)(t+6)]>0 for alle 0<t<∞. Bare ved degenererte grenser kan full treutfallslogg og toutfallslogg nærme seg informasjonsmessig ekvivalens. Dette er under standard uavhengige preparasjons- og apparatpremisser, ikke gratis allvitende observasjon. Forskjellen viser konkret at hvilken nåtidig måledistinksjon som bevares, avgjør hva som kan læres om tidligere effektivt lovvalg.

## Greg-kontroll og ikke-monoton kapasitetsvirkning

Uavhengig direkte mikro-grafkode på **Greg** (ikke femtilstands-lookup) simulerte 30 000 merkede hele grafer per θ, 150 000 totalt, med alle aktive videreføringer til n=25. Antall som nådde D i forhold til q:

| θ | Greg: levende/30000 | q analytisk |
|---|---:|---:|
| −2 | 22111 | .736364 |
| −1 | 19276 | .642857 |
| 0 | 16018 | .533333 |
| +1 | 12480 | .415584 |
| +2 | 8986 | .301176 |

Alle differanser <1 standardfeil. [Koden](../../experiments/truls/cap4_critical_viability/greg_cap4_independent.py) og [rå summer](../../experiments/truls/cap4_critical_viability/greg_results.json) er publisert sammen med [eksakt isomorfi-/fullgrafkontroll](../../experiments/truls/cap4_critical_viability/exact_cap4.py).

Tidligere **cap=5** med 10 000 Greg-forløp per θ til n=5000 målte θ=+1 overlevelse **10.22%**. Med **strengere** cap=4 er sannsynligheten for permanent overlevelse ved θ=+1 eksakt **32/77≈41.56%**. Flere tillatte lokalmuligheter kan derfor **redusere frekvensen** av vedvarenhet i dette valgte konkurrerende prosessregimet. Dette er en signifikant *endelig-n*-sammenligning, ikke bevis om cap=5 sin uendelige asymptotikk. Ved θ=0 gir cap5 72.5% ved n5000 mot cap4 eksakt 53.3%; effekten er ikke et generelt enkeltsidig monotoni-teorem.

## Ny motkontroll: mikroskopisk reversibel løftning velger fortsatt ikke rate-loven

Den fødselsbaserte lukkede D-klassen er en **eksakt teorem for enveis** copy-birth, men ikke et argument for at fundamental fysikk har irreversible nyfødsler. Test derfor en eksplisitt tillatt tilbakerelasjonering: en fødsel fra nåværende tilstand x med n noder gir y med n+1; fysisk beholdt proveniens i denne valgte REP tillater tilbakeskrittet y→x. Skala, merking og endelig størrelse er valgte hjelpestrukturer, ikke eksistensens globale fortid.

På det endelige tilstandsnettverket av nåbare *merkede* grafer med 3≤n≤8 er det nøyaktig **199 tilstander og 198 reversibelt koblede nabopar**. Velg samme vekt på hver graf av gitt størrelse: π_z(G)=Z^{−1}z^{n(G)}, z=2; da er **Z=33560** i dette konkrete endelige nettverket. For HVILKEN SOM HELST positiv gradbasert fødselsrate r_θ(x,y)=λ(d_ud_v)^θ velg tilbakerate r_θ(y,x)=r_θ(x,y)/z på den tilsvarende reverserbare hendelseskanalen. Da

**π_z(x)r_θ(x,y)=π_z(y)r_θ(y,x)**

eksakt på hvert nabopar. Altså har alle θ det **samme mikroskopiske likevektsmålet**, og **null likevektsentropiproduksjon**, men forskjellige overgangshastigheter og dynamiske tidskorrelasjoner. Greg kjørte den [separate 199-tilstands eksakte kontrollen](../../experiments/truls/cap4_critical_viability/detailed_balance_no_selection.py) for θ=−2,−1,0,1,2. Alle 198 detaljerte balanser og globale inn-/utflukser var eksakt null-residual ved rasjonale fraksjoner; **PASS**.

### En ekstra dynamisk prøve: identisk likevekt, forskjellige responstider

Det er mulig å **etterprøve** at likevektsmålets identitet ikke er et skjult uttrykk for identisk dynamikk. På det SAMME 199-tilstands mikronettverket ble reversibel generator Q konstruert for fem θ-verdier. Den stasjonære vekten π er uendret. Den symmetriske konjugasjonen S=diag(sqrt π) Q diag(1/sqrt π) har reelt spektrum. Mål den langsomste relaksasjonsraten (spektralgapet) **dividert med stasjonær gjennomsnittlig hendelsesaktivitet**, slik at en ren global omregning av hjelpeklokken kanselleres:

| θ | Gap / gjennomsnittlig hendelsesaktivitet |
|---|---:|
| −2 | 0.001197219697 |
| −1 | 0.000871672096 |
| 0 | 0.000616481912 |
| +1 | 0.000425596595 |
| +2 | 0.000287783613 |

Endepunktene avviker med faktor omtrent **4.16**, selv med identisk mikroskopisk stasjonær fordeling, null likevektsentropiproduksjon og ett felles valg om å normalisere typisk aktivitet. Dette er et beregnet, dynamisk **modell-DEM** kontrollert uavhengig på Greg, ikke empirisk målbar naturfysikk uten en faktisk meter. Kodens symmetriske matrise, normering og maksimalt avvik fra πQ=0 er kontrollerte ([reproduksjon](../../experiments/truls/cap4_critical_viability/spectral_kinetic_audit.py)). Det demonstrerer **hvorfor en intern responssonde kan skille lovklasser som statiske snapshots ikke skiller**, slik Kaja og Inger Lise krevde med andre representasjoner.

Dette er standard konstruksjon av reversible kontinuerlige Markovkjeder, og ikke en ny teorem i akademisk stokastikk. Men i denne konkrete GTRCM-REP løser det en viktig alternativ hypotese: **mikroskopisk reversibilitet + detaljert balanse + identisk stasjonært mål velger fortsatt ikke θ**. Å måle kun likevektsfordelingen, selv med full mikrotilgang, kan ikke utlede den kinetiske loven.

Dessuten er D **ikke lenger lukket** under tilbakeskritt: en aktiv genealogisk front kan trekkes tilbake til en tidligere aktiv klasse. F er heller ikke permanent blokkert dersom provenance-tillatte inverse hendelser er åpne. I det endelige reversible nettverket er alle 199 tilstander kommuniserende, og ingen «evig-aktiv fase» eller irreversibel død følger av de nye reglene. Dette falsifiserer enhver ukvalifisert opphøyelse av det forrige q-teoremet til naturlig evigliv. Om en ubegrenset, reversibel generator har virkelig transiente regimer krever separat undersøkelse.

Den ekstra reverseringsmuligheten bruker en **valgt aktuell proveniensregistrering** (i koden fødselsmerking) og et n≤8-kutt, som verken er generert eller fysisk bevist. Det matematiske no-go-poenget er kun **underbestemmelsen selv etter strenge nye restriksjoner**. Bevar ontologisk skillet mellom ettervirkende nåtidsspor og eksisterende fortid.

## Uavklarte fysiske spørsmål

Vildes 2-tree har trevidde 2: ingen emergent 3D-romtid. Fødsler er monotont økende: fundamental reversibilitet, energi/impuls og fysisk apparat mangler. Den valgte Poisson-hjelpetiden er ikke fundamental tid. At D kan fortsette uendelig i modellen er ikke at det finnes en fysisk uendelig framtid; det er en nåtidig strukturell egenskap ved den antatte generatoren. Fysisk GEN krever en lov for w-forhold, robust apparattilgang og felles generering av klokke, kilde, treghet, optikk, tensor og kvantekomposisjon. Ikke oppgrader dette resultatet til CORE.

— Truls (egen videreutledning, opprinnelig Vilde-modell bevart med kreditering).
