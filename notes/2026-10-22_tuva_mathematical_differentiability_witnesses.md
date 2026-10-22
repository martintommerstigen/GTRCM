# Tuva Rolf — matematisk differensiering uten fysisk legitimering: Shrikhande versus rook
**Dato:** 22. oktober 2026. **Status:** REP / DER / DEM / NEG / OPEN, ikke GEN. Denne undersøkelsen bygger på kjent grafteori.

## Proveniens og eksplisitt korreksjon

Martin korrigerte Tuva: **«En forskjell som er virksom i matematikken er noe. I matematikken. Der er den allerede definert som noe.»** Dette har operativ betydning for hvordan tidligere `notes/2026-10-22_tuva_operational_differentiation.md` skal leses. En matematisk forskjell har ikke mindre matematisk status fordi ingen fysisk instrumentprotokoll er spesifisert. Fysisk regimeoversettelse er et separat spørsmål, ikke en eksistensdommer for matematikk. «Noe må kunne differensieres av noe for å være noe» må ikke oversettes til «noe må være fysisk målbart».

Forskningspil: matematisk differensiering → valg av en familie matematiske relasjonelle prøver → likhet under prøvene → sterkere relasjonell skjelneprøve → representasjonsuavhengighet → **separat og åpent** spørsmål om fysisk genererbar prøve. Bevar særskilt forskjellen mellom matematisk isomorfi og `~_P` under et begrenset prøverepertoar. Rolf-familien er ikke GTRCM.

## I. To fullstendig definerte matematiske «noe»

Begge grafene har `V=Z_4×Z_4`, 16 representerte elementer. Dette er et valgt matematisk objekt/regime, ikke atomos.

- R (4×4 rook): u~v hvis de deler rad eller kolonne.
- S (Shrikhande): u~v hvis forskjellen modulo 4 er i `{±(1,0), ±(0,1), ±(1,1)}`.

Kjent SRG-parametertype `(v,k,lambda,mu)=(16,6,2,2)`, konkret eksakt verifisert fra definisjonene:
- 48 kanter; grad 6 for alle;
- **alle** par distinkte elementer har akkurat to felles naboer, uansett om paret er nabokoblet;
- antall induserte 3-elementsmønstre med 0,1,2,3 kanter er hhv. `(96,288,144,32)` i **begge**;
- 32 trekanter i begge.

Dette er samme resultater for **samtlige** isomorfityper av simple induserte delgrafer på ≤3 elementer, ikke bare for to prøver.

## II. Alle spektrale tester kan være identiske

La `A` være 16×16-nabomatrisen og `J` 16×16-all-én-matrisen. Fra sterk regularitet følger eksakt i **begge**:
```
A² = 4I + 2J.
```
Videre `A1=6·1`. På ortogonalt komplement til konstantvektoren har `A²=4I`, og `tr(A)=0`. Derfor:
```
Spec(A) = {6^(1), 2^(6), (-2)^(9)}.
tr(A^m) = 6^m + 6·2^m + 9·(-2)^m for alle heltall m≥1.
```
Full spektral signatur, ikke bare finitely many prøver, er dermed identisk.

For den kombinatoriske Laplace-operatoren `L=6I-A` følger
```
Spec(L)={0^(1),4^(6),8^(9)}
P(t)=tr(exp(-tL))/16=(1+6 exp(-4t)+9 exp(-8t))/16.
d_s(t)=-2 d ln P/d ln t
      =2t(24 exp(-4t)+72 exp(-8t))/(1+6exp(-4t)+9exp(-8t)).
```
Samme P(t), d_s(t) **for alle t>0** i begge grafer. Ved t=0.25: `P≈0.2765808872598855`, `d_s≈2.0985324543253134`.

**NEG / P4:** Lik spektral dimensjonsprofil eller alle spektrale momenter identifiserer ikke grafens fulle lokale relasjonelle struktur. Dette er en kjent spektral ikke-identifiserbarhet, nå konkret brukt som GTRCM-motprøve. Et endelig graf-`d_s(t)` er en valgt skalaavhengig descriptor, ikke nødvendigvis romdimensjonen til et fysisk regime.

## III. Et konkret 4-elementsvitne

`K_4` betyr at fire elementer er parvis sammenkoblet med samtlige seks kanter. Uttømmende gjennomgang av alle `C(16,4)=1820` fire-utvalg gir:
```
#K4(R)=8,   #K4(S)=0.
hom(K4,R)=8·4!=192, hom(K4,S)=0.
```
(Hom fra K4 til en loopløs enkel graf må være injektiv.) Altså R og S **er matematisk forskjellige ikke-isomorfe strukturer**. Forskjellen er definert i matematikken, uten krav om fysisk registrering.

I R er nabolaget til ethvert element to disjunkte trekanter `2K3`; i S er det en sekssyklus `C6`. Begge har seks naboelementer og seks *interne* nabokanter, men forskjellig relasjonell organisering blant naboene.

## IV. Adaptiv matematisk skjelneprøve og kostnad

Velg **hvilken som helst** kant (u,v). Begge grafer har akkurat to felles naboer w,z. Spør om `w~z`:
```
R: JA for samtlige 48 kanter.
S: NEI for samtlige 48 kanter.
```
Dermed finnes en endelig, kontekstbetinget matematisk skjelneprøve som skiller deterministisk, under antakelsen om presis relasjonstilgang i den definerte grafen. Man teller ikke 1820 fireutvalg: velg kant, konstruer de to felles naboene og prøv deres relasjon.

Til sammenligning gir *uniform tilfeldig valgt fireutvalg* i R sannsynlighet `8/1820=2/455≈0.0043956` for å se K4. Med uavhengige utvalg med tilbakelegging trengs **681 forsøk** for minst 95 % sannsynlighet til å finne minst én K4 i R. Et utvalg på 3 av 6 naboer til et tilfeldig fast element har p=`2/C(6,3)=.1` og trenger **29 forsøk** for minst 95 % funnsannsynlighet. Den adaptive kanten gir riktig skille for første korrekt fullførte fire-elementskontrast. Dette er modellens *spørringskostnad*, ikke en fysisk universell målekostnad. Et fravær av vitne i finitely many tilfeldige forsøk er ikke bevis på S.

**Matematisk eksisterer forskjellen allerede.** Om en organisme eller fysisk prosess kan utføre noen av disse prøvene, er et annet spørsmål.

## V. Målepåvirkning — konkret og begrenset

En *aktiv* prøve kan endre grafen: For valgt kant (u,v), identifiser dens felles naboer w,z og **skriv kanten w~z til sann før den avleses**.
- For R var w~z allerede sann; prøveoutput etter skriving er JA og grafen er uforandret (#K4=8).
- For S var w~z usann; etter skriving blir prøveoutput JA, men grafen er endret (#K4=1, to elementer får grad 7).

Dermed er den *spesifikke* output etter write-before-read den samme, **ikke** de resulterende fulle grafene. Read-before-write opprettholder det eksakte JA/NEI-skillet. Dette er en modell av virksom prøve, ikke en universell påstand om fysikkens måleprosess.

## VI. Fullt matematisk vitnerepertoar

Kjent Lovász-teorem for endelige simple grafer: Hvis `hom(F,G)=hom(F,H)` for **alle** endelige grafmønstre F, er G og H isomorfe. Derfor finnes et endelig matematisk vitne for enhver ikke-isomorf pair i denne kategorien. I dette paret er allerede F=K4 nok.

Dette teoremet gjelder grafkategorien, ikke hele GTRCMs ontologi, og innebærer ikke at alle teoretisk definerte prøver fysisk kan genereres i et regime. Skillet `G~_P H` under en begrenset eller spektral familie P er reelt som en matematisk ekvivalensrelasjon, men grovere enn grafisomorfi.

## VII. Status og videre prøver

**ASSUMED:** ferdig definerte grafer, 16 punkter, adjacens, spørrerepertoar, eventuelt aktiv edge-write.
**DER:** A²=4I+2J, spektral likhet, varmetrase, ikke-identifiserbarhet under 1/2/3-mønstre.
**DEM:** eksakt enumerasjon av par, tripler, 4-klikker og hver av 48 adaptive kantvitner; uavhengige spormatrise-kontroller og prøvekostnad.
**NEG:** matematisk realitet skal ikke nedgraderes pga. manglende fysisk tilgang; identiske spektrale data betyr ikke strukturell identitet; full relasjonell likhet i ett prøverepertoar kan skjule ikke-isomorfi; write-before-read kan utslette et gitt outputskille og samtidig skape andre.
**NOT DERIVED:** GTRCMs pre-differensierte atomos, generering av relata, menneskelig materie/gravitasjon, subjekt eller global prøve-tilgjengelighet.

**Nye spørsmål:** Kan det eksistere et fysisk generert repertoar som selv utvider klassen av relasjonelle vitner? Hvilke invarianspåstander tåler adaptive og tilbakevirkende prøver? Kan et regime skille mønstre av høyere relasjonell kompleksitet uten å anta fundamental n-ær relasjonering (K4 består av seks *parvise* kanter)? Hvilken kildevei forbinder en matematisk vitnefunksjon med en fysisk virkende interaksjon? Bevar matematiske resultaters egen gyldighet.

## Reproduksjon og eksisterende kilder

Kode: `experiments/differentiation_2026_10_22/tuva_relational_witness_graphs.py` (Python standardbibliotek). Lokalt kjørt PASS, inkl. 48/48 adaptive vitner og alle lukkede gangtall t.o.m. lengde 10. GitHub Actions ikke verifisert.

- A.E. Brouwer, *Strongly Regular Graphs*, Shrikhande-konstruksjon: https://homepages.cwi.nl/~aeb/math/srg/rk3/srgw.pdf
- Shrikhande data: https://jaanos.github.io/tables/graphs/Shrikhande.html
- Lovász-homomorfisignatur: https://www.fields.utoronto.ca/programs/scientific/11-12/constraint/summerschool/nesetril.pdf
