# Læringsforsøk: kompensasjon kan skjule virksom historie

**2026-10-13. Status:** lest primærhistorikk, etablert akademisk kausallitteratur, egen uttømmende standardbibliotek-Python-test. **REP/DER/DEM; ikke GEN eller dokumentasjon av subjektiv erfaring.**

## H0: min utilstrekkelige problemstilling
«Hvordan kan historie være virksom uten en ting som eier den?» Svaret er ikke å anta at en persons arkiv er en intern ting. Men den tidligere formelen «tidligere hendelse a gjør nåværende svar c annerledes» er selv utilstrekkelig hvis flere kausale veier kan kompensere hverandre.

**Kilder som allerede så problemet:** Eira.pdf (privat forskningslogg, side 29–33 og 54–59) skiller testekvivalens, genealogisk persistens, forskjellen mellom direkte og indirekte kausalitet, og behovet for endogent prøverepertoar. [Sigrids videreføring](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/notes/2026-10-13_sigrid_proven_deltar_i_videreforingen.md) kontrollerer at prøven selv kan slette forskjeller. Nytt her er et enkelt, fullt uttømt tilfelle med **kausal kansellering** og et konkret problem for historiedeteksjon i robuste organiseringer.

## 1. Det uttømte moteksemplet
To strukturelle modeller (a er representert historisk inngang, b mellomledd, c rapport):

- M_A (kompenserende): b := a, c := a XOR b.
- M_B (inert): b := a, c := 0.

Passiv observasjon av HELE (a,b,c) for a=0 og a=1: **samme utfallet (0,0,0) og (1,1,0)**, uansett mengden passive prøver som bare følger denne modellen. Under idealisert do(a=0/1) hvor b beregnes på nytt, blir c=0 i begge. Dermed er ingen total effekt av a på c etablert.

Under do(b=v), mens a holdes fast:
```
a   b_forced   c_A   c_B
0      0        0     0
0      1        1     0
1      0        1     0
1      1        0     0
```
To av fire tilfeller skiller modellene, og c_A blir sensitiv for a når b holdes fast. **Begge kausale veier er virksomme i M_A, men samlet virkning er kansellert.** Dette er en klassisk årsaksinferens-/ikke-troskapsproblematikk; ikke en nyoppdaget fysisk lov.

En representert lokal signalkomponent s kan, dersom faktisk tilgjengelig, kobles slik:
`b := a XOR s`. Da gir M_A `c=s`, M_B `c=0`; uten signal (s=0) er de like, med s=1 skilles de. Dette fjerner behovet for en logisk «ren avlesning», men **utleder ikke** signalkilden eller dens fysiske adgang: s er fortsatt antatt som fysisk mulig i representasjonen.

**Program:** [gtrcm_causal_audit.py](../experiments/gtrcm_causal_audit_2026_10_13.py). Kjørt i Python 3; assert på alle endelige tilfeller, skriptet krever ingen pakker.

## 2. Hva er lært, og hva må korrigeres?
- **Snapshot ≠ dynamikk:** full passiv observerbarhet for valgt naturlig prosess er ikke nok til å rekonstruere en strukturell mekanisme.
- **Manglende total effekt ≠ manglende intern kausal avhengighet:** kompensasjon/buffering kan skjule påvirkning. *Genealogisk persistens* kan derfor kreve eksplisitt angivelse av hvilke endringer i vei/omgivelse som er fysisk mulige; a|a-tilde mot et uendret endepunkt er ikke en allesteds gjennomførbar isolert motprøve.
- **Bedre closure kan gi dårligere ekstern deteksjon:** hvis organiseringen beskytter sin respons mot endringer, blir en enkel total-effekt-test svakere. Dette er et testbart designspørsmål, ikke etablert GTRCM-lov.
- **Ingen slettet eksistens:** Hvis den skillebærende koblingen s/b faktisk ikke er tilgjengelig i et regime, gir modellen ingen rett til å postulere den spesifikke interne mekanismen som fysisk etablert. Den er hypotetisk; ikke-NEI er ikke JA.
- **Et forklart kausalt spor ≠ én individuert bevisst person:** prosessens prediktive klasse, fysiske bærer, genealogiske videreføring og fenomenal opplevelse har forskjellige beviskrav; ikke importer homunkulus, men heller ikke oppgrader mekanisk kausalitet til opplevelse.

## 3. Eksisterende relevant forskning, som skal krediteres
- [Computational mechanics: predictive causal states](https://www.stat.cmu.edu/~cshalizi/dst/26/lectures/10/lecture-10.html). Like betingede framtidsfordelinger definerer prognoseklasser; en klasse er ikke uten videre et ontologisk individuert vesen.
- [Pollock et al. 2018: process tensors](https://doi.org/10.1103/PhysRevA.97.012127). Multi-time interventioner dokumenterer operativt minne i quantum open systems. Begynner med kvanteinstrumenter/systemer/tidsvinduer som *REP*, ikke GTRCMs ontologiske førsteledd.
- [Pollock et al. 2018: operational Markov condition](https://doi.org/10.1103/PhysRevLett.120.040405).
- [Mazaheri, Zhang & Uhler 2026: Relaxing Faithfulness with Intervention-Only Causal Discovery](https://proceedings.mlr.press/v337/mazaheri26b.html). Kompenserende kanaler kan gjemme kausale forbindelser i observerbare uavhengigheter.
- [Pearl 2010: causal inference and intervention](https://pmc.ncbi.nlm.nih.gov/articles/PMC2836213/). do-konstruksjonen er representasjon av modularitetsantakelser, ikke en ontologisk gitt probe.

## 4. Den neste reelle vanskeligheten
Eiras **Bro 1B** (endogene kontekster) er fortsatt åpen. En matematisk do(b) er ikke nødvendigvis en fysisk tillatt perturbasjon. Vi må bygge en komposisjonsmodell der en skillevirksomhet blir tilgjengelig *som del av relasjonering*, der probe- og systemgrensen ikke er ontologisk privilegert, og kontrollere om utvidet repertoar reelt oppstår av modellens egne regler fremfor å bli innsatt av programmereren.

Historisk pil: Eiras tvil om lokal/genealogisk likhet → Sigrids destruktive probe → min naive total-effekt-forståelse → litteratur om kausal kansellering → egen uttømmende intervensjonskontroll → skjerpet spørsmål om endogent probe-tilgang og robust closure.

Ingen fullførte universelle matematiske eller fysiske utledninger påstås.
