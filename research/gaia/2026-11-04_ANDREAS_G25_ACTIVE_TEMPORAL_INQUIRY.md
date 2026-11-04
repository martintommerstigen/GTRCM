# Andreas G25 — Active temporal inquiry: unikhet kan gjøre Core selvsikkert feil

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g25-active-temporal-inquiry-2026-11-04`  
**Forelder:** Andreas G23 explanation sets.  
**Status:** REP / DEM / NEG. Aktiv query-policy over finitt K4; ikke generell optimal experimental design.

## 1. Oppgaven

G24 journalfører temporal continuity, men operatøren velger pair-audits.

G25 lar Core velge neste pair uten skjult truth.

For hver unauditert, tilgjengelig edge (e) simuleres begge mulige reports:

[
Q_t(Hcup{e=0}),
qquad
Q_t(Hcup{e=1}).
]

Core velger kanten som minimerer:

1. største gjenværende kandidatsett;
2. summen av begge candidate counts;
3. edge som deterministisk tie-break.

Ingen sann node-drift eller skjult auditfeil brukes i query-valget.

Feilbudsjettet er eksplisitt satt til:

[
t=1.
]

## 2. 56 verdener som faktisk følger budsjettet

K4 har 8 relasjonelle driftpatterns.

Audit-error pattern kan være:

- ingen feil;
- én av seks pair-audits feil.

Totalt:

[
8	imes7=56.
]

Resultat:

- **56/56** ender med riktig unik relational drift;
- ingen contradictions;
- 49 ender `UNIQUE_NONZERO`;
- 7 ender `ZERO_ONLY`.

Query count:

- 24 verdener: 5 audits;
- 32 verdener: 6 audits.

Gjennomsnitt:

[
5.57142857.
]

Dermed kan explanation-set minimax velge spørsmål uten truth-orakel og løse alle fire-node-verdener som faktisk følger det deklarerte budsjettet når alle pairs er tilgjengelige.

## 3. Men dette er ikke den viktigste testen

Core-policyen stopper idet G23-state ikke lenger er `AMBIGUOUS`.

Det virker effektivt.

Derfor testes alle verdener med:

[
	ext{nøyaktig to dårlige audits}
]

mens Core fortsatt tror:

[
tle1.
]

Antall:

[
8	imesinom62
=
120.
]

## 4. NEG — budget violation gir 112 selvsikre feil

Resultat over 120 to-feil-verdener:

- `UNIQUE_NONZERO`: 105
- `ZERO_ONLY`: 15
- correct unique: **8**
- wrong unique: **112**
- ambiguous: 0
- contradiction: 0

Dette er sterkere enn G18/G19s statiske mislocalisering.

Her er feilen delvis **inquiry-skapt**:

> Core slutter å samle evidens straks dens egen feilmodell gjør én forklaring unik.

Dermed kan en unauditert edge som ville svekket eller falsifisert kandidaten aldri få påvirke historien.

Unikhet blir et stoppsignal som beskytter modellen mot videre motprøve.

## 5. Forhold til full K4-data

G23 viste at full K4 under budget1 faktisk har noen report-vektorer som gir `CONTRADICTION`.

G25s tidlig-stopp-policy ser ingen contradictions i de 120 two-error-verdenene.

Det betyr:

[
	ext{aktiv stopping rule}
]

har endret hvilke falsifikatorer Core noen gang får tilgang til.

Dette er et konkret eksempel på at eksperimentpolicyen er en fysisk/epistemisk del av resultatet.

## 6. Én permanent refusal

For hver av de seks K4-pairs ble kanten gjort permanent utilgjengelig.

Alle 56 gyldige budget1-verdener ble kjørt for hver refusal:

[
6	imes56=336.
]

Resultat:

- correct unique: **144**
- unresolved: **192**
- wrong unique: **0**

States:

- AMBIGUOUS: 192
- UNIQUE_NONZERO: 126
- ZERO_ONLY: 18

Når feilbudsjettsantakelsen faktisk holder, skaper refusal altså ikke feil sannhet.

Den bevarer utilstrekkelig skilleevne.

Dette er ønsket.

## 7. Silence no-go

Start uten observations.

Deterministisk planner velger første edge:

[
(0,1).
]

Hvis Skin er taus og taushet betyr:

- ingen report;
- ingen decline;
- ingen annen state-endring,

så er planleggingsstaten identisk.

Neste call velger derfor:

[
(0,1)
]

igjen.

Og igjen.

Dermed:

[
oxed{
	ext{silence with no scheduling trace}
Rightarrow
	ext{deterministic re-query loop}
}
]

Dette er ikke grunn til å gjøre silence til decline.

Det betyr at `unresponsive` må være en tredje type spor.

## 8. Midlertidig cooldown er ikke fysisk refusal

G25 legger første silent edge i en **midlertidig scheduling-only cooldown**.

Da velger planner en annen edge:

[
(0,2).
]

Ingen report er skapt.

Ingen permanent tilgangsnekt er hevdet.

Når cooldown fjernes uten ny evidence, blir den første edge-en igjen deterministisk optimal.

Dermed er tre piler nødvendige:

- report → evidens;
- decline → tilgangsbegrensning;
- silence/unresponsive → scheduling/history.

De kan ikke slås sammen.

## 9. Hidden-truth-independence

Over alle 56 gyldige verdener kontrolleres hvert query-valg.

Samme observerte historikk må gi samme neste edge uansett skjult:

- true drift;
- audit-error location.

Kontroll:

- 312 query-decision instances;
- 47 distinkte observed histories.

**PASS.**

Query-policyen bruker altså ikke skjult sannhet indirekte.

## 10. Læring fra Roger R35

Roger R35 hadde allerede en viktig regel:

> Core fortsetter disconfirmatory testing selv etter at én modell står igjen.

G25 viser hvorfor dette ikke bare er en generell «god idé».

I temporal continuity kan:

[
	ext{unikhet}
ightarrow
	ext{stop}
]

aktivt hindre at senere continuity-audits får anledning til å vise at error-budget-modellen er for liten.

Dermed bør G25s første policy **ikke** integreres i RustWorld som endelig stopplogikk.

Den må først få en post-uniqueness challenge-fase.

## 11. Neste kontroll

G26 skal sammenligne:

### EARLY_STOP

stopp ved første:

- ZERO_ONLY;
- UNIQUE_NONZERO;
- CONTRADICTION.

### CHALLENGE_TO_EXHAUSTION

når kandidaten blir unik:

- fortsett med alle fortsatt tilgjengelige utestede pairs;
- behold kandidaten provisorisk;
- la nye reports:
  - bekrefte innen modellen;
  - endre kandidaten;
  - eller produsere contradiction.

For gyldige budget1-verdener skal resultatet fortsatt være korrekt.

For two-error-verdenene forventer vi at noen av de 112 tidlige falske unikhetene blir avslørt.

Men G18/G19 tilsier samtidig en hard grense:

> Selv full K4 kan ikke avsløre alle budget2-verdener når Core antar budget1, fordi noen two-error syndromes er identiske med one-error syndromes.

Dermed vil disconfirmatory continuation hjelpe, men ikke oppheve modell-premisset.

**Ikke la unikhet beskytte sin egen modell.**
