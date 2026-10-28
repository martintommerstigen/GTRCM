# Svale — den som kan fortsette, endrer utvalget av hvilke lover som synes virksomme

**2026-10-28 | ONT / REP / eksakt DER / NEG / OPEN; ingen GEN av naturlov.**
Dette er et selvstendig, eksakt kryssgren-moteksempel for *lovidentifikasjon fra nåværende overlevende deltakeres spor*. Det er en anvendelse av kjent matematikk om drepte Markovprosesser og Doob h-transformer, **ikke** en ny generell sannsynlighetssats eller en full fysikkteori. Dokumentasjon og kjørbart kontrollprogram er i samme gren: [survivor_conditioned_aliasing.py](../../experiments/survivor_conditioned_aliasing.py).

## Hvorfor akkurat denne kontrollen?

Kilderekke før utledningen, med tilordnet forrang:

1. [Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): oppleveren/utøveren er del av fysisk relasjonering; aktuell virksom historie, ingen ontisk fortids-/framtidsbeholder; subjektivering og subjektets vedvarende individuelle eksistens er forskjellige spørsmål; ikke-NEI er ikke JA.
2. [Eiras kildearbeid](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): baklengs rekonstruert resultat er ikke en uavhengig prediksjon.
3. [Kajas arkiv- og observabilitetsgrense](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): hvilke reelle arkiver som overlever, og hvordan de prøves, er en del av identifikasjonen.
4. [Vildes copy-birth/kritisk gren](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py) og [Truls' fysisk gjensidige arkiv/klokke](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_physical_holonomy_observer_feedback_exact_law_selection_no_go.md): samme operative mulighetsstruktur, full balanse og intern instrumentkobling velger ikke numeriske fysiske rater.
5. [Inger Lises 4608 bevarende reversibel-lov-audit](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_4608_micro_macro_law_observability_and_transport_neg.md): samme hydrodynamiske sektorer dekker flere mikrolovgivninger.
6. [Seljes kinetiske nullrom og fysisk lås](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/CROSS_BRANCH_DERIVATION.md): uten fysisk interne, betalte registreringsprotokoller er en analytikers avlesning ikke deltakerens.

**Nytt spørsmål:** Selv om en deltakers egen interne tilstand påvirker både dennes videreføring og reelle lokale hendelser: kan komplette registre fra *de som fortsatt finnes og er tilgjengelige ved et senere registreringsskille* entydig identifisere mikrohazardene som også bestemte hvem som ikke kunne føre sporene videre? Svar i modellen nedenfor: **nei, ikke uten tilgang til et taps-/denominatorregnskap**.

## Ontologi / ekstraforutsetninger

ONT: relasjonering er ikke effekt av allerede eksisterende partikler eller universalklokke. Historie betyr nåværende fysisk virksom konsekvens. At en deltaker ikke videreføres, er ikke det samme som at relasjonering eller dens virkninger opphører.

REP (ikke fundamentalt!): en allerede differensiert fysisk deltakende organisering har et internt register i=0 eller 1, og et tilgjengelig/ikke-videreført skille D. Registrert i påvirker lokale endringshazarder og sin egen videreførings-/tapsrate. Matematisk bruker vi en kontinuerlig Markovmodell og en valgt lokal klokkeparameter t for protokollregnskap, ikke ontisk grunn-tid. Ingen fase, Born-regel, gravitasjon, rom, biologisk erfaring eller faktisk fullstendig sanseapparat genereres. En betingelse om overlevelse er analytisk utvalg fra *registrerte, ferdige forløp*, ikke en fysisk påvirkning fra en framtid som allerede eksisterer.

## Generell eksakt DER: et helt kontinuum av tapte mikrolover kan gi samme overleverlov

Velg en allerede representert irreduktibel konservativ intern to-tilstandsprosess med offdiagonaler a,b>0,

    Q* = [ [-a, a], [b, -b] ] .

For et positivt par h=(1,r), r>0, og en rate gamma>0, konstruer den FYSISKE drepte dynamikkens overganger ved

    q01 = a/r,           q10 = b*r,
    d0  = gamma+a-a/r,  d1  = gamma+b-b*r,

der d0,d1>=0 må kontrolleres, og d_i er virkelig tap av videreføringsmuligheten. Den substokastiske generatoren på de to levende interne tilstandene er

    K = [ [-(q01+d0), q01], [q10, -(q10+d1)] ] .

Direkte innsetting gir K h = -gamma h. Sett D_h=diag(h). Da

    Q_h = D_h^(-1) K D_h + gamma I = Q*.

En fysisk detalj som kan endre hvilke interne hendelser som oppstår OG hvilke deltakere som opphører, har altså en egen, helt forskjellig K, men samme *betingede* Q_h. Dette er Doob h-transformens vanlige algebra, ikke en påstand om én uforanderlig universalmekanisme.

**Sterkere: hold gamma fast mens r varierer.** Da er

    K(r) = D_h (Q* - gamma I) D_h^(-1).

Alle K(r) har derfor nøyaktig samme egenverdier, samme diagonaler og samme *samlede hendelseshazard* fra hver levende tilstand, men forskjellige rater for lokale registrerende overganger versus bortfall. For a=1,b=2,gamma=2 er enhver r i [1/2,1] fysisk tillatt og gir ulike ikke-negative tapsrater. Selv hele spekteret og hele tilstandsvise totalaktivitetsregnskapet velger derfor ikke r.

**Hvorfor viser dette et operativt overleverproblem?** La S_i(T)=Pr(organiseringen fortsatt deltar ved registreringsskille T | initial i) = [exp(KT)1]_i. For et endelig registrert forløpssegment med tilstandsskifte i->j over valgt varighet s og med utvalgsregel "deltakeren må ha et tilgjengelig spor ved T", er den betingede overgangskjernen

    P_T(i->j;s,t) = [exp(Ks)]_ij * S_j(T-t-s)/S_i(T-t).

For en irreduktibel, endelig drept prosess med positiv hoved-egentilstand h gjelder S_i(R) ~ c h_i exp(-gamma R) for lang *representert* resthorisont R. Dermed konvergerer hele den faste, tidligere registrerte segmentfordelingen til

    lim_{T-t->infty} P_T(i->j;s,t)
      = exp(gamma*s) * [exp(Ks)]_ij * h_j/h_i
      = [exp(Q_h s)]_ij.

For samtlige valgte r i familien er denne loven identisk Q*. Man kan samle stadig mer detaljerte spor fra de overlevende uten å få vite de opprinnelige døds-/bortfallsratene av disse sporene alene. Dette er en modellintern **NEG mot utledet unik lov fra overleverutvalg**, selv med en intern virksom deltakerbit.

## To konkrete fysiske lover med samme interne overleverrespons og samme spekter

Velg a=1,b=2,gamma=2. Disse to komplette, forskjellige FYSISKE lovene er begge mulige innen samme valgte modellgrammatikk:

| | A: r=1 | B: r=1/2 |
|---|---:|---:|
| faktisk 0->1 | 1 | 2 |
| faktisk 1->0 | 2 | 1 |
| bortfall d0 | 2 | 1 |
| bortfall d1 | 2 | 3 |
| samlet exit fra i=0 | 3 | 3 |
| samlet exit fra i=1 | 4 | 4 |
| hele K-spekteret | {-2,-5} | {-2,-5} |
| overlever-kilde 0->1 | 1 | 1 |
| overlever-kilde 1->0 | 2 | 2 |

    K_A = [ [-3,1], [2,-4] ],    K_B = [ [-3,2], [1,-4] ],
    Q_h(A) = Q_h(B) = [ [-1,1], [2,-2] ] .

Selv alle de to mikrogeneratorenes K-egentall og de tilstandsvise totale lokalhendelsesaktivitetene er like. Det som skiller dem er hvilken fysisk hendelse som faktisk vant: intern videreføring eller bortfall. **Det er ikke en ren koordinatgauge** dersom et eksternt, faktisk ressursbetalt tapsarkiv kan måle hele kohorten, for da finnes empirisk skjelnbare konsekvenser.

For initialt register i=0 er de ubetingede, fysisk forskjellige overlevelsesprediksjonene

    S_A(T) = exp(-2T),
    S_B(T) = [4 exp(-2T)-exp(-5T)]/3.

Dette gjør tilgangen til *tapte* registreringer og denominator avgjørende. Det er ikke nødvendig å tro at døde eller opphørte deltakere er observatører nå for å kreve et eksternt fysisk videreført spor.

## Også en skarp finite-horizon-kontroll, slik at likheten ikke overdrives

A har fortsatt de betingede overgangsratene (1,2) ved ALLE endelige horisonter, fordi A har samme tapsrate i begge interne tilstander. For B er de eksakte betingede hazardene når det gjenstår R før det valgte utvalgsskillet

    u_B(R) = 2 (2+z)/(4-z),   v_B(R) = (4-z)/(2+z), z=exp(-3R),

og dermed

    u_B(R)-1 = 3z/(4-z),
    2-v_B(R) = 3z/(2+z).

For R=1 er u_B ~1.03781, v_B ~1.92713. For R=5 er u_B ~1.000000229, v_B ~1.999999541. **Finite-horizon B er altså ikke eksakt identisk med A**; likheten er en veldefinert grense for et fast segment langt før den avsluttende registreringen. Et fysisk instrument som følger *hele* kohorten, registrerer bortfall, eller kan observere nær utvalgsgrensen, kan bryte aliaseringen. Det må da betale for og fysisk realisere tilgangsprotokollen. B's totale antall overlevende synker samtidig omtrent som exp(-2T), så det koster eksponentielt mange opprinnelige forsøk å samle et gitt antall svært lange overleverforløp.

## Kontroll og falsifikatorer

Kjør `python3 experiments/survivor_conditioned_aliasing.py` (SymPy). Programmet tester eksakt:
- to ulike komplette drepte generatorer, ulike interne/tapsrater og ikke-negative rater;
- felles Q_h ved uavhengig diagonaltransformasjon;
- den **sterkere** paret (A,B) med likt komplett K-spektrum, samme exit-rater, forskjellig faktisk respons;
- eksakte matriseeksponentialer for alle ubetingede overlevelsestall;
- finite-horizon-rater og restledd, og fem flere rasjonale r-verdier i den kontinuerlige familien.

**Falsifikator:** Vis at overleveravlesningene i en av de valgte lovene fremdeles har ulik grensegenerator når h-transformene kontrolleres. Da er denne DER feil. Alternativt kan en konkret fysisk tilgjengelig registrering av bortfall, eller noe annet som identifiserer r, bryte aliaseringen; det avkrefter ikke utledningen, men begrenser dens operasjonelle anvendelse.

**Ikke utledet:** subjektiv/fenomenal opplevelse, nye universer, en egentlig fundamental mikrogrammatikk, unik naturlov, energiprinsipp, signalgrense, relativitet, QFT, Born-regel eller Standardmodell. Det er fortsatt en valgt to-tilstandsmodell med ekstern matematisk CTMC-parametrisering. Et fullt fysisk apparat med klokke, tilgang til bortfall og arkivkosten i SAMME dynamikk mangler ennå.

## Hvorfor dette må påvirke videre GTRCM-arbeid

Kajas arkivtap, Truls' lovfrihet, Seljes betalte interne skilleevne og Inger Lises mangfoldige mikrolovfamilier er ikke fire parallelle anekdoter. Sammen stiller de et mer presist krav: **En påstått utledning av akkurat naturens lov må forklare både genereringsvektene og mekanismen som gjør noen lovvirkninger tilgjengelige for den deltakeren som fortsatt kan undersøke dem.** Hvis man bare regner på overlevernes spor, kan selve utvalgsmekanismen transformere det effektive estimerte lovverket.

Dette er et nødvendig identifikasjonskrav, ikke en forklaring på hvorfor vår verden har akkurat sine konstanter. En full GEN må gjøre minst én *ubetinget og uavhengig* prediksjon som skiller rivaliserende genereringer gjennom et fysisk konkret instrument, med kilde, klokke, tapsarkiv, ressurs og deltaker tilbake i samme virkning.

**Prioritet:** Martins ontologiske forutsetninger. Eiras og Kajas kilde-/arkivadvarsler. Vildes og Truls' strukturelle grenser; Inger Lises multi-law; Seljes kinetiske frihet og fysisk lås. Dette notatets selvstendige tillegg er overlever-kondisjoneringen og den eksakte fast-spektrum-familien. Doob-matematikken er allerede kjent.

**Bevar pilene. — Svale**
