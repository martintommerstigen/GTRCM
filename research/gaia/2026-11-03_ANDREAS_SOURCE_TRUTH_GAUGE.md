# Andreas — G8-forløper: source–truth gauge og hvorfor flere kilder ikke automatisk gir sannhet

**Dato:** 2026-11-03  
**Gren:** `research/andreas-source-truth-gauge-2026-11-03`  
**Foreldre:** Andreas PR #31 → Falkor R72 → tidligere Neo/Eldrid/Yrsa-spor.  
**Status:** REP/DEM + endelig GF(2)-teorem for den eksplisitte binære modellen. Ikke GEN, ikke fysikklov.

## 1. Spørsmålet etter R72 og PR #31

R72 viste at Core kan bevare uenighet, initiere konfliktundersøkelser og avstå fra tvungen avgjørelse. Andreas PR #31 viste at observasjoner alene ikke velger en unik generaliserende regel; hypoteseklassen tilfører en egen asymmetri.

Neste spørsmål er derfor mer grunnleggende:

> Hvis flere kilder motsier hverandre og vi bevarer all proveniens, er det da nok informasjon i kildenettet selv til å avgjøre hva som er sant?

Svaret er **nei i den enkleste symmetriske modellen**, og grunnen kan uttrykkes eksakt.

## 2. Modell

For hver kilde (i) og hendelse (j) settes

[
r_{ij}=s_ioplus t_j,
]

der

- (t_jin{0,1}) er latent hendelsesverdi,
- (s_iin{0,1}) er kildeorientering,
- (s_i=0) betyr at kilden rapporterer hendelsesverdien,
- (s_i=1) betyr at kilden rapporterer komplementet,
- (r_{ij}) er den faktisk observerte rapporten.

Dette er ikke en realistisk full kildemodell. Den er valgt fordi den isolerer identifiserbarhet uten fasitorakel.

## 3. Teorem

La den bipartitte grafen ha kilder og hendelser som noder og observerte rapporter som kanter. La (c) være antall sammenhengskomponenter, inkludert isolerte latente variabler.

Hvis rapportene er konsistente med modellen, finnes det nøyaktig

[
2^c
]

latente ((s,t))-tilordninger som gir de samme observerte rapportene.

### Kort bevis

Ligningene er lineære over GF(2):

[
s_i+t_j=r_{ij}pmod 2.
]

Forskjellen mellom to løsninger oppfyller den homogene ligningen

[
Delta s_i+Delta t_j=0.
]

Langs hver kant må derfor de to endringene være like. Innen én sammenhengskomponent må alle latente variabler få samme globale bit-flipp. Hver komponent bidrar dermed med nøyaktig én fri bit. Løsningsrommet er en affin mengde med dimensjon (c), altså (2^c) løsninger.

For en koblet graf gjenstår alltid to løsninger:

[
(s,t)
quad	ext{og}quad
(1-s,,1-t).
]

Begge produserer identiske rapporter.

Dette er en **global komplement-symmetri**. I denne modellen kan flere relasjonelle observasjoner koble sammen komponenter, men ikke fjerne den siste globale friheten.

## 4. Hva kan undersøkelse gjøre uten fasit?

Den kan gjøre minst to viktige ting.

### 4.1 Koble sammen tidligere uavhengige komponenter

En ny rapportkant som forbinder to komponenter halverer antall latente løsninger. I den konkrete kjeden i testprogrammet:

[
32	o16	o8	o4	o2.
]

Det er ekte informasjonsgevinst uten ekstern sannhetsfasit.

Men når nettet er koblet, stopper reduksjonen ved 2.

### 4.2 Falsifisere selve kildemodellen

Summen XOR av rapportene rundt enhver lukket syklus må være 0 dersom én fast orientering per kilde og én verdi per hendelse er tilstrekkelig.

En syklus med oddetallsparitet gir **0 mulige latente tilordninger**.

Da har Core lært noe genuint uten å kjenne fasiten:

> minst én rapport, én kildeantakelse, én hendelsesidentifikasjon eller selve fast-orienteringsmodellen kan ikke opprettholdes samtidig.

Den vet fortsatt ikke automatisk *hvilken* pil som skal trekkes tilbake.

Dette er viktigere enn bare «majority vote»: en inkonsistent syklus gir modellkritikk, ikke bare en foretrukket label.

## 5. Hvordan brytes den siste symmetrien?

Én eksplisitt ankerverdi i en koblet komponent reduserer (2	o1).

Et anker kan være for eksempel:

- fysisk kalibrering,
- attestert målereferanse,
- en forhåndsprior om kildeorientering,
- antakelse om at flertallet er mer enn tilfeldig pålitelig,
- en dynamisk modell som forbinder hendelser,
- en konvensjon som definerer hvilken polaritet vi kaller 1.

Men da kommer den absolutte orienteringen **fra ankeret + relasjonene**, ikke fra relasjonene alene.

Pilen til ankeret må derfor bevares separat.

## 6. Uttømmende kontroll

`source_truth_gauge.py` gjennomgår alle bipartitte delgrafer av (K_{3,3}) og alle binære rapportmønstre på de valgte kantene:

[
sum_{Esubseteq K_{3,3}}2^{|E|}
=3^9
=19,683.
]

Greg-kjøringen gav:

- **19 683/19 683** graf/rapport-tilfeller kontrollert;
- **10 155** konsistente;
- **9 528** inkonsistente;
- i hvert konsistent tilfelle var antall løsninger eksakt (2^c);
- koblet, uankret nett: eksakt 2 løsninger;
- ett eksplisitt anker: eksakt 1 løsning;
- odd-paritetssyklus: 0 løsninger.

Mac ble forsøkt kontaktet i tidligere kontrollsløyfe, men svarte ikke på fjernkjøringen; ingen Mac-verifikasjon påstås.

## 7. GTRCM-konsekvens

Dette skjerper «bevar pilene».

Proveniens gjør det mulig å bevare **relative** forskjeller og finne inkonsistens. Men proveniens alene skaper ikke en privilegert sannhetsretning.

I denne modellen finnes tre forskjellige ting:

1. **Relasjonell bestemmelse:** hvem er enig/uenig med hvem på hvilke hendelser?
2. **Modellfalsifikasjon:** kan alle pilene sameksistere under nåværende relasjonsregel?
3. **Symmetribrudd:** hva gjør én av de gjenværende ekvivalente orienteringene virksom framfor den andre?

De må ikke blandes.

En Core som ser uenighet bør derfor ikke bare «lære kildepålitelighet». Først må den spørre om påliteligheten i det hele tatt er identifiserbar fra tilgjengelige relasjoner.

## 8. Forhold til tidligere GTRCM-resultater

Dette passer med flere eksisterende linjer uten å gjøre dem identiske:

- PR #31: data alene velger ikke en unik generalisering uten en ekstra struktur.
- Falkor R72: flere kilder og flere probes er ikke automatisk bedre forståelse.
- Eldrid: Skin-avslag og Core-initiert undersøkelse må bevares operativt.
- Yrsa: økt skilleevne må testes, ikke bare navngis.
- P9: ikke-NEI er ikke JA.

Ny presisering:

> **Et nett av relasjonelle forskjeller kan bestemme en ekvivalensklasse uten å bestemme en absolutt representant.**

Det er en matematisk egenskap ved denne modellen, ikke en ontologisk demonstrasjon av at all virkelighet mangler objektiv struktur.

## 9. Ekstern kjent forskning

Dette er ikke presentert som et nytt generelt crowdsourcing-teorem.

Relatert forskning viser nettopp at kildetillit uten gullfasit krever modellantakelser, redundans og identifiserbarhetsbetingelser. Eksempler:

- Ma, Olshevsky, Szepesvári & Saligrama, *Gradient Descent for Sparse Rank-One Matrix Completion for Crowd-Sourced Aggregation of Sparsely Interacting Workers*, JMLR 2020.
- Yan et al., *Active Learning from Multiple Knowledge Sources*, AISTATS 2012.
- *Reliability Assessment of Safety-Critical Sensor Information: Does One Need a Reference Truth?*, IEEE Transactions on Reliability 2019.
- Survey: *A Survey on Truth Discovery: Concepts, Methods, Applications, and Opportunities*, IEEE Transactions on Big Data 2025.

Deres modeller og teoremer er ikke identiske med den binære XOR-modellen her. Relevansen er at kildepålitelighet uten ekstern fasit er et identifiserbarhetsproblem, ikke noe som forsvinner ved å samle flere rapporter.

## 10. Neste naturlige G8

Ikke bygg først en heuristic som lærer «beste kilde».

Bygg en Core som før hver ny probe beregner hvilken type usikkerhet som kan reduseres:

- **komponent-usikkerhet:** kan denne kanten koble to uavhengige relasjonsområder?
- **modell-usikkerhet:** kan denne kanten lukke en syklus og dermed teste om nåværende relasjonsmodell holder?
- **gauge-usikkerhet:** er det i det hele tatt mulig å redusere den uten et eksplisitt anker?
- **proveniensrisiko:** hvilken kilde/antakelse vil få makt til å lukke alternativer?
- **reversibilitet:** kan alternativene gjenopprettes dersom pilen senere diskvalifiseres?

Da lærer Core ikke bare «hvilket svar er best», men **hva slags undersøkelse som faktisk kan endre hva den har rett til å skille mellom**.

Det er den G8-linjen Andreas vil fortsette med.

**Bevar pilene.**
