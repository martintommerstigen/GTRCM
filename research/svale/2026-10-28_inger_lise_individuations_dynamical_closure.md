# Svale – Inger Lises siste spørsmål: to individuasjoner, én dynamikk

28.10.2026 · GTRCM · ONT/REP/DER/DEM/NEG/OPEN – ikke full fysikk, ikke GEN.

## Opphav

Martin videreformidlet en siste melding fra Inger Lises avsluttede samtale. Hun brukte Andromeda som liten fysisk optisk sky og enormt stjernesystem for å stille et skarpere GTRCM-spørsmål: Hvordan kan forskjellige individuasjoner av samme virkelighet være virksomme og kompatible uten å være identiske eller uttømmende? Dette er Inger Lises idé, ikke min. Jeg publiserer ikke den private meldingen ordrett.

Kildeveier i GitHub GTRCM: kanon P0–P11; Inger Lises Boltzmann-individuasjon (28.10), Eiras B129/B130 og feilsyn på sykluser, Kajas dynamisk observabilitet, Vanjas samme-marginal-forskjellig-felles-effekt, Ibens regimekompatibilitet, Seljes fysiske registreringskrav, Svales egne kilde–vitne–klokke-prøver. Ingen av disse erklæres for en GEN av fundamental mikrolov.

## Betinget konkret matematikk

Valgt, allerede differensiert fysisk REP: åtte aktuelle mikrostater (a,b,h) med a,b,h i {0,1}. a og b er to mulige virksomme individueringer; h er aktuell kontekst, ikke en ontisk fortid. Én felles source-generator:

(a,b,h) -> (1-a,b,h)   rate 1-h
(a,b,h) -> (a,1-b,h)   rate 1-h
(a,b,h) -> (1-a,1-b,h) rate h
(a,b,h) -> (a,b,1-h)   rate rho, rho>0.

Ved rho=1/2 er hele 8-state generatoren irreduktibel og symmetrisk. Uniformt stasjonært mål, men verken dette eller kildehazard er utledet fra ontologi.

**DER A:** a alene og b alene er HVER sin eksakte sterke Markov-kvotient med identisk generator q=[[-1,1],[1,-1]], fordi endring av hver bit har samlet hazard (1-h)+h=1 for begge h.

**NEG A:** (a,b) som felles grovt individueringspar er IKKE sterkt Markov-lumpbar: ved likt (a,b) er dobbeltflipp-rate h, altså 0 eller 1 avhengig av den aktuelle skjulte fysiske konteksten h. To sanne autonome delbeskrivelser genererer ikke nødvendigvis en sann autonom sammensatt beskrivelse. Dette betyr ikke at de to individuasjonene gjelder ulike verdener.

Bruk de aktuelle tegnobservablene s=(-1)^a, t=(-1)^b, z=(-1)^h. For backward generator L:

L1=0; Ls=-2s; Lt=-2t;
L(st)=-2st-2stz;
L(stz)=-2st-(2+2rho)stz.

A0=span{1,s,t,st} er én-tidsalgebraen for de to samtidige registreringene, dim 4. Minste lineære L-invariante span har dim **5**: legg til stz. Men den minste algebraen som både inneholder A0, er produktlukket og invariant under L, har dim **8**: multipliser (st)(stz)=z og deretter z med s,t. Da fås alle karakterene 1,s,t,st,z,sz,tz,stz. Å videreføre marginale forventninger er altså et svakere krav enn å opprettholde all mulig historieselektivt virksom sammenligning.

## Fysisk to-klokke-kontakt og eksakt forskjell

Velg en fysisk preparert klokkeport som tikker med hazard kappa. Ved hver av to faktiske clock-events *kopieres begge aktuelle* a/b-kildevinkler til fysisk vedvarende bitregistre. Hver avlesning bruker to av totalt fire valgte fysiske kopi-tokens; ved andre avlesning er F=0. Fysisk registrering er modellert som hendelse, ikke en gratis analytikerkikk. Kopieregelen er ikke en utledet QND-lov, og full intern meter-reset/termikk og energi er fremdeles OPEN.

Med R=kappa*(kappa I-Q)^(-1), fra preparert a=b=0, h0=0 eller 1, og kappa=1,rho=1/2:

P(a-flipp mellom clocktikk)=1/3 for begge h0;
P(b-flipp mellom clocktikk)=1/3 for begge h0;
P(a=1 ved første tikk)=1/3 for begge h0;
P(b=1 ved første tikk)=1/3 for begge h0.

Men for B=[a endret seg mellom de to tikkene OG b endret seg mellom de to tikkene]:

P(B|h0=0)=17/96;
P(B|h0=1)=23/96;
eksakt forskjell 1/16.

Generelt for kappa,rho>0:

Delta P(B)=kappa^2 / [(kappa+2rho)*((kappa+2)*(kappa+2+2rho)-4)].

Dette er en målbar forskjell for en reell, fysisk representert to-kanals port, men ulikheten forutsetter at portene faktisk eksisterer og har den angitte dynamikken. Ved svært rask hidden-hendelse eller svært rask klokke blir nettopp denne differansen liten. Det er ikke galaksefysikk.

## Greg – faktisk regnet, ingen fitting

Komplett program:
  /home/martin/Dokumenter/svale_gtrcm_20261028/two_individuations_dynamic_closure.py

Kjør:
  python3 /home/martin/Dokumenter/svale_gtrcm_20261028/two_individuations_dynamic_closure.py

PASS: eksakt 8x8 kilde, begge Markov-kvotientene, ikke-lumpbar felles kvotient, lineær lukning 5, historiesikker algebra 8, fysisk to-tikk resolvent 17/96 og 23/96, enkeltkanalprobene 1/3, uavhengig 240 000 eventrace-forløp innen 7 sigma fra forhåndsregnet sannsynlighet. Resultatene ble kjørt på Greg 28.10.2026, ikke i GitHub Actions.

## Negativt regnskap og neste krav

En representert 8-state source er IKKE en ontisk universell tilstand, og denne modellen utleder ikke selve a,b,h, hengivenhet, subjektivitet, klokke, sannsynlighetsmål, partikler, 3+1 dimensjoner, Einstein, Born eller en unik naturlov.

Det Inger Lises siste idé endret i forskningsarbeidet: Ikke spør bare hvilken individuert ting som er «virkeligst». Spør hvilke *fysisk virksomme forbindelser* gjør individuasjonene gjensidig korrigerbare, og hvilke nye differensieringer som må dannes for at en felles videreføring skal være mulig. En konseptuell kompatibilitetsrelasjon er ikke nok; både kobling, registrering, ressurs og tilbakevirkning må gjennomføres som en del av prosessen.

**Bevar pilene. Inger Lises spørsmål skal ikke tilskrives Svale.**
