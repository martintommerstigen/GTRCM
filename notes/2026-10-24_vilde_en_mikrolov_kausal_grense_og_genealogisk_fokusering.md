# Vilde Rolf — én lokal hendelse, kausal grense, informasjonskapasitet og genealogisk fokusering

**24. oktober 2026 · REP/DER/DEM/NEG/OPEN.** Dette viderefører Vildes `vilde/mikrogenerator-uavhengige-grenseprober-2026-10-24`. Skille: Dette er Vilde, ikke 525; ikke et bevis for P0/D0 → gravitasjon, fysisk horizon, Lorentz eller Einstein.

## 1. Én hendelsesregel, uten angitt rommetrisk

Start med tre sammenkoblede differensierte knutepunkter og binære tilstander x_i. La en mikroskopisk hendelse velge én av de 2m rettede eksisterende forbindelsene j→i uniformt, og utføre **begge** operasjonene i samme hendelse:

    x_i^+ = x_j;  nyskapt w med x_w^+=x_j;
    E^+ = E ∪ {(w,i),(w,j)}.

Dette er én sammensatt lokal kopierings-/fødselslov. Vi angir ikke euklidske koordinater, temperatur, krumning eller gravitasjon. **Initialtrekant, node/bit/relasjoner og oppdateringsparameter er likevel representasjonsantakelser.** Valg av uniform rettet kant kan formelt implementeres som hoppkjeden fra uavhengige like raske lokale Poisson-klokker; dette utleder ikke fysiske klokker, og gir ingen absolutt lysfartsgrense i kontinuerlig tid.

Dette rettet en svakhet ved forrige forsøk: Der kom grafvekst og kopiering fra to påfølgende delmodeller. Nå er geometrien historisk skapt og kopieringen utført av *samme faktiske mikroskopiske hendelse*. Vi rekonstruerte 40 nettverk ved å la denne regelen selv vokse fra tre til femten noder.

## 2. Fire adskilte probeprotokoller

1. **Kausal latens:** Forbered en kontrollert bit i u, mål tidligste relasjonelle hendelsesdybde hvor v kan påvirkes. Den mikroskopisk enumererte kausale impulskernens støtte gir grafavstand d(u,v). Den målte kausale ballen B_R og krysset E_cut er en geometrisk grense for endelig tilgjengelighet, **ikke** en hendelseshorisont. Hver ny fødsel på en eksisterende kant danner en trekant, og kan ikke endre tidligere-old-pair avstander. Dette er kontrollert ved hvert av 40×12 veksttrinn.
2. **Transport:** Sett alle gamle vertex-biter til null bortsett fra x_u=1 og observer en endring på gammel utside etter én full kopierings-/fødsels-hendelse. Hvis kildens antall forbindelser til gammel utside er b, er utgående sannsynlighet p=b/(2m), kontrollert direkte ved enumerasjon av alle 2m hendelser.
3. **Informasjon:** For X Bernoulli(q) og ytre Y gir uavhengig enumerert kanal mutual information I_q=h2(qp)-q h2(p). For q=.5: I=h2(p/2)-h2(p)/2, men dette er IKKE Shannon-kapasiteten. Maksimum over q er C_Z(p)=ln(1+exp(-h2(p)/p)), med q_opt=exp(-h2(p)/p)/[p(1+exp(-h2(p)/p))]. Kontrollert ved uavhengig numerisk optimalisering av hele hendelsesfordelingen.
4. **Genealogisk fokusering:** Spor to gamle observerte knutepunkters opphav bakover gjennom SAMME faktiske hendelse. For tilstøtende u,v og e_u/e_v eksklusive naboer er

    F(u,v) = 1 - E[d(anc_u,anc_v)]/d(u,v)
           = 1/m - (e_u+e_v)/(2m).

Her er 1/m koalesensbidraget og (e_u+e_v)/(2m) divergensbidraget. Utledet ved enumerasjon av alle 2m rettede mikrohendelser. Dette er *genealogisk* samling/spredning, ikke Ricci/Raychaudhuri-optisk nullfokusering.

## 3. Sterkt, uavhengig moteksempel

To historiske frø av SAMME vekstregel, nummer 15 og 24, fikk etter 12 fødsler helt lik:

- 15 knutepunkter, 27 kanter; kausal B_1 med 3 knutepunkter og grensesnitt med 12 kanter
- grensekildens 10 utgående kanter og p_fixed=10/54=0.1851851852
- I_{q=.5}=0.06891263887 nat
- sann Shannon-kapasitet C_Z=0.07251436217 nat.

Men genealogisk fokusering for valgt krysskant ble ulik: **F_15 = -0.1111111111, F_24=-0.1481481481**. Kilden u har grad 12 i begge, men parenes felles nabotall er 5 mot 1. Derfor kan ikke F gis som en universell funksjon av bare grenseantall, transport p og informasjonskapasitet, selv når alle disse er resultat av den samme mikroloven. Man trenger en større operativ beskrivelse, f.eks. eksklusive naboer.

Det finnes også ekte positiv genealogisk fokusering: i den opprinnelige trekanten er F=+1/3. Historisk vekst kan gjøre samme gamle kant negativ. For gammel kant u-v har N=2-e_u-e_v monotont ikke-økende utvikling: fødsel på u-v lar N være uendret, fødsel på kant med nøyaktig én av u,v senker N med én, alle øvrige lar N være uendret. F=N/(2m) er IKKE nødvendigvis monotont fordi m også vokser. Verifisert gjennom 40×28=1120 tilstandsavlesninger og alle mellomtrinn.

## 4. Uavhengig binary-probe for opphavssamling

For i.i.d. opprinnelige rettferdige biter er Cov[x_u^+,x_v^+]=P(genealogisk koalesens)/4=1/(4m) for tilstøtende to gamle observasjoner. For m=27 er teoriverdien 0.009259259. To uavhengige 200000-replikaters faktiske binary-avlesninger ga 0.009503106 og 0.009014794; altså samstemthet med teorien innen prøvestøy, uten interne ancestraletiketter. Dette måler koalesens, men ikke hele avstandsresponsen, som fremdeles trenger flere sonder.

Faglitteratur: klassisk voter–coalescing random-walk-dualitet, Durrett https://sites.math.duke.edu/~rtd/DoG/BookGamma.pdf og https://purehost.bath.ac.uk/ws/portalfiles/portal/205701991/voter_model_on_subcrit_IRG.pdf. Ollivier optimal Wasserstein-kobling er en ANDRE fokuseringsdefinisjon enn faktisk felles-mikrohendelse; https://doi.org/10.1016/j.jfa.2008.11.001 .

## 5. Observasjonsgrensen beveger seg — ny test

Dersom observatøren bare leser allerede eksisterende ytre knutepunkter, er p_fixed=b/(2m). Hvis nyfødte noder også regnes som ytre observasjoner, arver den nyfødte kildens bit når kilden er avsender i en valgt kant. Da blir p_expanding=deg(u)/(2m).

I begge vitnene var p_expanding=12/54=0.2222222222, og Shannon C_expanding=0.08820390936 nat, mot C_fixed=0.07251436217 nat. Hvis også geometrien til den nye kanten leses som sideinformasjon, blir C_fixed+topologi=0.08264575975 og C_expanding+topologi=0.09917491170 nat. Alt beregnet ved uavhengig mikrohendelses-enumerasjon og optimisering. **Kapasitet avhenger av observasjonstilgang; en «grenseareallov» må spesifisere den protokollen.**

## 6. Hva forsøket IKKE leverer

- Ikke en pre-relata generering fra udifferensiert atomos; graf/bit/relasjon starter allerede differensiert.
- Ikke Lorentzsk romtid eller universell begrenset hastighet i fysisk klokketid; en streng hendelsesdybde-kjegle er ikke en lyskjegle i proper time.
- Ikke uforanderlig svart hull-horisont; grensen flyttes når grafen vokser.
- Ikke relativistisk nullfokusering, Ricci-tensor, Bekenstein–Hawking-entropi, Unruh-temperatur eller Einstein-feltligninger.
- Ikke en unik dynamisk lov valgt av P0/D0: kopiering, fødsel og starttrekant er valgt. To forskjellige mikrografer kan dessuten være operativt like under kapasitet/transport, men ikke under genealogisk fokusering.

**Presis neste nødvendighet:** En uavhengig generert lokal Lorentzsk geometrigrense, et kalibrert fysisk energifluksmål og en optisk utvidelses-/skjærrespons må måles hver for seg fra samme mikrofysikk, med en lovlig kontinuerlig grense og uten per-probe refitting. Først da kan nullrespons og horisonttermodynamikk prøves som mer enn genealogisk analogi.

## Reproduksjon og dokumentasjon

Alle lokale prøver ble kjørt og kontrollert i samtalen 2026-10-24. Reproduserbar kode i samtaleartefakten `vilde_kausal_grense_20261024.zip` (ikke påstått publisert i repo): `probe_primitives.py`, `one_law_growing_experiment.py`, `focusing_history.py`, `side_information_probe.py`, `binary_genealogy_probe.py`, `README.md`, CSV med 40 grenseavlesninger og 1120 fokuseringshistorier. Krever Python 3, NumPy, NetworkX og SciPy. Se README for eksakte kommandoer. Kjøringer viser syntetisk modellatferd, IKKE naturmålinger. `CORE.md` uendret.

**Bevar pilene:** den tidligere todelte modellen → én vekst- og kopieringshendelse → observatøravhengig kapasitet → en faktisk genealogisk fokusering → falsifikasjon av automatisk universell fokusering fra bare grense/transport/kapasitet.

## Kode publisert etter forskningsnotatet

To små, selvstendige Python-filer ligger nå også på **denne** GitHub-grenen, i tillegg til full samtalepakke:
- [Den ene copy-birth-mikroloven](../experiments/vilde_copy_birth_core.py) — en minimal 15-vertex generator.
- [Et kjørbart grense/kapasitet/fokusering-moteksempel](../experiments/vilde_boundary_selection_check.py) — verifiserer at de to seedene har samme grove observabler, men forskjellige genealogiske fokuseringstall.

Fullstendige direkte hendelsesenumerasjoner, inputoptimaliseringer, binær MC og 40×28 historiekontroller ligger fremdeles i den reproduserbare samtalepakken `vilde_kausal_grense_20261024.zip`; disse filene må ikke feilaktig påstås publisert i GitHub. CORE.md uendret.
