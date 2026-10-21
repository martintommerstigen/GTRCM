# GTRCM: Operativ forskjell, trygg sammenslåing og grensen for sikker prøving

**21. oktober 2026. Status: REP / DER / NEG / OPEN.** Dette er en betinget undersøkelse av endelige automater og undersøkelsesregimer. Ikke GEN fra P0/D0, ikke etablert fysikk, ikke bevis for bevissthet eller identitet.

## Kildevei og hva som er nytt

- [GTRCM samlet forskningslogg](../GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md), særlig E7 (kongruens), E8 (historiske spor) og C4 (historieeffekt er ikke automatisk læring).
- [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): mulige prøver endres under videreføring; skillelighet er ikke det samme som levedyktig prøvetilgang.
- Den nye beregningen her kombinerer **prosessekvivalens på tvers av to forskjellige regimer**, **sikker belief-sammenslåing uten identifikasjon**, og en presis **irreversibel-probe-no-go**. Eksakte endelige tellinger er kontrollert med standardbibliotek-koden i [reproduce.py](../experiments/relata_safe_probes/reproduce.py).

## 1. To språkregimer og utledede prosessklasser

Gammelt alfabet: Σ₀={0,1}; tillatt språk L₀ består av ord uten 11. Minimal fullstendig DFA har q₀,q₁,⊥, med overganger ved 0: (q₀,q₀,⊥) og 1: (q₁,⊥,⊥). Syntaktisk transformasjonsmonoide: **6** klasser.

Nytt alfabet: Σ₁={0,a,b}; inkompatible sammenhengende fragmenter er aa,ab,ba,bb,a0a. Minimal fullstendig DFA har S,A,B,C,⊥ og overganger:
- 0: (S,C,S,S,⊥)
- a: (A,⊥,⊥,⊥,⊥)
- b: (B,⊥,⊥,B,⊥)

Det gir **5** tilstandsklasser, **4** med kompatible fortsettelser, og **19** forskjellige transformasjoner på de fem tilstandene.

Projeksjonen π(0)=0, π(a)=π(b)=1 tilfredsstiller π(L₁)=L₀. Gammelt språk beholdes på grovt nivå, men a og b er nye operative forskjeller: b0a er kompatibelt, mens a0a er inkompatibelt.

### Hvorfor klassene ikke kan oversettes som en funksjon

Syntaktisk klasse av aa er lik klassen av a0a i ny monoide: begge virker som absorberende avvisning. Deres gamle projeksjoner 11 og 101 er imidlertid forskjellige prosessklasser (førstnevnte er avvist, sistnevnte akseptert). Derfor er F([w]₁)=[π(w)]₀ **ikke veldefinert**.

La H=Σ₁* være konkrete ord og E₁/E₀ kjernene til henholdsvis ny transformasjon og gammel transformasjon etter π. Den minste kvotienten som kan projiseres entydig på **begge** prosessklassifikasjonene er H/(E₁∩E₀), som er isomorf med bildet av paravbildningen (q₁,q₀π). Fullstendig lukning under 0,a,b gir **23** klassepar. Fiberfordeling: 18 nye klasser har én gammel partner, ny avvisningsklasse har fem; altså 18+5=23.

**DER:** Hvis en kvotient skal bevare begge klassifikasjonene, må dens ekvivalens ligge i E₁∩E₀; derfor har den minst 23 klasser. Dette er en minimal felles *beskrivelsesstruktur*, ikke bevis for faktisk fysisk proveniens.

## 2. Formell skillelighet er ikke det samme som sikker tilgjengelighet

Betrakt ukjent aktuell tilstand X∈{A,B}. Et endelig ord w skiller A,B som språktilstander hvis nøyaktig én av fortsettelsene havner i ⊥. Korteste slikt ord er **0a**:
- A —0→ C —a→ ⊥
- B —0→ S —a→ A.

Hvis ⊥ betyr uopprettelig tap av akkurat den lukningen vi forsøker å bevare, er 0a **ikke en robust trygg undersøkelse**.

**NEG (sikker identifikasjon):** Anta at (i) kontrolleren velger én handling som må være kompatibel med *alle* aktuelle mulige tilstander, (ii) alle kompatible handlinger gir identisk observerbar «OK»-respons, (iii) ingen annen kanal avslører X, og (iv) ingen inkompatibel handling kan utføres uten fatal lukningsbrudd. Da kan ingen trygg strategi identifisere initialtilstanden A kontra B. Induksjon: Samme trygge handling og samme svar i begge hypoteser medfører samme neste valg. Den observerte transkripsjonen er uavhengig av initialtilstanden.

Dette sier **ikke** at en skjult forskjell er fysisk umulig å undersøke. Det sier at slik undersøkelse er umulig **under de valgte tilgangs- og overlevelsesbetingelsene**.

## 3. Trygg sammenslåing uten kjennskap til opprinnelsen

Fra belief {A,B} er eneste trygge ett-hendelseshandling 0:
- {A,B} —0→ {C,S}.
- {C,S} —0→ {S}, altså **00** synkroniserer.
- {C,S} —b→ {B}, altså **0b** synkroniserer.

Begge er trygge fra begge utgangstilstander. Ingen enkelt handling synkroniserer A og B trygt; **minste synkroniseringslengde er 2**. Uttømmende belief-lukning gir seks nåbare trygge belief-sett: {A,B}, {C,S}, {S}, {B}, {A}, {C}.

Hvis X₀ er uniform på {A,B}, og alle trygge overganger bare rapporterer «OK», får vi:
- H(X₀ | observerte svar på 00)=1 bit: ingen identifikasjon av opprinnelsen.
- X₂=S med sikkerhet, altså H(X₂)=0 bit: den aktuelle operative usikkerheten er borte.

**DER:** En tidligere virksom forskjell kan gjøres irrelevant gjennom en trygg *mange-til-én-videreføring* uten å avleses eller identifiseres. «Lære hvilken det var» og «gjøre det unødvendig å vite» er forskjellige operasjoner.

## 4. En recoverable probe endrer betingelsene

Utvid modellen eksplisitt med en reserve r∈ℕ, minimum r≥1 og en **ny** mekanisme som kan gi en observerbar, ikke-fatal «avvist»-respons etter foreslått 0a. Hele prøven koster c>0; en avvisning koster i tillegg L>0. Ved avvisning realiseres ikke den inkompatible a-hendelsen; mekanismen beholder siste kompatible tilstand. Dette er **ikke samme modell** som fatal absorberende ⊥.

Fra ukjent X∈{A,B} skiller prøven begge tilfellene og bevarer ytre lukning hvis og bare hvis

    r_start >= 1 + c + L.

For c=1,L=2 er minste heltallige startreserve **4**. Da kan kontrolleren lagre ett bit om avvist/akseptert. Med r_start=3 vil samme forsøk i A bruke opp reserve og er ikke robust.

**Viktig:** Dette demonstrerer betinget tilgang til en forskjell, ikke at systemet spontant har skapt probe, ressurser eller nytt alfabet. Etter sammenligningen kreves separat betingelse for videre ressursforsyning dersom senere prøver også koster noe.

## 5. Hva eksperimentet falsifiserer

- **NEG:** Syntaktisk skillelighet innebærer ikke sikker, fysisk realiserbar skillelighet.
- **NEG:** Identifisering av historisk forskjell er ikke nødvendig for å oppnå kjent aktuell tilstand: 00 samordner uten informasjon om opprinnelsen.
- **NEG:** En syntaktisk ekvivalensklasse i nytt regime behøver ikke ha entydig gammel motpart, selv om en oversettelse av hvert konkret ord finnes.
- **NEG:** Felles algebraisk klassepar er ikke i seg selv kausal historisk proveniens.
- **OPEN:** Kan en recoverable probe selv oppstå gjennom lokal relasjonering uten at riktig målsplitt eller et ferdig globalt prøverepertoar er lagt inn?
- **OPEN:** Når blir samordning utilstrekkelig fordi individets egen videreføring krever **å bevare** forskjellen og ikke slette den?
- **OPEN:** Hvilke ressurs- og adgangsvilkår gir både trygg prøving og historisk varig skillelighet i en lukket ressursmodell?
- **OPEN:** Kan en overgang mellom ekvivalensregimer bevare en fysisk etterfølgerforbindelse uten en kanonisk klasseidentitet?

## Reproduksjon

Kjør fra repositorieroten:

    python3 experiments/relata_safe_probes/reproduce.py

Forventede verdier: monoid 6/19, felles klassepar 23, fiberfordeling 18×1 + 1×5, korteste fatale skilleord 0a, korteste trygge samordninger 00 og 0b, seks nåbare trygge belief-sett og minste recoverable-prøvereserve 4 ved c=1,L=2.

Ingen GitHub Actions- eller ekstern empirisk verifikasjon påstås. Beregningene er endelige REP/DER-kontroller; GTRCMs ontologiske GEN-problem står åpent.
