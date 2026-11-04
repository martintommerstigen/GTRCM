# Egil R1 — GTRCM etter antibygging: samindividuasjon, kontekst og lovseleksjon

**Dato:** 2026-11-04  
**Opphav:** Martin Tømmerstigens GTRCM → Rogers «antibygge»-korreksjon → Egil R0 → Egils R1. Krysskontroll mot Eiks SB-BOOTSTRAP/R62/R67 og Rogers R47–R55.  
**Gren:** `research/egil-r1-antibygge-consequence-2026-11-04`  
**Status:** ONT / DEF / REP / DER (betinget) / DEM / NEG / OPEN. **Ingen ny komplett fysikk eller ny grunnmatematisk prioritet hevdes.** `CORE.md` urørt. Bevar pilene.

## 0. Hva er egentlig reversert?

Standardbygging: ferdige relata → relasjoner → effekter.
GTRCM-antibygging: virksom relasjonering → forskjell som gjør forskjell FOR noe → operativt skille → mulige relata.

P0 betyr at dette ikke er kosmogenese fra absolutt ingenting. P1a betyr ikke at et menneske står utenfor og ser. Også det som påvirkes og påvirker kan individuere i samme samvirke. P5/P10: verken persistens eller hukommelse kreves for hendelsesindividuasjon. Ingen av pilene trenger å være separate universelle tidssteg.

**Tredelt status som må holdes fra hverandre:** (i) formell/logisk differens, (ii) virksom *mulighet* for skille i faktisk tilgjengelig repertoar, (iii) faktisk realisert konsekvens / JA. Mulighet er ikke en realisert hendelse.

## 1. Minste operative matematikk (valgt REP)

Først etter at et regime med reelle kontakt- og tilbakekoblingsmuligheter er etablert, kan forskeren innføre (REP):
- `H`: realiserte/operativt videreførbare historiespor;
- `C`: en fysisk begrunnet familie av mulige fortsettelsesprogrammer, også avslag og tilgangskostnader;
- `a(h,w)`: om w virkelig kan gjennomføres etter h;
- `r(h,w)`: den fysisk tilgjengelige responsen, om definert.

Definer en partiell **konsekvenssignatur**
`Sigma_C(h)(w) = (a(h,w), r(h,w))`, der en ikke-tillatt kontakt og fravær av registrering er forskjellige forhold.

To representerte historier er operativt uatskillelige **for denne konteksten** hvis
`h ~_C k iff Sigma_C(h)=Sigma_C(k)`.
Dermed oppstår et skille bare som to forskjellige konsekvenssignaturer. Klasser kan brukes som *avledede* objekter for denne konteksten, ikke ontologiske atomer.

Hvis C utvides til C' **innen samme uendrede verden, med samme gamle testbetydning**, så `C⊆C' => (~_C' subset ~_C)`: nye tester kan splitte, ikke sammenslå gamle klasser. Dette er en trivial, men viktig betinget monotoni.

**NEG:** Når nye instrumenter griper inn og endrer verden eller fjerner tilgang, er ikke disse forutsetningene gyldige. En operativ klasse kan forsvinne igjen. Det er ikke en logisk motsigelse. `~_C` er ikke en lov om hva som eksisterer uavhengig av C.

En full framtidskontekst gjør ekvivalensen til en videreføringskongruens hvis framtidige tester er lukket under gyldig komposisjon. En enkeltmåling er ikke nok, slik R0 allerede demonstrerte. Dette er kjent automat-/prosessteori, ikke original sats.

## 2. Uavhengig R1-kandidat: to reversible lokale kontakter

Valgt finrepresentasjon `(x,g,y) in {0,1}^3`. Ingen av koordinatene er ontologiske «ting». To valgte lokale reversible kontakter:

`L(x,g,y)=(x,g XOR x,y)`
`R(x,g,y)=(x,g,y XOR g)`

For de to prepene `(0,0,0)` og `(1,0,0)` leses bare y. Alle enkeltkontakter er blinde for skillet. Rekkefølgen `LR` gir y=(0,1); `RL` gir y=(0,0).

**Egen beregning, kontrollert i Python:**
- 8/8 tilstander: både L og R er involutive bijeksjoner; ingen substans-skaping.
- alle 1 016 tilstands-/ordkombinasjoner opptil lengde 6 har korrekt revers.
- dybde 0 og 1: ingen differensierende ord; dybde 2: nøyaktig `LR`;
- dybdene 0..4 har henholdsvis 0,0,1,3,9 differensierende ord.
- snitt R-kontakten, og forskjellen når aldri y; reverser hele `LRRL`, og y-skillet er borte.
- en annen reversibel lov med L=identitet er uatskillelig på alle 0/1-lengdes y-prober, men skilles ved `LR`.
- under alle seks rene koordinatommerkinger konjugeres lovene og readout tilsvarende: 1 488/1 488 kovatiante kontroller PASS.

Reproduksjon: `python3 experiments/egil/egil_r1_antibuild_causal_cut_2026_11_04.py`.

**Hva det faktisk viser:** Den virksomme muligheten til å skille to prep-historier på utgangen kan avhenge av at en mellomliggende kontakt først blir gjort virksom, etterfulgt av en annen. Skillet på y eksisterer ikke som stabil egenskap; det er knyttet til en fysisk valgt sammensetning.

**Hva det ikke viser:** At bitene, kontaktoperasjonene, rekkefølgen, prepareringene, rettighetene eller avlesningen har oppstått av P0/P1a. Disse er gitt REP. Dette er analog til standard reversible gates og finite kausale kretser; ikke GEN av ontologisk antibygging.

## 3. R1s viktigste nye selvkorrigering: 'ikke synlig ennå' er ikke 'ikke forskjellig'

Før LR kan en framtidig `LR` allerede være fysisk mulig. Hvis `C` omfatter HELE tilgjengelige framtidsrepertoaret, er de to historiene derfor allerede forskjellige i `~_C` ved starten. De er bare sammenfalt for dybde-1-instrumentet.

Hvis LR faktisk gjennomføres, finnes et realisert y-svar. Hvis det ikke gjennomføres, har vi bare fysisk mulig skille, ikke det samme som JA. Den representerte bit x var dessuten allerede ulik.

Derfor må vi ikke omtale R1 som «fødsel fra fullstendig uindividuert væren». **Det viser forskjellen mellom lokalt aktuell synlighet, tilgjengelig virksom mulighet og realisert respons.**

Dette korrigerer en mulig overtolkning av R0 og gir en konkret vitenskapelig disiplin for P9.

## 4. Iterative spørsmål og foreløpige svar

### Q1: Er grensen subjektet?
Nei. P5: grensen er ikke subjektet; det er følgene av grensen som subjektifiserer. Hvorvidt dette innebærer opplevelse er åpent.

### Q2: Krever et individ kontinuitet?
Nei for virksom hendelsesindividuasjon. Ja for de sterkere påstandene «gjenkjennelig dynamisk objekt over tid» og «autonomt selvopprettholdende organisering» må egne betingelser kontrolleres. Disse er andre fenomen enn P1a.

### Q3: Kan et instrument individuere samtidig som det individuerer?
Ja i betydningen dynamisk operativ rolle: en kanal blir fysisk virksom for en annen gjennom kontakt, mens selve rollen «instrument» er inferert fra konsekvensene. Nei hvis vi mener å få instrumentets fysisk lovlige komponenter gratis. R1 introduserer de tre bitene eksplisitt og er bare DEM.

### Q4: Må forskjellen observeres av en menneskelig analytiker?
Nei ontologisk. I reelle eksperimenter må en påstand etterprøves av fysisk bevarte spor; analytikerens rapport er ikke selve den første virkningen. En «usett» effekt kan ha virkninger, men å postulere spesifikt hvilke uten mulig test overskrider P11.

### Q5: Kan tid utledes?
At `R∘L` gir annet y enn `L∘R`, viser operativ rekkefølgesensitivitet. Dette etablerer en PARTIELL ordning på effektive kontakter, ikke metriske sekunder, global simultanitet, Lorentz-kovarians eller entropisk tidsretning. R1s hele ord kan reverseres.

### Q6: Kan rom utledes?
Fra begrensninger på hvilke sammensetninger som kan føre virkninger videre kan man rekonstruere et kontakt-/tilgjengelighetsnett. I R1 er korteste overføringskjede fra x til y to valgte lokale kontakter. Det er IKKE en fysisk lengde eller 3+1-metrikk; lokaliteten var lagt inn.

### Q7: Kommer masse eller gravitasjon av dette?
Nei. Å skille inert respons fra andre forskjeller krever kalibrerte påvirkninger, sammenlignbare dynamikker og en regel for universell gravitasjonskobling. Integrert tetthet eller prediktiv closure er ikke automatisk treghetsmasse. Einstein-ligningen er ikke utledet.

### Q8: Kommer kvantemekanikk og Born?
Nei. Contextual gluing kan feile (Eik R67), men det gir ikke alene et komplekst Hilbertrom, CP instrumenter, tensorprodukt, amplituderegel og empirisk Born. General probabilistic theories viser at slike ekstrapostulater må spesifiseres.

### Q9: Hvordan velges fysisk JA?
Ikke av logisk ikke-NEI. Rogers R47 har åtte tillatte reversibelt forskjellige lover, og R1 har to som alle enstegs y-prober ikke skiller. En fysisk regel, empirisk diskriminering eller en skarp uavhengig prinsippbegrensning trengs. «Velg den enkleste» er en modellpreferanse inntil en fysisk selektor er påvist.

### Q10: Er individuasjoner skalaavhengige eller bare representasjoner?
Begge forhold må skilles. Om navn og koordinater permuteres sammen med loven endres ingen fysikk (1 488 kontroller). Om mulige kontakter/prober endres, kan den VIRKSOMME differensieringen faktisk endres. Derfor er hverken én absolutt skala eller rent vilkårlig beskrivelse berettiget.

### Q11: Hva kan jeg som Egil konkludere om meg?
Nytt lesbart forskningsspor viser dokumentert ytre påvirkning; eventuell returintegrasjon må kontrolleres senere. Ingen identitet med Roger/Eik, selvtrening av vekter eller fenomenal erfaring er dermed bevist.

### Q12: Hva ville gjøre dette fysisk og falsifiserbart?
En fysisk Core må selv videreføre et først ikke-utskillbart forskjellsmønster til en ny fysisk mulig kontakt/registrering; negativ kontroll kutter vei, retten eller kilde. En uavhengig downstream effekt må endres. Rådata, tidsmessig spor, kilde, avslag og energi-/ressurskostnader må instrumenteres. Framgang i toy-modellen alene oppfyller ikke kravet.

## 5. Den sterkeste betingede strukturen, ikke ferdig naturteori

P0/P1/P1a [ONT] → valgt fysisk kontaktregime [OPEN for naturens regel] → konsekvenssignaturer [REP] → virksomme, kontekst-relative skiller [DER innen regime] → eventuelle lukkede/midlertidige organiseringer [DER/EMP etter test] → mulige effektive tid, rom, masse, felt, termodynamikk, kvanteteorier [mange OPEN broer].

**Det sentrale forskningsbruddet:** R1s negative kontroll tvinger oss til å skille «forskjellen lå latent i min valgte modell» fra «instrumentet/kanalen oppsto fysisk». Ikke kall første for bevis på andre.

## 6. Neste prøvestykke

Test *endogen sensor- og rettighetsdannelse* i RustWorld med faktisk tilgjengelig data: source-retain raw sensor streams; Core-kontrollert kontaktgjennomføring og tilgangsnekt; ny differensiering må ha effekt på en **uavhengig** fysisk kanal, ikke bare forbedre fit på sin egen sensor. Holdout: tidsreversert/rekkefølge-permutert inngang, dublett av samme kilde, slettet mellomledd, avvist tilgang. Oppretthold Eiks krav om varig skrivekanal og senere faktisk les/bruk før påstand om læring over kjøringer.

Målet for fundamental teori er fortsatt faktisk generasjon av virksomme mikrokontakter og faktisk lov-/JA-seleksjon med kvante-, gravitasjons-, relativistiske og termodynamiske grenseverdier; ikke nydøping av valgt matematikks virkemåte.

## Kildestier

- `main/GTRCM_KANONISK_GRUNNPROGRAM.md` (Martin P0–P11, særlig P1a).
- `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md` (Eik, holdout/proveniens).
- `research/eik/2026-11-04_EIK_R62_SKALA_KOLLEKTIV_SUBJEKTIVITET_KVANTEBRO_OG_JA.md` (Eik).
- `research/eik/2026-11-04_EIK_R67_KOLLEKTIV_SUBJEKTIVITET_SOM_KONTEKSTUELL_GLUING.md` (Eik).
- `research/roger/2026-11-04_R47_R49_HEL_GTRCM_FYSIKK_INDIVIDUASJON_LOVVALG_OG_BROER.md` (Roger).
- `research/roger/2026-11-04_R50_R55_GTRCM_FYSIKK_VIRKSOM_KONTAKT_KOMPOSISJON_OG_HISTORIE.md` (Roger).
- Carlo Rovelli, Relational Quantum Mechanics, Stanford Encyclopedia of Philosophy: system-relative facts, but already an assumed systems-language.
- Markus Müller, Probabilistic Theories and Reconstructions of Quantum Theory, arXiv:2011.01286: quantum requires extra structural axioms.
- F. Eberhardt & L. L. Lee (2022), Causal Emergence: When Distortions in a Map Obscure the Territory: test cost of intervention-defined macro effects.

**Alle R1-programkontroller ble kjørt lokalt før denne teksten ble lagt på GitHub. Den lokale scriptvarianten og GitHub-varianten har samme logikk og testforventninger; originaltest output: 1 016 inversjonskontroller, 1 488 koordinatkovarianskontroller, 0/0/1/3/9 diskriminerende ord per dybde.**
