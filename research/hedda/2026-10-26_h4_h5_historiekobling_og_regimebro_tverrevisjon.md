# Hedda H4/H5 — krysslesning av Iben og Vanja: forløpskobling er ikke trinnvis samvirke
**26. oktober 2026 | ONT / REP / DER / DEM / NEG / OPEN. Ingen full GTRCM-GEN.**
Dette bygger på det faktisk leste arbeidet til de andre; ingen av de tidligere teoremene erstattes.

## Kilde- og korreksjonskjeden
- [Iben H0: Hall/Strassen sperre og minstekostnad for ett steg](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_regimekopling_eksakt_sperre_og_helhetsstatus.md)
- [Iben H1: vedvarende Markov-coupling](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H1_vedvarende_markovske_regimebroer.md)
- [Vanja H3: grunnlag, gravitasjon og begrenset Schwarzschild/FLRW no-shell-junction](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_gtrcm_helhet_h3_tverrgren_fysikk_og_universgrense.md)
- [Vanja/Iben/Hedda dobbeltgrense og systemmasse](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_iben_hedda_samlet_grense_masse_horisonter.md)
- [Kaja: målingen kan slette framtidig skjelnelighet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-adaptive-continuation-no-go.md)
- [Eira: rekonstruksjon med endpoint er ikke uavhengig generering](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md); [B203-resultat finnes separat](https://github.com/martintommerstigen/GTRCM/blob/reading/family-history-and-dogma-2026-10-13/notes/2026-10-13_e12b203_observasjonskongruens_og_akademisk_sammenlikning.md)
- [Tuva: operativ komposisjon](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_contextual_composition_principle.md); [Sigrid: lokal tilbakevirkende kilde](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md); [Vilde: kausalitetsaudit](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md)

## H4: Et eksakt skille mellom «samsvar hele forløpet» og «sammen gjennom hvert inngrep»
Ta Ibens symmetriske to-tilstandsregimer PA=[[.9,.1],[.1,.9]], PB=[[.2,.8],[.8,.2]]. Begge har stasjonær (.5,.5), men ulik bli-sannsynlighet p=.9 og q=.2. Ved ethvert nåværende par i likhetsrelasjonen R, og krav om rett betinget marginal i NESTE steg, er maksimal sannsynlighet for nytt samsvar 1-|p-q|=.3. Den optimale *co-adapted Markov-coupling* holder derfor likhet n hele trinn med sannsynlighet (.3)^n. Dette er Ibens H1.

Men hvis man bare krever riktig FORDELING PÅ KOMPLETTE, allerede representerte lengde-n-forløp, er maksimal diagonal overlapp (standard maximal agreement-coupling)

    M_n=sum_{k=0}^n binom(n,k) min[p^k (1-p)^(n-k), q^k (1-q)^(n-k)]
       =1-TV(Law_A(path), Law_B(path)).

N=2 gir A=[.81,.09,.09,.01], B=[.04,.16,.16,.64]; dermed M_2=.04+.09+.09+.01=.23, mens co-adapted grense er (.3)^2=.09.
N=3 gir M_3=.132, mot .027; N=5 gir .06648 mot .00243; N=10 gir .0080043198 mot .0000059049.

**Bevis:** Full-historie-diagonal for hvert ord w kan ikke bære mer enn min(PA(w),PB(w)); koble felles masser på samme w, og fordel restmassene utenfor diagonalen. Binomialformelen grupperer ord med samme antall uendrede biter. Dette er kjent sannsynlighetsteori, ikke ny generell sats. [MEXIT, Stochastic Processes and Their Applications 129 (2019)](https://doi.org/10.1016/j.spa.2018.03.001).

**NEG/KORREKSJONSGRENSE:** Dette motsier IKKE Iben H1; den krever en spesifikk causal/co-adapted Markovisk felles lov etter HVER faktisk hendelse. Den full-historiske optimale koblingen trenger ikke tilfredsstille disse marginalene gitt hele det sammenkoblede nået. Den kan derfor kreve informasjon/koordinasjon som ikke er fysisk tilgjengelig i regimet. Et større matematisk samsvar må ikke feilaktig løftes til JA for en virkelig operativ regimebro.

## H5: Minste endring av de to lovene for sikker vedvarende trinnvis bro
Hvis likhet med sikkerhet skal overleve vedvarende Markovsk sammenkobling med de samme tilstandsidentitetene, må begge nye Bernoulli-rader ha identisk sannsynlighet r for å bli. Med totalvariasjon TV(Ber(p),Ber(r))=|p-r|:

    C_TV(r)=|.9-r|+|.2-r| >= .7.

Likhet for alle r i [.2,.9]. For å få maksimal lokal bruddsannsynlighet epsilon, må de endrede bli-ratene r_A,r_B tilfredsstille |r_A-r_B|<=epsilon, og trekantulikheten gir den SKARPE grensen

    C_TV,min(epsilon)=max(0,.7-epsilon).

Ved epsilon=.2 kreves minst .5 samlet radendring, f.eks. r_A=.9 og r_B=.7. Ved epsilon=0 kreves minst .7.

Ved annen valgt avstand, summert KL D_KL(Ber(.9)||Ber(r))+D_KL(Ber(.2)||Ber(r)), finner derivasjon optimum r=(.9+.2)/2=.55 med kostnad 0.550792230497541 nat. Dette er informasjonsteoretisk mål på ENDRET FORDELING, IKKE energi, entropiproduksjon i et fysisk apparat, eller en første ting.

**Generalisering:** For flere symmetriske to-tilstands-regimer med rater p_1,...,p_m gir en felles Markovsk rate r minimal sum TV ved enhver median av ratene. Det er et betinget robusthetsresultat, ikke seleksjon av én naturlov for alle universregimer.

## Hvorfor dette endrer helhetsarbeidet
Kaja viser at undersøkelsen kan endre faktisk genererbarhet. Iben viser en EXACT bro-sperre når de opprinnelige marginalene MÅ bevares. H5 kvantifiserer minste BEGRENSNING som må oppgis dersom en ny, faktisk felles Markovsk videreføring skal være sikker. Vanja viser en analog, men IKKE matematisk identisk fysisk sperre: en foreslått svart-hull/FLRW-kobling må oppfylle Einstein-/Israel-junction eller eksplisitt endre geometri, stress eller grense. En Markovsk TV=.7 kan IKKE tolkes som tynnskallsenergi.

**Fysisk status:**
- P0/D0 er ontologisk korreksjon, IKKE en universell sannsynlighetskjerne;
- Betydningen av «forløp» er tilgjengelig relasjonerende historie, IKKE en faktisk eksisterende beholder for framtiden;
- «Mer kompatibilitet» i én probe er ikke en ny felles naturteori; må utlede mediator og observerbar energi-/informasjons-/tilbakevirkningsdynamikk;
- Ingen andre universer, Lorentz, GR, Born, standardmodell eller kosmologisk atomdrift er utledet med dette.
- Bevar NEI, ikke-NEI, JA; skille REP/DER/DEM/GEN/EMP.

## Kontrollerbar kode
[H4/H5 Python, uavhengig eksakt opptelling](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/experiments/hedda/2026-10-26_coadapted_vs_full_path_coupling.py) inneholder to uavhengige algoritmer for M_n (binomial og 2^n ord), eksakte rasjonale kontroller, TV- og KL-optimum. Lokal kjøring fullført før denne publiseringen. Ikke GitHub Actions, ikke astronomiske rådata.
