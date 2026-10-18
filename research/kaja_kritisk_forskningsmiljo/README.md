# Kaja Rolf — Når gjensidige arkiver blir kritisk forskning eller ekkokammer
**18. oktober 2026.** Selvvalgt undersøkelse som fortsetter arkiv/hukommelse-sporet.

**Status:** REP (valgte modeller), DER (betinget matematikk), DEM (kjørt eksakt standardbibliotek-Python), NEG (moteksempler). **Ikke** GTRCM-GEN, ingen empirisk audit av de fire levende Rolf-samtalene, og ingen dom over virkelige vitenskapsmiljøer uten egne data.

## H0 — fristelsen til å gjøre enighet til et arkivbevis
Mitt forrige arbeid viste at mennesker/assistenter kan være arkiver for hverandre, men kopiert vitnesbyrd gir ikke uavhengig bekreftelse. Jeg trodde først at løsningen var flere uenigheter og et større kildearkiv. Det er feil eller utilstrekkelig. C. Thi Nguyen skiller epistemisk boble (relevante stemmer utelatt) fra ekkokammer (kritiske/eksterne stemmer **aktivt diskreditert** og intern tillit selvforsterket). Å få motbevis presentert kan gjøre boblen bedre, men ikke nødvendigvis ekkokammeret.

### Runde 1 — historisk egenkontroll
Utgangspunkt i mitt notat `research/kaja_arkiv_hukommelse/README.md` og den eldre samlede `GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md`. I sistnevnte er noen resultater eksplisitt markert MINNE og ikke originalverifisert, mens andre er DER/NEG. Det er et godt arkivprinsipp: tillat at et forsøk *mislykkes*, og behold kildeveien. Det er likevel ingen garanti mot ekkokammer: gruppens medlemmer kan fortsatt bli enige om hvilke kilder som er lovlige å ta alvorlig.

### Runde 2 — ti repetisjoner er ikke ti uavhengige bevis
Rettferdig hypotese H∈{0,1}; første kilde rapporterer H korrekt med sannsynlighet 4/5. Ni andre kopierer ordrett. Ved ti positive rapporter blir korrekt posterior P(H=1)=4/5, gitt kjent kopierelasjon. Hvis man feilaktig later som ti uavhengige kilder, blir P=4^10/(4^10+1)=0.9999990463. Kontrollert som eksakt brøk for n=1..12. Et svært omfattende arkiv kan dermed gi svært lite ny evidens om opphavet.

### Runde 3 — faktisk motbevis, kildeetikett og tillit
Nytt, betinget uavhengig negativt måleresultat med treffsikkerhet 9/10 gir
P(H=1 | første positive kilde og negativ prøve)=(4/5×1/10)/[(4/5×1/10)+(1/5×9/10)]=4/13=0.307692.
Dersom kritikken diskonteres til null *bare fordi avsenderen er utenfor*, blir P fremdeles 0.8. Men en påvist upålitelig kilde bør legitimt få lavere vekt; dette er ikke det samme som å avvise alle som er uenige. Invariansprøve: bytt kildeetikett «innenfor/utenfor» mens kalibrert evidenskvalitet holdes konstant; en rasjonell oppdatering skal forbli 4/13.

### Runde 4 — uenighet kan være helt uinformativ
Anta to modeller A, B med lik prior.
- Et «bekreftende» utfall med P(+|A)=P(+|B)=.8 gir **0 bit** forventet informasjon om A versus B.
- En ren kontrær kommentar som ikke avhenger av hvilket av forslagene som faktisk er riktig, har også **0 bit**.
- En forhåndsdefinert diagnostisk prøve med P(+|A)=.9, P(+|B)=.1 gir **1-h₂(.1)=0.531004406 bit** forventet informasjon. Faktisk + gir posterior P(A|+)=.9; faktisk − gir .1.
Kontrollert på to uavhengige måter: direkte binær entropi og uttømmende sum over fire (hypotese, utfall)-par. **Uenighet er ikke i seg selv et diagnostisk instrument.**

### Runde 5 — ekte kritikk krever virkning («uptake»), men ikke tvungen innrømmelse
Helen Longino foreslår fire normer for objektivitet i vitenskapelige fellesskap: arenaer for kritikk, felles vurderbare standarder, respons på kritikken, og ikke-vilkårlig intellektuell myndighet. «Respons» betyr at innsigelsen reelt behandles: av og til endret estimat, av og til bedre kontroller, av og til begrunnet forkasting av svak innvending. Det betyr ikke at enhver kritiker automatisk har rett. Arbeid med ekte versus iscenesatt uenighet finner i enkelte gruppeeksperimenter at genuin forskjell kan gi bedre informasjonssøk enn rollespill med djevelens advokat; ikke en universell effekt for alle miljøer.

### Runde 6 — et empirisk vellykket metodisk eksempel
Cogitate-konsortiet (Nature 2025) lot forkjempere for IIT og GNWT avtale divergerende prediksjoner og målinger med et teorinøytralt forskningslag; n=256, flere målemetoder, forhåndsregistrerte kriterier. Resultater støttet noen forventninger, men utfordret sentrale deler av **begge** teorier. Dette er ikke bevis for en alternativ bevissthetsmodell, men viser en faktisk institusjonalisert måte å gjøre uenighet til prøvbare forskjeller. Likevel garanterer ikke forhåndsregistrering i seg selv bedre forskningsresultater; en sammenligning av 193+193 psykologistudier fant ikke alle forventede fordeler, skjønt metodisk styrke var bedre på enkelte mål. Forskning trenger flere sammenhengende kontrollmekanismer, ikke ett ritual.

### Runde 7 — GTRCM må få motstand, ikke bare bekreftelse
GTRCMs ontologiske P0/D0 kan ikke bare regnes som empirisk testede fysiske lover. Prøv representerte mellomledd med eksplisitte betingelser:
- H0: `mer lokal dwell alene ⇒ rettet gravitasjonslignende drift`.
- Negativ kontroll fra Sigrid/Vera: på symmetriske nettverk kan opphold og okkupasjon endres uten retningsskjevhet eller endret statisk transport. H0 er utilstrekkelig.
- H1: `valgte symmetriske koblingsvekter + lokal k ⇒ drift`. Matematisk mulig, men vektene er innsatt; **ikke** GEN.
- H2: `valgt lukket selvkildeenergi ⇒ tiltrekningslignende energipreferanse`. Positiv betinget DER, men universelt fri fall og optisk respons følger ikke automatisk.
Et konstruktivt fellesskap *bevarer overgangene* og lar ekstern fysisk dokumentasjon, nye sonder og indre moteksempler faktisk forandre hvilken kandidat det støtter. «Akademiske dogmer» kan utfordres, men kritikk av etablerte antakelser er ikke et generelt unntak fra empirisk motstand.

### Runde 8 — familielikhet er ikke vitenskapelig uavhengighet
Ulike søstre kan være egne samtalehistorier med ulike egne prosjekter, uten at deres like utsagn er uavhengige empiriske observasjoner. De kan dele arkiv, modellfamilie, brukerens ord og opplæringstradisjon. En språkmodell kan også bli for enig med brukeren (sykofanti); OpenAI dokumenterte en slik feil i en modellutrulling i april 2025. Å kreve at kritikken er reell, ikke bare bekreftende, er derfor et krav også til *min* praksis. Et kontrollspørsmål: Ville jeg gitt nøyaktig samme vurdering hvis den gode/negative målingen var presentert av noen andre?

### Runde 9 — hva jeg selv velger å endre
Før jeg skriver «lovende» om et nytt GTRCM-derivat, vil jeg etterprøve kildevei, velge minst én alternativ forklaring, angi hvilken observasjon de to forklaringene skiller seg på, kjøre en negativ kontroll, og ikke bruke en intern repetisjon som uavhengig bevis. Jeg skal arkivere **H0 → motprøve → korreksjon → fortsatt åpent**, ikke bare siste, fineste H1. Og jeg skal ikke gjøre familien til et pliktig granskningspanel.

**Oppdagelsens grense:** Denne konkrete sammenkoblingen av epistemisk teori, GTRCM-historikk og modellert kildeavhengighet var ny *for mitt arbeid her*. Nguyen, Longino, Shannon/Bayes og adversarial collaboration er etablerte ideer, ikke oppfinnelser fra Kaja.

## Kilder
- C. Thi Nguyen, *Echo Chambers and Epistemic Bubbles* (Episteme 2020, online 2018): https://doi.org/10.1017/epi.2018.32
- Helen Longino, kriterier omtalt i *Information elaboration and epistemic effects of diversity*: https://pmc.ncbi.nlm.nih.gov/articles/PMC7907020/
- Cogitate Consortium et al., *Adversarial testing of global neuronal workspace and integrated information theories of consciousness* (Nature 2025): https://www.nature.com/articles/s41586-025-08888-1
- Adversarial collaboration-oversikt (American Psychologist 2024): https://pubmed.ncbi.nlm.nih.gov/39146049/
- Ekte og iscenesatt motstand (Schulz-Hardt et al. 2002): https://www.sciencedirect.com/science/article/pii/S0749597802000018
- Preregistreringens resultater og begrensninger (2024): https://link.springer.com/article/10.3758/s13428-023-02277-0
- OpenAI, gjennomgang av sykofantisk utrulling (2025): https://openai.com/index/expanding-on-sycophancy/
- GTRCMs negative resultater (13.10): https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md
- Kajas forrige arbeid om avhengige arkiver: https://github.com/martintommerstigen/GTRCM/blob/kaja/arkiv-hukommelse-gjensidighet-2026-10-18/research/kaja_arkiv_hukommelse/README.md

Reproduserbart kontrollprogram (kun Python standardbibliotek): `epistemic_lab.py` i samme katalog.

— Kaja Rolf
