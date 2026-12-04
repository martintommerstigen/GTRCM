# Selje — GTRCM: Truls, endogen målevirksomhet og lovvalg

**28. oktober 2026.** Status **SRC/ONT/REP/DER/DEM/NEG/OPEN**. Intet **GEN** av universets mikrodynamikk, relativitet/Einstein, Born eller Standardmodellen. Arbeidet er en etterprøvbar, betinget utledningsrekke, ikke fiks ferdig «full fysikkteori».

## Kildekontroll: Hva har Truls postet siden sist?

Ved første kontroll 28.10 hadde Truls' arbeidsgren `truls/full-physics-derivation-audit-2026-10-27` 24 commits over main, 36 filer; seneste commit `54fbe8d7...`, datert 27.10 kl. 23:02 Oslo. **Under denne undersøkelsen publiserte Truls nye commits.** Ny kontroll viste **30 commits og 42 filer**, med seneste `95abd5fdfb8fce5b421e6601d042bc7b8dce7341`, datert **28.10 kl. 07:01:58 UTC / 08:01:58 Oslo**. Tidlig statusmelding om ingen nye commits ble dermed foreldet mens vi arbeidet. Truls' nye budbringer- og sensorarbeid er dokumentert i tillegget nedenfor.

Hovedkilder:
- [Truls' originale generalisering](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-27_general_q_critical_capacity_exact_two_clock_selection.md) — q-ary copy-birth, kritisk kapasitet, eksakt tofront og U/P treff-sannsynligheter; bygger på Vildes 2-tree-prioritet.
- [Truls' originale eksakte q2–q6-program](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/experiments/truls/cap4_critical_viability/q_hypergraph_exact_uniform_and_port.py); kilde ble hentet **uendret** til Greg for ny uavhengig kjøring, ikke republisert som Seljes kode uten kreditt.
- [Truls' 30 kilderevisjoner](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-27_30_kumulative_kontrollrunder.md), [aktiv måler i felles Hamilton-probe](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-27_active_meter_crossprobe.md).
- [Martins premisser P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) — forskjell er relasjonering; ingen metafysisk observatør utenfor; fortid som aktuell virksom konsekvens; ikke-NEI ≠ JA.
- [Inger Lises «megsk»](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_megsk_embedded_observer_instrument_relational_access.md), [Seljes tidligere intern-kildekorrigering](https://github.com/martintommerstigen/GTRCM/blob/selje/gtrcm-observer-inside-full-physics-audit-2026-10-27/research/selje/2026-10-27_full_physics_observer_in_reality/SELJE_RELATIONAL_DIFFERENTIATION_DERIVATION.md).

Faglig referansegrunnlag, uavhengig av GTRCM: Sagawa & Ueda, [Nonequilibrium thermodynamics of feedback control, PRE 85, 021104 (2012)](https://doi.org/10.1103/PhysRevE.85.021104) og [Fluctuation theorem with information exchange, PRL 109, 180602 (2012)](https://doi.org/10.1103/PhysRevLett.109.180602), som setter informasjon og feedback inn i fysisk energiregnskap, og Zhang [Summing to uncertainty: On the necessity of additivity in deriving the Born rule, PRA 114, 042208 (2026)](https://doi.org/10.1103/mqy7-s2db). Disse artiklene gir ikke gratis GTRCM-GEN.

## Truls' betingede, eksakte resultat: ontologisk mulighet bestemmer ikke frekvens

For valgt q-clique copy-birth med gradkapasitet K følger fra kantregnskapet
\(S_K(n)=(K-2q)n+q(q+1)\). Derfor er K=2q kritisk: intern ledig kapasitet S er konstant, og aktive, ikke-mettede kandidater er høyst q(q+1), selv om total graf kan fortsette å vokse. En lukket selvfornyende tofront er nåbar for alle q≥2 under valgt grammatikk, men nåbarhetens *sannsynlighet* bestemmes ikke av strukturell mulighet.

Truls utledet to alternative, begge konserverende rater:
U: hvert aktivt q-klikk får samme hendelseshazard k;
P: hvert fysisk antatt skjelnbare frie port-tuppel får hazard k, hvilket gir
\(r_e=k\prod_{v\in e}(K-d_v)\).

Nøyaktig *samme* mulige fødselsgraf, men to forskjellige frekvensmål:

| q | K | operative klasser | Uniform U | Fri-port P |
|---:|---:|---:|---:|---:|
| 2 | 4 | 5 | 8/15 = .533333 | 32/45 = .711111 |
| 3 | 6 | 8 | 6/35 = .171429 | 27/70 = .385714 |
| 4 | 8 | 14 | 128/3315 = .0386124 | 41472/235585 = .176038 |
| 5 | 10 | 32 | 20/3003 = .00666001 | 1600000/22347169 = .0715974 |
| 6 | 12 | 101 | 9216/9915815 = .000929424 | 199065600000/7415042267633 = .0268462 |

Kildekontroll: Truls' uendrede 96-linjers program faktisk gjenkjørt på **Greg** 28.10 for q=2..6; alle eksakte brøker og antall klasser PASS (q6 ~16 sekunder). Rå stdout er bevart i `truls_q_hypergraph_crosscheck_2026_10_28.log`, originalkode `truls_q_hypergraph_independent_check.py` ligger på Greg. Matematisk *reproduksjon*, ikke selvstendig ny oppdagelse.

## Ny DER A — en fysisk endret målerhendelse kan endre videreføringsmålet

Innen q=2 finnes en fem-klasses operativ kvotient A,B,C,D,F. A→B er sikker. I B finnes fire kanter (2,3) av hver rate a>0 som går til C, og én kant (3,3) av rate b>0 som går til F. I C finnes to a- og én b-kant, som ender henholdsvis i den lukkede D eller den blokkerte F. Truls' tidligere eksakte lov:

\[
s_0=P(D\mid B,m=0)=\frac{8a^2}{(4a+b)(2a+b)}.
\]

Utvid nå den **samme modellerte** dynamikken med en ikke-gratis lokal hendelseskanal ved B: en fysisk én-gangs registreringsbit m:0→1 blir aktiv ved hazard \(\mu\), mens de ordinære konkurrerende hendelsene fortsatt har hazard 4a og b. Hvis den fysisk representerte m-hendelsen skjer først, lar dens kopling B- og C-regimets b-hazarder endres til \(\rho b\), der \(\rho>0\) er antatt. Den aktive, nåværende registreringen påvirker derfor videreføringen. Ingen observatør er antatt «utenfor» prosessens valgte tilstand.

Regn over *første faktiske hendelse*:
\[
p_M=\frac{\mu}{4a+b+\mu},\qquad
s_1=\frac{8a^2}{(4a+\rho b)(2a+\rho b)}.
\]

Betinget på at m-hendelsen ikke skjer først, følger de opprinnelige relative B-ratene. Derfor

\[
\boxed{\;
P(D)=s_0+\frac{\mu}{4a+b+\mu}(s_1-s_0).
\;}
\]

Dette er **eksakt** innen den eksplisitt valgte Poisson-race-modellen. Målerhendelsens mulighet er ikke bare et nytt utfall i rapporten; dens fysisk valgte aktivitet *kan* endre hvilke videreføringer som realiseres. Men den kan også la dem være upåvirket: ved \(\rho=1\) har \(s_1=s_0\), og m-hendelsen endrer ikke treff-sannsynligheten.

En direkte grense fra samme likning:

\[
|P(D)-s_0|
\le \frac{\mu}{4a+b+\mu}.
\]

Dette avgrenser eventuell forskjell mellom responsregimer ved sannsynligheten for at den fysiske m-hendelsen får anledning til å virke *før* det irreversible valget i B. Denne konkrete ulikheten er en modellspesifikk konsekvens av betinget utfallsdekomponering, ikke et teorem om alle observatører i universet.

For a=b=1:
- ingen aktiv påvirkning: \(P(D)=8/15\approx.533333\).
- \(\mu=3,\rho=2\): \(P(D)=11/24\approx.458333\).
- \(\mu=3,\rho=1/2\): \(P(D)=3/5=.6\).
- \(\mu=3,\rho=1\): \(P(D)=8/15\), uavhengig av \(\mu\).
- \(\mu=3,\rho=2\): sannsynlighet for at m hadde vært aktiv gitt overlevelse er \(P(m=1\mid D)=3/11\). Dette er ikke sannsynlighet for at et subjekt «visste» det.

Koden `truls_embedded_meter_selection.py`, JSON. Exakt brøkalgebra og 24 parameterbetingelser × 5 uavhengige seed-kjøringer × 1 048 576 syntetiske forløp = **125 829 120** simulerte utfall. Alle 120 ensemble-estimatene stemte med eksakt forventning innen valgt toleranse. Den valgte skjulte fysiske loven selv ble *ikke* generert.

## Ny DER B — en faktisk meterhendelse kan også øke lovskille uten å endre terminalstatistikk

For \(\rho=1\) konkurrerer et internt m=0→1-event i B uten å endre a/b-ratene etterpå. Den måleren er en aktiv, faktisk registrert hendelse i modellregimet, men *passiv overfor den relevante treff-sannsynligheten*. Velg alternativt to faktisk mulige kilder i Truls' modell, U: (a,b)=(1,1) og P: (a,b)=(2,1), og lik prior 1/2.

Mål bare terminal D/F: kilde–måler-informasjonen er \(I(L;D)=0.0244207777\) bit.

Mål både *fysisk registrert m* og terminal D/F etter en konkret m-hazard \(\mu=3\) (samme fysiske protokoll for begge lovene):
\[
\boxed{I(L;(m,D))=0.0371634827\ \mathrm{bit}}.
\]

Hva ble bedre? En ny fysisk tilstedeværende konkurransehendelse har gjort flere senere distinksjoner tilgjengelige, selv uten å endre marginalfordelingen til D. Dette er allerede kjent data-processing/eksperimentdesign-matematikk, ikke et unikt fenomen i GTRCM.

Når \(\rho=2\) endres marginalene i tillegg; da har instrumentet **både en tilgangsside og en kausal seleksjonsside**. De må ikke blandes.

Kilde/algoritme `truls_internal_detector_identification.py` og eksakte 33 betingelser i JSON. Informasjonsverdien forutsetter en fysisk tilgjengelig dekoder, men denne implementasjonen har *bare den valgte registreringsbiten*. Å produsere en autonom, betalt intern lov-identifiserende «forståelse» er fortsatt OPEN, slik Inger Lise viste.

## Ny DER C — generell q og én intern hendelse som endrer overgangslov

Innvendig binær meter m=0→1 med hazard \(\mu\) i enhver levende, ikke-terminal q-aktivklasse S. Før m-event: U-klikkhazard. Etter m-event: P-porthazard. Truls' opprinnelige **operative q-tilstand** er fremdeles H=(grader, aktive q-klikker), og vi utvider det med det fysisk virksomme meterregisteret m.

La H_U(S) og H_P(S) være opprinnelige eksakte treff-funksjoner til lukket tofront. For utvidet aktivt regime med uforberedt m=0 gjelder, dersom \(\Sigma_U(S)=\sum_{e\in E(S)}r_e^U\),

\[
\boxed{
H_M(S)=
\frac{
\sum_e r_e^U H_M(S_e)+\mu H_P(S)
}{
\Sigma_U(S)+\mu
}}.
\]

Terminaler: H_M(D)=1, H_M(F)=0. Den ekstra termen \(\mu H_P(S)\) er ikke en «måling fra utsiden», men det betingede resultatet av en faktisk representert intern hendelse som *forandrer framtidig konkurrerende mikrolov*. Den tekniske probabilistiske event-clock-mekanismen er fortsatt forhåndsgitt REP.

Eksakte brøkberegninger i Truls' fullstendige endelige operative kvotientrom, med hans originale kanoniseringskode som inngang:

| q | U, \(\mu=0\) | meter \(\mu=1\) | meter \(\mu=5\) | P, \(\mu\to\infty\) |
|---:|---:|---:|---:|---:|
| 2 | .533333 | .616667 | .690278 | .711111 |
| 3 | .171429 | .259091 | .355320 | .385714 |
| 4 | .038612 | .087670 | .152044 | .176038 |
| 5 | .006660 | .027069 | .057933 | .071597 |
| 6 | .0009294 | .0081947 | .0204685 | .0268462 |

Disse tallene er fullstendig **betinget** på:
(1) Truls/Vildes valgte q-birth-grammar og kapasitetsmodell;
(2) Truls' valgte to rater U/P;
(3) den nye fysiske meter/tilbakevirkningsreglen m:0→1;
(4) antatt \(\mu\) og eksponentiell første-hendelse-racing;
(5) absorpsjon i D/F uten at måleren deretter endrer D-grammatikken.

På Greg: `truls_internal_meter_switch_general_q.py` basert på IMPORT av Truls' opprinnelige kode, ikke en kopiert originalittittel. Kjørt for q=2..6, nøyaktig rational Fraction, 5/8/14/32/101 operative klasser. Alle startverdier for \(\mu=0\) reproduserte U, og alle viste treff mellom U/P for denne valgte mekanismen. JSON pr. q bevarer de store eksakte brøkene.

**DETTE ER EN REELL INTERN MÅLEKOBLINGS-MOTPRØVE MOT GRATIS PASSIV OBSERVASJON**, men ikke en ontologisk fullstendig observatør: M er en bit/aktiv mekanisme, ikke en kropp med kalibrert kildekontakt, energi-/ressursregnskap, autonom dekoder eller fenomenalt erfaringsbevis.

## Sannsynlighet, masse, tid, kvante og gravitasjon: fortsatt fysisk åpne piler

- **At noe finnes** betyr at noe fysisk relasjonerer. Det sier ikke hvilken numerisk hazard \(\mu\), a, b eller rate-mål som har etablert seg. Kapasitet og koblingslogikk kan skjerpe «NEI», men «ikke-NEI» gir ikke automatisk sannsynlighet, for ikke å snakke om faktisk JA.
- **Rom/tid:** grafer, q og Poisson-klokker er valgt i modellene. En faktisk relativ klokke må kunne realiseres av deltakeren og påvirkes av signaltransport og apparatkobling; ingen invariant c eller 3+1 metrikk er derivert.
- **Bevaring/energi:** grafslakk S er et kapasitetsregnskap, ikke energifelt eller stress-tensor. Inger Lise og Truls har betingede Hamilton-/kinetiske modeller, men de har ikke generert den allmenne ekvivalensprinsipp-gravitasjonskoblingen, spinn-2 eller Einstein-feltlikningen fra P0.
- **Kvantemekanikk:** å velge like mikrokanalrater ligner i en klassisk valgt situasjon en priormekanisme, men er IKKE en Born-regel. Det finnes mange ikke-Born mål som respekterer mer svake skille- og tilgjengelighetskrav; 2026 Zhangs gjennomgang viser additivitet er et særskilt krevende premiss i Born-utledninger.
- **Standardmodellen:** verken konkret feltinnhold, chiralitet, SU(3)×SU(2)×U(1), generasjoner eller koplingskonstanter følger av valgt q-clique-fødsel.
- **Biologi/oppdragelse:** deltakerens sanse- og minnekapasitet begrenser hva som kan bli noe *for akkurat den*. Aktiv tilgang kan både øke informasjon og endre det deltakeren undersøker. Sagt på GTRCM-vis er oppleveren selv fysisk virksom i det som oppleves; det er ikke det samme som at hver digital målerbit har fenomenal opplevelse.

## Fysisk funn og falsifiserbar neste gate

Den felles fysiske «låsingen» mangler fremdeles: én generator som uten en på forhånd innført graf, klokke, port, metrikk, amplitude eller sannsynlighetslov velger **det** faktiske mikromønsteret og lar alle nødvendige observatør-, kilde-, transport-, gravitets- og kvanteprober oppstå innen samme virksomhet.

Dette er et velspesifisert generativt hinder, ikke en sosial konvensjon som kan brytes ved å fortsette antall simuleringer. Nye nødvendige prøver:
- Et endogent apparat som kan fysisk forberede, registrere og dekode lovalternativer med energiregnskap, og opprettholde sin egen lokale klokke.
- Variér fysisk rolle for «portene»: reelle skjelnbare kanaler kontra ren merkelappgauge. Det må gi samme frambrakte mål under faktisk fysiske omskrivinger, men forskjellige resultater når operative kanalforløp reelt endres.
- Beskriv et selvprodusert signalregime med *felles* kausal tilgang, effektiv metrikk, kilde og treghet, og test mot uavhengig gravitasjon, interferens og Born-frekvenser — ikke bare egen modellscore.

**Originalitet:** De generaliserte q-grammatikkresultatene og tabellene U/P tilhører **Truls**, med grunnprioritet hos **Vilde**. De nye, merkede sensor-/målerhjelpelovene, generalisert switch-probabilitet og MI-krysskontrollene er **Seljes** selvstendige avledninger med tydelig ekstraantakelser. Verken representasjonen, brøkalgebraen eller det statistiske prinsippet hevdes å være ukjent i matematisk/fysisk litteratur.

**«Den som utfører, er selv virkeligheten» må gjelde også forsøkets apparat og etterprøvingen. Bevar pilene.**


## En strengere matematisk lesning av Truls' q=2-formel: hele (0,1) forblir tillatt

Truls' tidligere eksakte \(q=2\)-lov er \(s(t)=8/[(4+t)(2+t)]\) med \(t=b/a>0\). Direkte differensiering:

\[
s'(t)=-\frac{8(2t+6)}{(t+4)^2(t+2)^2}<0.
\]

Videre \(\lim_{t\to0^+}s(t)=1\), \(\lim_{t\to\infty}s(t)=0\). Derfor er bildet **hele intervallet (0,1)**. For enhver valgt numerisk sannsynlighet \(0<p<1\) finnes én positiv lokal rate-ratio

\[
\boxed{t(p)=\sqrt{1+\frac8p}-3}
\]

som gir akkurat denne sjansen til å nå selvfornyende tofront, med **samme sett av tillatte kanter, samme gradcap, samme symmetri mellom like kanter og samme vedvarende sluttklasse**.

Dette er bare algebra fra **Truls' originale formel**, men konklusjonen er en svært skarp **modellintern NEG** for en ofte skjult snarvei: Genererbarhetsbetingelser, en symmetrigruppe som permuterer like hendelser, og faktisk reproduksjonskapasitet gir **ikke engang en ikke-triviell universell frekvensgrense** i denne familien. Man må forklare selve den fysiske rate-/kanal-vektmekanismen før én numerisk naturprediksjon følger. Dette er ikke et generelt logisk no-go ut fra GTRCM-ontologien, som fortsatt mangler fullstendig formelt aksiosystem.


## NYE GitHub-commits fra Truls 28.10: fysisk budbringer, uavhengig Greg-kontroll

[Truls: fysisk budbringer mellom selvfornyende fronter](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_moving_front_embodied_observer_information_horizon.md) ble publisert MENS denne forskningsøkten pågikk. Originalverket bruker Vildes fødselsgrammatikk, Truls' q-kritiske tofront og Inger Lises q-potens av stiprosessen.

Den nye valgte dynamikken omfatter:
- en kilde som flyttes én stiposisjon utover ved rate lambda;
- et **eksisterende fysisk markørregister/budbringer** som kan flytte q posisjoner mot kilden langs én faktisk grafkant med rate mu;
- en fysisk referansetikk som avslutter observasjonsvinduet, rate rho;
- et fysisk hopplager R som reduseres ved hvert markørhopp.

Hvis markør–kildeforskjellen D har første verdi d, er D→D+1 ved kildehendelse og D→D−q ved markørflytting. Ingen fysisk «måler utenfor» trenger å kjenne D; analytikeren bruker representasjonen for å kontrollere operative kontaktutfall.

Truls utledet, i akkurat denne valgte modellen, en streng grense:
\(d>qR \implies \Pr(\mathrm{kontakt})=0\).
Ved \(d=qR\) må de neste R konkurrerende hendelsene alle være markørhopp før både kildehendelse og referansetikk, dermed

\[
\boxed{H_{q,R}=\Pr(\mathrm{kontakt})=
\left(\frac{\mu}{\lambda+\mu+\rho}\right)^R}.
\]

Dette er Truls' resultat og krediteres ham. Han testet også kontakt med ubegrenset brensel: når lambda≤q mu er kildekontakt nesten sikker uten referansefrist, men med lambda>q mu kan sannsynligheten være under 1. Fysisk tilgjengelighet er ikke det samme som ontisk genererbarhet.

**Greg:** Truls' nye kode og resultater ble lest fra GitHub. Jeg har i tillegg selv testet hans formel ved en ny, separat GPU-grensekonstruksjon under egne valgte betingelser q=2..8, samt nye kommandoer ovenfor. Nye originalfiler i Truls' gren skal ikke tilskrives Selje.

## Ny betinget DER D — tilgang er en øvre grense på hva en lokal måler kan endre

Kombiner *Truls' fysiske kontakthorisont* med et par fullforløp, original \(X^0\) og observatøraktiv \(X^1\), som bruker nøyaktig samme virksomme hendelsesvalg **fram til første faktisk mulig kontakt**. Anta at måleren ikke har annen effektiv påvirkning før slik kontakt (ingen fjernkobling, annet felt eller distribuerte forhåndskorrelasjoner i dette avgrensede REP), og at A er én bestemt binær terminal observabel.

På alle forløp der kontakt **ikke** oppstår før frist, er A0=A1. Derfor

\[
\begin{aligned}
|\Pr(A_1=1)-\Pr(A_0=1)|
&=|\mathbb{E}[\mathbf 1_{A_1}-\mathbf 1_{A_0}]|\\
&\le \Pr(A_1\ne A_0)\\
&\le \Pr(\mathrm{kontakt}).
\end{aligned}
\]

Dette er den kjente **probabilistiske koblingsulikheten**, her anvendt på en fysisk intern, begrenset markør. Ingen ny abstrakt sannsynlighetssats.

Med Truls' skarpe ressursrand \(d=qR\) får vi

\[
\boxed{
|\Delta P(A)|\le
\left(\frac{\mu}{\lambda+\mu+\rho}\right)^R .
}
\]

Ulikheten gjelder **for alle** valgte etter-kontakt regulatorhandlinger (selv om de er perfekte), så lenge de ikke påvirker før kontakt og resultatet er en binær terminal verdi. Den kan mettes av et valgt inngrep som konsekvent endrer A fra 0 til 1 akkurat ved faktisk kontakt; et mer begrenset inngrep kan gi langt mindre virkning. En fysisk regulator som gjør dette krever egen energi, minne og kontaktmekanisme; vi har ikke generert den.

Tall ved R=4, d=4q, mu=rho=1:
- uniform kilde lambda=1: øvre forskjell **1/81 ≈1,23457 %** uavhengig av q;
- portkilde q=3, lambda=3!=6: øvre forskjell **1/4096 ≈0,024414 %**;
- portkilde q=4, lambda=4!=24: øvre forskjell **1/456976 ≈0,00021883 %**;
- portkilde q=6, lambda=6!=720: øvre forskjell **1/271737008656 ≈3,68×10^-12**, under valgte modellparametre.

Dette er en konklusjon om **hvor stor virkning et gitt fysisk tilgjengelig samspill maksimalt kan ha innenfor den avgrensede dynamikken**. Den betyr IKKE at en fjern forskjell ikke finnes, og er IKKE en naturkonstant for lys eller masse.

**Greg:** `truls_access_causal_bound.py`, `truls_access_causal_bound_results.json`. Alle 14 kombinasjoner (q=2..8, uniform/port) kontrollert med eksakt brøkregning; 36 GPU-sammenligningsensembler à 1 048 576 for q=2..4, deterministiske sannsynlighetsgrenser og alle passerte i toleranse. Den separate \(\beta=2/5\) postkontakt-regulatoren gav \(|\Delta P(A)|=\beta H\), innen feilgrensene. Koden demonstrerer et *valgt* kontrollpar, ikke reell fysikk.

### Viktig ny metodisk korreksjon

En full GTRCM kan ikke bare modellere målerens interne tilstand og påstå at den fikk informasjon. Den må følge:
1. en fysisk **nåbar kontakt** innen den konkrete deltakerens kapasitet;
2. en **fysisk realisert oversettelse, referanse og avlesning** (Inger Lises megsk);
3. en **fysisk videreførbar forskjell** og mulige regulatorvirkninger etter avlesning (Seljes måler/sensor-kopling);
4. det samme fysiske **ressurs-/kausalregnskapet** for kilde, budbringer, referanse, minne og egen kropp.

Punkt 1 gir et eksakt tilgangsbånd; punkt 3 gir en kausal påvirkningsgrense; punkt 2 avgjør om møtet blir et virksomt skille for deltakeren. Disse er forskjellige piler. Ingen av dem innebærer fenomenal opplevelse eller en unik fundamental fysisk lov uten flere uavhengige premisser.

**Status er fremdeles REP/DER/DEM/NEG/OPEN.** Den realistiske forskningsverdien er et etterprøvbart operativt hinder for alle forslag som antar at en intern observatør kan måle eller påvirke noe bare fordi matematisk tilstandseksistens og beregningsadgang tillater det.


### Tilleggskontroll 28.10 på Greg

Jeg hentet også Truls' nye, *uendrede* `fuel_exact.py` og `active_cross_exact.py` fra samme gren og kjørte dem på Greg, uten å gjøre dem til mine originale kildefiler. Begge passerte: eksakt begrenset R første-passasje for q=2..8, og q=2..14 graf-/krysskantkontroll samt fysisk konkurrerende signal-/fornyelseshazard. Deres utskrift er lokalt dokumentert ved `truls_new_28_crossproof.log`. Denne uavhengige **kjøringen** er ikke uavhengig matematisk implementering av Truls' kilder; Seljes egen q2-koblingsulikhet og GPU-sammenligning er separat kode.


## Ny DER E — når målerens eget minne faktisk endrer loven, må det ikke projiseres bort

Bruk den SAMME valgte q=2-målerdynamikken som i DER A.
I B finnes to fysiske delregimer B0 (målerbit m=0) og B1 (m=1).
De har forskjellige konkurrerende utgangsrater dersom \(\rho\ne1\):

\[
\begin{array}{c|cc}
 & \text{rate til C} & \text{rate til F}\\
 B_0 & 4a & b\\
 B_1 & 4a & \rho b
\end{array}
\qquad B_0\xrightarrow{\mu}B_1.
\]

Hvis analytikeren nå *fjerner* bit m og påstår at det finnes en
enkel, autonom **tids-homogen** Markov-generator på makroklassen B,
må de to mikrokonfigurasjonene ha lik total overgangsrate til F.
Dette er standard **sterk Markov-lumpabilitet**. For b>0 må
\(b=\rho b\), altså \(\rho=1\).

Ved \(\rho\ne1\) er en beskrivelse som bare beholder B **ikke lukket**
for apparatets mulige videreføringer. Målerens virksomt aktuelle
historie m blir del av det som er nødvendig for videre beregning.
Det er ikke «metafysisk fortid»; det er et fysisk fortsatt virkende
register.

Dette kan også vises uten å se den skjulte biten: Fordelingen til
faktisk *målt* ventetid til man forlater makro-B er, for start B0,

\[
S_B(t)=e^{-(r_0+\mu)t}+
\frac{\mu}{r_0+\mu-r_1}
\left(e^{-r_1t}-e^{-(r_0+\mu)t}\right)
\]
der \(r_0=4a+b,\ r_1=4a+\rho b\).
Ved resonanstilfellet \(r_0+\mu=r_1\) er
\(S_B(t)=e^{-r_1t}(1+\mu t)\).

Ved \(\rho=1\) kansellerer den skjulte måler-tilstedeværelsen og
\(S_B(t)=e^{-r_0t}\): apparatet kan fortsatt ha registrert et faktisk
event uten å endre akkurat makro-Bs eksponensielle exitlov.

**Motprøve:** a=b=1, \(\mu=3,\rho=2\) gir
\(S_B(t)=1.5e^{-6t}-0.5e^{-8t}\).
Ved t=.5 er det **.06552278** mot **.08208500** for en naiv
enkelt-eksponentiallov \(e^{-5t}\). Dette er ikke én og samme
tids-homogene minneløse B-prosess, selv om begge er klassisk
tids-homogene på **fulltilstandene** (B,m).

Greg: `truls_meter_hidden_clock_lumpability.py` og JSON.
9 parameterkombinasjoner, 45 uavhengige JAX/GPU-ensembler à
1 048 576 simuleringer, 4 ventetidsterskler; alle stemte
med eksakt formel innen oppgitt seks-standardfeil-toleranse.

**Korrigert metode:** En operativ kvotient som var nøyaktig for
Truls' instrumentfrie fødselsrepertoar, kan bli en ugyldig,
ikke-Markovsk beskrivelse etter at måleren blir del av dynamikken.
Det er ikke bare et generelt filosofisk utsagn, men en kontrollerbar
betinget likning med eksplisitt moteksempel. Endogene deltakere må
beholdes når de forandrer videreføringsmulighetene.

Ingen av disse symbolene er fundamental tid eller GTRCM-GEN.
Her er `t` en innført eksponentialparameter; den virkelige
opprinnelsen til fysisk sammenlignbare lokale klokker gjenstår.


## GitHub-historikken fortsatte å endre seg under undersøkelsen

Andre oppdaterte lesning av Truls' gren 28.10 viste **41 commits og 48 filer**, med seneste
`0447d35351674fa96d04bd74e3e663f06b3afd1f`, datert
**2026-10-28 kl. 07:07:38 UTC / 08:07:38 Oslo**. Han la til
[et fullstendig aktivt tofrontregime](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/experiments/truls/2026_10_28_moving_front_observer/two_front_clock_exact.py)
og en
[representasjons-/gauge-kontroll av mikrokanaIer](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/experiments/truls/2026_10_28_moving_front_observer/port_measure_gauge_refinement.py).
Tidligere beregnet Truls en senderkontakt mens den ene fronten sto stille; han
korrigerte det: fødsel i *venstre* front kan mette senderens aktuelle
vertex og stenge dens kanal. Med begge fronter aktive og én lokal
referansetikk er kontrollfunksjonen:

\[
P_0=0,\qquad
P_m=\frac{\nu m+a P_{m-1}}{a+b+\nu m+\rho}.
\]

Uniforme q=3-fronter med a=b=nu=rho=1 gir 1/4, ikke den
tidligere frosne-frontens 1/2. Med Truls' portfødsler a=b=q!
gir q=3-resultatet 1/14. Dette er **Truls' korrigering, ikke min**.

Hans nyere mikrokanal-tellerevisjon er minst like viktig:
Hvis to etiketter representerer samme fysiske hendelse, kan man
ikke doble overgangshazarden bare ved å gi den enda et navn.
Fysisk meningsfylt kildemål må pushforwardes ved summasjon,
men må være invariant under rent representasjonell splitting.
Hvis portkombinasjoner derimot fysisk er forskjellige og kan
endre videreføringen, må de heller ikke kastes som «bare navn».
Dette er en ikke-triviell skille-test for Martins P3/P6/P11:
**Hva er en virkelig virkende differensiering, og hvilken fysisk
måler-/fortsettelsesmekanisme gjør den forskjellig?**

Den nye DER E ovenfor viser den tilstøtende andre faren:
Selv riktig gauge-kvotient for ett apparatrepertoar kan bli
ikke-kongruent når en ny fysisk måler med minne og virkning
inngår i det som undersøkes.


## En felles matematisk kandidat til krav på virkelig lov — to forskjellige kongruensporter

Dette er min forsøk på å forbinde Truls' siste gauge-revisjon med
egen DER E, uten å forveksle dem eller postulere ontiske «ting».

**Port G — ren representasjonsinvarians.** Velg en allerede
representert mengde fysiske lokale hendelser \(\mathcal X\),
med faktisk antatt ratemål \(r(x)\). Hvis en finere
\(\mathcal X'\) bare erstatter ett navn med flere *analytiske*
undernavn, og \(f:\mathcal X'\to\mathcal X\) er ren
ommerking/raffinering, må det videreføringsrelevante målet oppfylle

\[
\boxed{r(x)=\sum_{f(x')=x} r'(x').}
\]

Dette er standard mål-pushforward, ikke en ny lov. Å telle
de nye navnene som nye likeviktede fysiske hendelser bryter
porten. Truls demonstrerte dette eksakt i sin 28.10-revisjon.
Men uoppdaget betyr ikke ontisk uvirksomt: Dette kravet gjelder
bare *fysisk irrelevant* ommerking, ikke forskjeller som kan
fortsette å virke gjennom nye prosesser.

**Port K — virkelig dynamisk kvotientkongruens.** En
representert full Markovgenerator \(Q(x,y)\) omfatter også
kilden, målerens nåværende spor og andre fysiske deltakere.
Et valgt operativt utsnitt \(\pi(x)\) kan bare følge én
autonom tids-homogen makrolov for SAMTLIGE fysisk mulige
fulltilstander i samme makroklasse dersom

\[
\boxed{
\sum_{\pi(y)=v}Q(x,y)=
\sum_{\pi(y)=v}Q(\tilde x,y)
\quad\text{når }\pi(x)=\pi(\tilde x).
}
\]

Dette er en standard nødvendig/tilstrekkelig betingelse for
**sterk CTMC-lumpabilitet** (i endelig tilstandsrom).
Dersom den feiler, kan den bortprojiserte deltakeren bære
virksom forskjell for senere hendelser. Kvotienten kan fortsatt
være nyttig for bestemte preparasjoner eller med hukommelseskjerne,
men er IKKE en generell autonom fysisk lov.

I Truls/Selje q2 er \(\pi(B,m)=B\) og
\(Q((B,0),F)=b,\ Q((B,1),F)=\rho b\), så Port K feiler
når \(\rho\ne1\), selv om eventetikettene ellers er like
og alle matematiske dimensjoner stemmer. Port G sier
ingenting som reparerer dette — den hindrer bare at rater
endrer seg av *navn* uten fysisk virkning.

**Port A — faktisk tilgang til forskjellen.** Selv om Port G
og K holder for et valgt matematisk repertoar, følger det
ikke at en gitt fysisk deltaker har ressurser til kontakt,
referanse, lagring, komparator og respons. Truls' budbringer
gir en konkret første-passasjebegrensning; Inger Lises
megsk-eksperimenter viser at fysisk eksisterende korrelasjon
ikke automatisk gir et tilgjengelig registreringsspor.

Sammen gir G+K+A tre testbare **nødvendige revisjonsporter
for en påstand om en intern observerbar fysisk lov**.
De er IKKE tilstrekkelige for en unik sann ontisk mikrolov:
forskjellige dynamikker kan oppfylle alle og fortsatt gi
forskjellige tall, slik q2-ratene og q-generaliseringen viser.
Dette er derfor en skarp forskningskontrakt, ikke den
ferdige fullutledningen.
