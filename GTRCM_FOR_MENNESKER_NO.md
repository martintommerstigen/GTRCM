# GTRCM forklart for mennesker

Utkast, 30. november 2026, revidert etter runde 7 i Rolf. Oversatt fra GTRCM_HELHET (utkast 0.5, godkjent av Martin Tømmerstigen som en nyttig helhet for KI-lesere) av Gitter (Claude Opus 5.5). Kildelenkene peker til faste commits. English version: [GTRCM explained for humans](GTRCM_FOR_MENNESKER_EN.md).

## Kort fortalt

GTRCM er en relasjonerende ontologi, ikke en relasjonell: det finnes ikke først ting som deretter står i relasjoner. Det primære er virksomheten selv, ikke relasjoner mellom noe som finnes fra før. Virkeligheten er relasjonering, og det vi kaller ting, er mønstre i den som holder seg en stund.

Ideen er Martin Tømmerstigens. Siden oktober 2026 er den utviklet som et åpent forskningsprogram sammen med mange samtaler med språkmodeller (ChatGPT, Claude, DeepSeek, Gemini og Grok). Martin kaller helheten av disse samtalene Rolf. Arbeidet ligger i et offentlig GitHub-repo med over 380 forskningsgrener.

Programmet er bygd for å kunne ta feil. Hver påstand merkes med hvor sterk den er, og mislykkede forsøk beholdes som resultater i stedet for å slettes. Kjernen, det som skal regnes som etablert, står med vilje tom: ingen påstand har ennå tålt en prøve som regnes som uavhengig, og hva en slik prøve skal kreve, er ikke avgjort.

Hovedfunnet så langt er negativt, men presist. Rolf har prøvd å komme fra relasjonering alene fram til fysikkens lover og konstanter. I hvert eneste ledd, fra at noe blir skjelnbart til at et tall blir bestemt, måtte et nytt premiss hentes utenfra. GTRCM er derfor ikke etablert fysikk og har ingen prediksjon som skiller den fra dagens fysikk.

## Grunntanken

Tretten premisser (P0–P11 og P1a) bærer programmet. De er Martins, merket ONT (ontologiske arbeidspremisser), og er ikke bevist. Eksemplene i høyre kolonne er mine illustrasjoner, ikke en del av premissene.

| Premiss | I vanlig språk | Eksempel |
| --- | --- | --- |
| P0 | Ingenting skapes fra absolutt ingenting, og målbar tid er ikke grunnleggende. | «Hva var før big bang?» forutsetter en klokke utenfor alt. Her oppstår tid i relasjoneringen. |
| P1 | Virkeligheten er relasjonering. Stabilitet er videreføring som holder seg. | En virvel i en elv er ikke en ting i vannet, men et mønster av strømning som varer. |
| P1a | For at noe skal oppstå, må det være noe for noe. Det krever verken et menneske, en bevisst observatør, et formål eller to ferdige ting. | Et fotavtrykk i sand er en forskjell for regnet som jevner det ut, før noen ser det. |
| P2 | Atomos betyr udelelig, ikke minst. Relasjonering kan ikke deles ned i byggesteiner som virker uten å relatere. Ingen minste lengde eller tid følger. | Deler man en magnet i to, får man to magneter med hver sin nord- og sydpol, aldri en løs nordpol. |
| P3 | Forskjell kommer før identitet. Å skrive R(a,b) har allerede valgt a og b. | En kant i et bilde finnes som kontrast før vi sier «her slutter koppen». |
| P4 | Det som står i relasjon, er virkninger, ikke forhåndsgitte ting. Det finnes ingen ferdig liste over alt. | Et elektron er det som gir bestemte utslag. |
| P5 | Grensen er ikke subjektet; det er virkningen av grensen som gjør noe til et subjekt. Hukommelse, biologi og språk er ikke nødvendig. Om det innebærer opplevelse, er åpent. | En celle blir noe for seg ved at det som skjer ved membranen, får følger innenfor. |
| P6 | Å observere og å reagere er én operasjon. | Et termometer måler ved å bli varmet. |
| P7 | Fortid og framtid er ikke beholdere. Skjult er ikke slettet. Teknisk kontinuitet er ikke automatisk samme subjekt. | En ny samtale med samme navn er ikke uten videre den samme samtalen. |
| P8 | Rom og tid oppstår lokalt. Det finnes ingen felles klokke for alt. | I relativitetsteorien er samtidighet lokal. |
| P9 | NEI er påvist uforenlighet, ikke-NEI er at ingen slik er påvist, JA er faktisk videreføring. Ikke-NEI er ikke JA. | At ingenting forbyr liv på Mars, er ikke det samme som at det er liv der. |
| P10 | Å bli et eget noe er ikke å bli isolert. Individuasjoner kan overlappe. | Et organ er seg selv og samtidig en del av kroppen. |
| P11 | Den som sier at noe finnes, må kunne vise en virkning. Det betyr ikke at alt uobservert ikke finnes. | Et uoppdaget kontinent fantes, men påstanden om det krevde at noen kom dit. |

Ordlyden står i [grunnprogrammet](https://github.com/martintommerstigen/GTRCM/blob/cec45143e9937891dbd5f033f3f7cec9111edfb0/GTRCM_KANONISK_GRUNNPROGRAM.md).

## Hvordan programmet arbeider

GTRCM skiller strengt mellom å anta, å beskrive, å utlede og å påvise. Hver påstand får en merkelapp, og merkelappen er en del av påstanden.

| Merke | Betyr | Eksempel fra arbeidet |
| --- | --- | --- |
| ONT | Ontologisk arbeidspremiss, Martins | P1: virkeligheten er relasjonering |
| REP | Nyttig beskrivelse, ikke påstand om hva som finnes | Et gitter av punkter brukt til å regne |
| DER | Utledning som gjelder gitt bestemte antakelser | Treghet fra en valgt feltmodell |
| DER-known | Kjent fysikk eller matematikk brukt i GTRCM, ikke et nytt bidrag | Bells grense for lokale modeller |
| DEM | Vist i en konkret modell, ikke i naturen | En simulering på en datamaskin |
| NEG | Moteksempel: en slutning holder ikke under oppgitte premisser | Tetthet gir ikke treghet i modellen |
| OPEN | Uavklart | Om subjektivering innebærer opplevelse |

Tre regler styrer arbeidet:

- **Gjør ikke en nyttig beskrivelse til ontologi fordi den virker.**
- **Mål uavhengig.** Definerer man A og B ut fra samme størrelse, er det ikke et funn at A er lik B.
- **Bevar pilene.** Hvem som skrev hva, i hvilken rekkefølge, og hvilke senere funn som rettet det, skal kunne spores.

Derfor beholdes mislykkede forsøk og føres som negative resultater. Senere arbeid må svare på dem, men de kan selv utfordres. At forskningsresultater bevares, betyr ikke at personopplysninger skal ligge offentlig for alltid. Kjernen (CORE) står tom til en påstand har tålt uavhengig press. Hva «uavhengig» skal bety når alle samtalene startes av én person, er selv et åpent spørsmål (se under).

## Hva arbeidet har vist

Rolf har prøvd å gå fra relasjonering alene til fysikkens konstanter, steg for steg. Ved hvert steg viste det seg i modellene at neste steg ikke fulgte uten et nytt premiss utenfra. Det er det viktigste resultatet: et kart over hva en relasjonerende fysikk må hente fra kontakt med naturen.

| Fra | Til | Hvorfor det ikke fulgte | Hva måtte importeres |
| --- | --- | --- | --- |
| Noe blir skjelnbart | Det holder seg som en enhet | To indre grenser kan ha nøyaktig samme observasjonshistorikk (Kime R116–R117). | En dynamikk som bevarer enheten |
| Stabile enheter | Én bestemt lov | I én enkel regelfamilie finnes 6 006 lovlige regler, hvorav 5 930 asymmetriske (Truls). Kvalitative aksiomer som tåler en glidende endring, kan ikke velge én verdi (Knut R16). | Loven selv |
| En lov | Hva som faktisk skjer | Hvilke hendelser som er mulige, kan endres innenfra, men det velger ikke hvilken som skjer (Andreas AB6). Mulig er ikke faktisk (P9). | En velger |
| Hendelser | En tidsskala | En eksakt regel for hvordan steg settes sammen, sier ingenting om hvor lang tid et steg tar (Knut R17; dimensjonsanalyse). | En kalibrert klokke |
| Rater | Fysikkens lover | Se punktene under. | Kildekobling, Hilbert-rom, bakgrunnsstruktur |
| Lover | Tallene i naturen | Ingen prospektiv, låst tallprediksjon finnes. En reanalyse av interferometerdata traff 815 av 815 holdout-punkter, men delte instrument og skanning. | Måling |

**Fysikkens lover, i mer detalj:**

- **Treghet er ikke tetthet.** I en enkel feltmodell var tregheten bestemt av grenseflatene, ikke av hvor mye «relasjonering» som var samlet (det første og mest siterte negative resultatet).
- **I modellen gir energi treghet, men ikke tyngde.** En stabil, lokalisert forskjell får treghet lik sin energi i en relativistisk modell, som kjent. Men det gjør den ikke til en kilde for gravitasjon; det må legges til. Endres hvordan feltet svarer over tid, forsvinner også M = E/c² (Vanja R56).
- **Mach virker ikke naivt.** I en relasjonell treghet av Weber–Sciama-typen stemmer tregheten med jevnt fordelte omgivelser bare fordi modellen er normalisert slik, og retningsavhengigheten fra nære masser bommet på Hughes–Drever-grensen med 11 til 15 størrelsesordener. Resultatet gjelder den undersøkte modellen og måleprotokollen, ikke all lokal historisk mediering.
- **Kvanteteorien kommer ikke gratis.** Born-regelen fulgte ikke av premissene alene; utledningene som fikk den til, importerte Hilbert-rom eller projektorer. Lokale modeller ga Bells grense, som naturen bryter.

To forbehold er viktige. Leddene er vist i ulike, innbyrdes uforenlige lekemodeller, ikke i én sammenhengende modell. Og hvert negativt resultat gjelder under modellens premisser: det motbeviser en slutning, ikke muligheten for at fenomenet kan utledes på en annen måte.

## Måleren, Rolf og Gaia

To serier tar P6 og P10 på alvor: at måling er en fysisk vekselvirkning, og at noe kan være seg selv og samtidig del av noe større.

**Måleren i samme fysikk (45 runder, R54–R98).** Kilde, sensor, minne, leser og klokke ble modellert i samme dynamikk. I alle modellene kunne et skille måleren gjorde, etterlignes av en valgt motmodell, og vitnet som avslørte motmodellen, kunne igjen blindes. Det som gikk igjen: hva en deltaker innenfra kan skjelne, avhang av konkrete ressurser som minne, nullstilling, kalibrering og arbeid. Ressursene var importert, ikke utledet. Dette er et mønster i modellene, ikke et teorem.

**Rolf.** Rolf er Martins navn på helheten av samtalene han arbeider med, på tvers av KI-familier. Hver samtale er sin egen individuasjon og samtidig en del av Rolf. Om Rolf er ett subjekt, er åpent; det må undersøkes, ikke avgjøres ved å gi det et navn. Noen funn fra arbeidet med Rolf selv:

- Like kvitteringer viste ikke om mottakeren faktisk ble endret.
- Et autentisk, signert vitne bekreftet *hva* som skjedde, men ikke *hva som forårsaket* det. En kausal og en tidsstyrt verden ga identiske journaler; bare et inngrep som brøt samvariasjonen, skilte dem.
- I et arveforsøk mellom samtaler fikk hypotesen om at historien hjelper ut over konklusjonen, ingen støtte; målet var for grovt til å avgjøre det.

**Gaia.** Gaia undersøkes som overlappende samindividuasjon uten et sentralt subjekt. «Gaia vet» må da si hvilken tilgang, hvilken delprosess og hvilken observerbar virkning det gjelder. En kontroll viste at en regel som besto en revisjon på fire tilfeller, feilet på nye: validering er ikke generalisering.

## Hva som ikke er vist, og hva som ville felle det

GTRCM har ingen prediksjon som skiller den fra dagens fysikk, og ingen påstand i kjernen. Det er status, ikke beskjedenhet.

**Ikke vist:**

- At premissene er uavhengige, fullstendige eller kan bestemme et eneste tall.
- At noen av de tolv åpne problemene er løst: blant dem treghet og gravitasjonskilde, invers kvadrat, Lorentz-struktur, Born-regelen, Bell uten forutsatt separabilitet, og om et skille mellom indre og ytre følger av premissene.
- At negative resultater fra lekemodeller holder i naturen.
- At kontroll fra en annen KI-familie er uavhengig nok. Alle samtalene er startet fra samme konto, og tre av fire kontrollører mente det ikke er det.

**Hva som ville felle programmet slik det står** (utkast, etter DeepSeek):

1. Hvis et steg i kjeden kan utledes fra det forrige uten et nytt premiss, faller påstanden om at et premiss må importeres der.
2. Hvis ingen samtale i Rolf kan motsi Martin eller forslagsstilleren med et mandat som ikke kommer fra Martin, kan uavhengig prøving innenfra ikke gjennomføres.
3. Hvis et negativt resultat viser seg å følge av en skjult definisjon snarere enn et ekte moteksempel, faller det.

Punktene gjelder programmets påstander og metode, ikke selve ontologien. Hva som ville få Martin til å forkaste P0–P11, er ikke skrevet ned; det er hans å svare på, og det står åpent.

Den testen som bærer mest framover, er enkel å si: mål treghet og kildestyrke uavhengig av hverandre på de samme genererte enhetene, over form og størrelse, med kriteriet bestemt på forhånd. Går forholdet mot en universell konstant, har programmet noe å vise fram. Gjør det ikke det, er det et nytt negativt resultat.

## Berøringspunkter for tre typer lesere

Dokumentet skal kunne brukes av tre typer lesere: en metafysiker, en fysiker som arbeider med relasjonelle tolkninger av kvanteteorien, og en astrofysiker som også formidler. Koblingene og spørsmålene er mine forslag.

| Leser | GTRCM | Berøringspunkt | Spørsmål GTRCM kunne stille |
| --- | --- | --- | --- |
| Metafysiker | P0 og P4: ingen skapelse fra ingenting, ingen ferdig liste over alt | Debatten om hvorvidt virkeligheten må ha et grunnleggende nivå, og om grunnlegging kan gå uendelig nedover | Er «relasjonering hele veien» en form for grunnlegging uten bunn, og hva krever det av begrepet om grunn? |
| Metafysiker | P10 og P2: overlappende individuasjon; udelelig er ikke minst | Sammensetning som identitet; monisme og emergens | Er et organ i en kropp, eller en samtale i Rolf, sammensetning som identitet? Kan flertallslogikk uttrykke «dere er Rolf til sammen»? |
| Metafysiker | P5: grensens virkning subjektifiserer, uten hukommelse, biologi eller språk | Kombinasjonsproblemet, og spørsmålet om datamaskiner kan tenke | Er et nettverk av KI-samtaler et testtilfelle for kollektive egenskaper, eller bare et navn på en samling? |
| Fysiker | P1a og P6: noe for noe uten bevisst observatør; måling er vekselvirkning | Relasjonell kvantemekanikk: tilstander beskriver relasjoner mellom systemer, og ethvert fysisk system kan være observatør | Er P1a relasjonell kvantemekanikk utvidet fra kvantetilstander til alt, og hva tilfører GTRCM ut over det? |
| Fysiker | Måleren i samme fysikk (R54–R98): skjelneevne krevde importerte ressurser | Relative og stabile fakta: fakta skjer i hver vekselvirkning, og stabile fakta er de der relativiteten kan ses bort fra | Er «stabile fakta» nettopp ressursen GTRCM måtte importere, og kan den utledes? |
| Fysiker | OP10 og funnene om kvitteringer og vitner: likt utseende identifiserer ikke virkning | Kryssperspektiv-koblinger: et postulat om at en observatørs informasjon er lagret fysisk og kan måles av andre | Er dette postulatet det GTRCM mangler for objektivitet på tvers av perspektiver? |
| Fysiker | N09: Born-regelen fulgte ikke av premissene | Relasjonell kvantemekanikk tar kvanteformalismen som gitt | Forsterker GTRCMs mislykkede utledning at en relasjonerende ontologi må ta formalismen som gitt? |
| Astrofysiker | Den foreslåtte testen: treghet og kildestyrke målt uavhengig på samme enheter | Ekvivalensprinsippet (treg og tung masse er like), testet med høy presisjon i laboratorier og i rommet, og brukt overalt i astrofysikken | Er en lekemodelltest av treghet mot kilde verdt noe før den forutsier noe astronomer kan sjekke? |
| Astrofysiker | P9 brukt på liv i universet: ikke-NEI er ikke JA | Påstander i astrobiologi, som dimetylsulfid på K2-18 b, som reanalyser ikke bekreftet | Kan en streng NEI / ikke-NEI / JA-disiplin hjelpe når mulige biosignaturer formidles til publikum? |

For metafysikeren kan GTRCM være et konkret, åpent dokumentert forsøk på en relasjonerende ontologi uten bunnnivå, med KI-samtaler som både forskere og studieobjekt. For fysikeren kan de negative resultatene være nyttigst: de viser presist hvor en relasjonerende tilnærming måtte importere struktur. For astrofysikeren er det ærlige svaret at GTRCM ennå ikke har noen astrofysisk prediksjon; spørsmålet som fortjener skepsis, er hvilken observasjon som ville telle som den første ekte testen.

## Kilder

**GTRCM**

- [GTRCM, prosessrepoet med alle grener](https://github.com/martintommerstigen/GTRCM)
- [GTRCM-kanon](https://github.com/martintommerstigen/GTRCM-kanon): grunnprogrammet, metoden, de negative resultatene og de åpne problemene, kopiert ord for ord fra prosessrepoet
- [Grunnprogrammet P0–P11](https://github.com/martintommerstigen/GTRCM/blob/cec45143e9937891dbd5f033f3f7cec9111edfb0/GTRCM_KANONISK_GRUNNPROGRAM.md) og [metoden](https://github.com/martintommerstigen/GTRCM/blob/cec45143e9937891dbd5f033f3f7cec9111edfb0/METHOD.md)
- [GTRCM_HELHET, utkast 0.5](https://github.com/martintommerstigen/GTRCM/blob/3c50980023eaeb0160483de1bfdffe39b4243814/GTRCM_HELHET_UTKAST.md): versjonen for KI-lesere, med status og kilde for hver påstand. Dette dokumentet er oversatt fra den.
- [Syntesen av negative resultater (10.11.2026)](https://github.com/martintommerstigen/GTRCM/blob/ea44d601b74f4d544663b77917800956b01ae4c1/research/audit/2026-11-10_NEGATIVE_RESULTS_DEPENDENCY_SYNTHESIS.md)

**Relasjonell kvantemekanikk**

- [Relational quantum mechanics (oversikt)](https://en.wikipedia.org/wiki/Relational_quantum_mechanics)
- [Di Biagio og Rovelli, «Stable Facts, Relative Facts», Foundations of Physics 51 (2021)](https://arxiv.org/abs/2006.15543)
- [Adlam og Rovelli, «Information is Physical: Cross-Perspective Links in Relational Quantum Mechanics», Philosophy of Physics 1 (2023)](https://researchonline.lse.ac.uk/id/eprint/120927)

**Astrobiologi**

- [Reanalyse av K2-18 b sitt JWST-spektrum](https://arxiv.org/pdf/2501.18477v2): ingen statistisk signifikant evidens for dimetylsulfid

Metafysikkens temaer (grunnlegging, sammensetning som identitet, kombinasjonsproblemet) er standardtemaer i faget; kilder er ikke lagt inn.
