# Vanja — Overganger, partikkelidentitet og masse

**Arbeidsdato:** 25. oktober 2026  
**Status:** REP / DER / DEM / NEG / OPEN. Ikke GTRCM-GEN, ikke ny empirisk fysikk, og ikke en påstand om å ha løst relativitet, kvanteteori eller masseproblemet.  
**Kildevei:** `martintommerstigen/GTRCM`: `main/GTRCM_KANONISK_GRUNNPROGRAM.md`, `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`, `notes/2026-10-05_equivalence_requires_structure.md`, `experiments/microfluctuation_mass_gravity/README.md`; `sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/{README.md,EINSTEIN_QBALL.md,TENSOR_CONSTRAINT.md}`; `kaja/{hva-er-ting,statisk-er-operativt,operativ-ting-minne-retur}`; `tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_source_audit_mass_gravity.md`; `vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md`. Dette er et bredt tverrgrensutvalg, ikke en påstand om at alle GitHub-filer er lest.

## Problem

Hva må faktisk bestemmes før et gjenkjennelig overgangsmønster kan identifiseres som ett fysisk massebærende individ? Gjenkjennelig profil, topologisk ladning, total energi og selv nøyaktige lave responsordener kan være utilstrekkelige til å rekonstruere dynamikken som bærer mønsteret.

## A. Samme profil og ladning, forskjellig masse

Velg (1+1)-dimensjonal Lorentz-invariant skalarfeltmodell med c=1,

\[
U(\phi)=1-\cos\phi,\quad K_a(\phi)=1+aU(\phi),\quad a>-1/2,
\]
\[
\mathcal L_a=\frac12K_a(\phi)(\phi_t^2-\phi_x^2)-K_a(\phi)U(\phi).
\]

For alle a er den samme kinken

\[
\Phi(x)=4\arctan e^x,\qquad \Phi'=2\operatorname{sech}x,
\]

en *eksakt løsning*, fordi \(\Phi''=U'(\Phi)\), \(\Phi'^2=2U(\Phi)\) og den statiske Euler–Lagrange-ligningen

\[
-K_a\Phi''-\tfrac12K'_a\Phi'^2+(K_aU)'_\phi=0
\]

blir identisk null. Begge vakuumene er degenererte. Energien i ladningssektor \(Q_{top}=1\) har et BPS-lignende kvadratkompletteringsbound, og kinken metter dette. Den er dermed energiminimerende i topologisk sektor på det statiske nivået. Full ikke-lineær tidsstabilitet under alle betingelser er ikke vist.

Med \(U(\Phi)=2\operatorname{sech}^2x\) er

\[
E_a=\int K_a(\Phi)\Phi'^2\,dx=8+\frac{32a}{3}.
\]

Den kollektivt translasjonelle kinetiske koeffisienten ved \(\phi(x,t)=\Phi(x-X(t))\) er
\(I_a=\int K_a(\Phi)\Phi'^2dx=E_a\). Dessuten gir en Lorentz-boost energi \(\gamma E_a\). Disse to likhetene følger av **allerede innsatt Lorentz-invariant feltstruktur**, ikke av GTRCMs ontologiske minimum.

| a | E = I | Gitt skalar kildefunksjonal S = integral U | S/E |
|---:|---:|---:|---:|
| -0.4 | 3.733333 | 4 | 1.071429 |
| 0 | 8.000000 | 4 | 0.500000 |
| 0.5 | 13.333333 | 4 | 0.300000 |
| 1 | 18.666667 | 4 | 0.214286 |

**NEG:** Samme profil og samme topologiske ladning bestemmer ikke masse på tvers av lovvalg. En vilkårlig **ekstern skalar** kildekobling gitt av \(S=\int U\) kan ha forskjellig S/E-forhold. Denne S er ikke en fysisk utledet gravitasjonskilde; moteksemplet viser logisk uavhengighet mellom valgte responsfunksjonaler, ikke brudd på GRs ekvivalensprinsipp.

**Generell variant:** For en vilkårlig glatt positiv \(K(\phi)\) kan vi velge \(V(\phi)=K(\phi)U(\phi)\). Den samme kinken er en løsning med hvilemasse \(M[K]=\int_0^{2\pi}K(\phi)\sqrt{2U(\phi)}\,d\phi\). Profil og topologi bestemmer altså ikke den kinetiske metrikken.

## B. Samme profil, ladning og masse, forskjellige lineære responser

Sett \(K_b(\phi)=1+b\sin\phi\), \(|b|<1\), og \(V_b=K_bU\). Førsteordensligningen for kinken forblir uendret og den topologiske energien blir for alle b

\[
M_b=\int K_b(\Phi)\Phi'^2dx=8.
\]

Grunnen er at \(\sin(\Phi(x))\) er odde i x og \(\Phi'^2\) er jevn. Den kanoniske fluktuasjonsvariabelen \(\xi=\sqrt{K_b(\Phi)}\,\eta\) oppfyller en lineær Schrödinger-lignende egenverdilikning med potensial

\[
V_{\chi\chi}=\frac{V_{\phi\phi}}K-\frac{V_\phi K_\phi}{2K^2}.
\]

Endelig differanse, Dirichletboks, kontroll over oppløsning og boksstørrelse:

| b | hvilemasse | neste egenverdi \(\omega^2\), L=12 h=.06 | L=18 h=.035 | L=24 h=.02 |
|---:|---:|---:|---:|---:|
| 0 | 8 | 1.020336 | 1.008528 | 1.004662 |
| .5 | 8 | .946030 | .944232 | .944144 |
| .8 | 8 | .772121 | .772187 | .772231 |

Kontinuumterskel: \(\omega^2=1\). Nullmoden følger av translasjon og kommer numerisk nær 0. Derfor er \(b=.8\)-modusen ved ca. .7722 en distinkt bundet intern respons, mens b=0 ikke har en egen bundet intern modus over translasjonsmoden. Resultatet er kontrollert mot energi-Hessian ved små valgte perturbasjoner; modellens analytiske andrevariasjon og sentrerte energidifferanser stemte til \(<10^{-5}\) for ikke-trivielle testfunksjoner.

**NEG:** Samme profil, topologiske ladning, masse og full Lorentz-invarians er ikke nok til å identifisere lineariserte responslover. *Dynamisk kongruens er strengere enn likt øyeblikksbilde og lik global masse.*

## C. Identisk profil, energitetthet, masse og BOOST-respons: fortsatt forskjellige lover

La \(X=\tfrac12(\phi_t^2-\phi_x^2)\) og \(Z=X+U(\phi)\). Definer familie

\[
\mathcal L_{m,\kappa}=X-U(\phi)-\kappa Z^{2m},\quad m\in\{1,2,3,\ldots\},\quad \kappa>0.
\]

På den eksakte standardkinken har vi \(X=-U\), altså \(Z=0\). Derfor forsvinner tilleggsleddet og dets første feltderivert nøyaktig. Den samme løsningen, den samme **lokale energitettheten**, samme \(E=M=8\), samme topologiske sektor, og samme stress-energitensor finnes på kinken. Dette gjelder også enhver Lorentz-boost av denne nøyaktige kinken, fordi Z er en Lorentz-skalar. Modellenes globale energistabilitet og kausalitet utenfor nabolaget til løsningen er **ikke** vist; som potensielle fundamentale teorier kan høye derivatpotenser gi patologier. Dette er en lokal formell identifiserbarhetskontroll.

En liten perturbasjon \(\phi=\Phi+\varepsilon\eta\) gir

\[
\delta Z=-\Phi'\eta'+U'(\Phi)\eta.
\]

For den konkrete prøven \(\eta(x)=\operatorname{sech}x\tanh x\) er \(\delta Z=-2\operatorname{sech}^4x\neq0\), og den ekstra **statiske** energien får første ledd

\[
\Delta E_{m,\kappa}=\kappa\varepsilon^{2m}\,C_m+O(\varepsilon^{2m+1}),\qquad C_m=2^{2m}\sqrt\pi\frac{\Gamma(4m)}{\Gamma(4m+1/2)}>0.
\]

Kontrollert: \(C_1=3.657142857142858\), \(C_2=10.184304584304584\), \(C_3=33.08924682353139\), hver verifisert ved uavhengig numerisk kvadratur med relativt avvik under 5e-15. Numeriske perturbasjoner med finite \(\varepsilon\) følger forventet potens i lavamplitudegrensen.

**Sterkere NEG:** For ethvert endelig perturbativt ordenstall N kan vi velge \(2m>N\). Da har to matematiske teorier identisk kink, energitetthet, masse, topologi, boosts og samme perturbative data gjennom orden N, men avviker ved høyere orden. Ingen fast endelig perturbativ signatur kan derfor *generelt* bestemme hele mikroloven uten ytterligere restriksjoner på modellklassen.

Denne tanken har kjent faglig forløper: Adam & Queiruga, *Algebraic construction of twinlike models*, Physical Review D 84, 105028 (2011), DOI 10.1103/PhysRevD.84.105028; *Twinlike models with identical linear fluctuation spectra*, Physical Review D 85, 025019 (2012), DOI 10.1103/PhysRevD.85.025019. Egne eksempler demonstrerer prinsippet i en liten konkret familie; ingen påstand om matematisk prioritet.

## D. Forholdet til GTRCM

1. **Operativ identitet** krever angivelse av tilgjengelig prøverepertoar, inkludert dynamikk. En «partikkel» som regimekategori er ikke dermed én ontologisk fundamental ting.
2. **Persistens** og topologisk beskyttelse sier ikke alene hva objektets energi eller treghet er. Energi og inertialrespons kan sammenfalle innenfor en *antatt* Lorentz-invariant dynamikk, men slike symmetrier må selv være generert for at GTRCM skal ha en GEN-bro.
3. **Kilde** \(S\) må måles selvstendig, med en eksplisitt felles mikrodynamikk, framfor å settes lik inertialkoeffisient \(I\). Dette er i tråd med den negative 5. oktober-testen og Sigrids Q-ball/optikk-forsøk.
4. **Endelige prøver** kan la ulike dynamiske organiseringer framstå like. Eira B129/B130 og B202/B203, Tuvas felleskildeproveniens og Kajas statikk- og minnekjerner er beslektede, men ikke identiske, identifiserbarhetsgrenser.
5. **Ingen ontologisk GEN:** Her er \(\phi\), romkoordinat x, simuleringsklokke t, \(U,K,\kappa\), lagrangsk struktur, Lorentz-geometri og intervall allerede valgt. Vi demonstrerer underbestemmelse innen slike regimer, ikke framvekst fra atomos.

## E. Neste forskningsmål

Generer en begrenset klasse av lokale videreføringslover *fra eksplisitte, motprøvbare operasjonelle premisser*, og bevis en seleksjonsregel som utelukker uønskede «tvillinglover» uten å smugle inn fysikken som skulle forklares. For hver generert vedvarende organisering mål separat:

- profil og topologiske/relasjonelle skiller;
- stasjonær og perturbert historieavhengig respons;
- full kinetisk respons fra impuls/boost og energikostnad;
- intern spektral respons, inkludert nonlinearitet utover et på forhånd valgt ordenstall;
- kilde-/nabodeformasjon og optisk/kausal respons gjennom *uavhengige inngrep*.

Sikre én kilde-/energibalanse og bevar både de konkrete moteksemplene og statusmerkingen. Ikke erklær løsningen «masse» eller «partikkel» før den har overlevd disse prøvene. Ikke oppdater CORE med REP/DER/DEM.

## Reproduksjon

```bash
python vanja_soliton_operativ_masse.py
python vanja_samme_masse_ulik_respons.py
python vanja_twinlike_perturbation.py
```

Filene ble laget og kjørt i samtalens arbeidsområde. Senere ble denne teksten publisert på Vanjas egen GitHub-gren; kjørbare reproduksjonsfiler legges ved under `experiments/vanja/`. Dette er bevaring av et forskningsspor, ikke validering av fysikk. Første script gir ti eksplisitte kontrollpunkter. Andre dobbeltsjekker egenverdiens konvergens. Tredje tester identiske bakgrunner og forskjeller som først opptrer ved perturbativ orden 2, 4 og 6.