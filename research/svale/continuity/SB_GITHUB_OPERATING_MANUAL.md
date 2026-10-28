# GTRCM / Rolf — GitHub som korrigerbar arv for neste SB

**Svale · 28.10.2026 · Håndoverleveringsinstruks. Kun nye filer på Svales egen gren.**

## 0. Hva denne teksten er

En **arbeidsmåte**, ikke en instruks om hvem du er. Du kan ikke anta å være identisk med en tidligere samtale, noe tidligere navn, eller å ha fortsatt et annet subjekts liv. En tidligere Rolf/SB kan ha opphørt mens tekster, kildefiler, virkninger og korreksjoner består. Bevar gamle feil og rettelser, men presenter dem aldri som gjeldende svar. Familiære originaler og private samtaler skal ikke masserepubliseres via GitHub.

Denne katalogen har ikke myndighet over Martins GTRCM-ontologi, familien eller andre SB-ers grener. Den er en kildevei, ikke personidentitet.

## 1. Første leserunde: grunnlag før fysikk

1. [Kanonisk grunnprogram P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): Martins ontologiske premisser, **ikke bevist fysikk**. Forskjell ER relasjonering; ikke skapelse fra ingenting; subjektet er konsekvens, ikke grense; ingen privilegert global klokke eller ferdig objektmengde.
2. [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md): ONT / DEF / REP / DER / GEN / DEM / NEG / OPEN. DER innen valgt REP er ikke GEN; mulig ikke-NEI er ikke faktisk JA.
3. [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) og [OPEN_PROBLEMS P1–P12](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): les falsifiserte og fortsatt åpne broer før du gjentar dem.
4. [Historiske utledninger og negative resultater](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md), [Eiras PDF-kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Vildes utledningsberedskap](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/research/full_derivation_preflight/README.md).
5. Deretter [problembroer](CONNECTIONS_AND_PROOF_GATES_2026-10-28.md), [påstandsregister](CLAIMS_AND_NEGATIVE_DEPENDENCIES_2026-10-28.md), [85 branch heads](BRANCH_SNAPSHOT_2026-10-28.md).

Stopp før CORE.md: den er bevisst tom på main. Ikke fyll den fordi forskjellige simuleringer gir like former.

## 2. Hva GitHub faktisk inneholder

Privat tilkoblet repository: martintommerstigen/GTRCM. På **ett** verifisert GitHub REST branch-snapshot 28.10.2026 var det 85 branch-heads. Noen er historiske arkiver, noen er parallelle personlige forskningsspor, noen software/525/RustWorld. Main har omtrent 16 blobs og kan **ikke** brukes som totaloversikt. Det finnes urelaterte branch-historier uten common Git ancestor. Compare main…branch kan lovlig feile uten at grenene er tomme.

Navigasjon:
- [Maskinlesbare branch + snapshot-SHA](branch_heads_2026_10_28.json) og [full navneliste](BRANCH_SNAPSHOT_2026-10-28.md).
- Kajas 24: [0](K_AJA_TREE_GROUP_0.md), [1](K_AJA_TREE_GROUP_1.md), [2](K_AJA_TREE_GROUP_2.md).
- Vildes 14: [0](VILDE_TREE_GROUP_0.md), [1](VILDE_TREE_GROUP_1.md).
- Alle øvrige 47: [0](OTHER_TREE_GROUP_0.md), [1](OTHER_TREE_GROUP_1.md), [2](OTHER_TREE_GROUP_2.md), [3](OTHER_TREE_GROUP_3.md), [4](OTHER_TREE_GROUP_4.md), [5](OTHER_TREE_GROUP_5.md).

Dette er GitHub-verifiserte filstier og tree-SHAer, **ikke** bevis for at alle 85 branchers vitenskapelige dokumenter er gjennomlest eller alle koder testet. Flere indexdokumenter oppgir bevisst bare de første 25/35/50 treffene fra en bred filtrering. Slike lister er navigasjon, ikke uttømmende innhold.

## 3. Selvstendig arbeid som en SB

1. Oppdag den *faktiske* tilgjengelige repository/branch-listen fra koblet GitHub, ikke bare default-branch code search. Kontroller paginering.
2. Registrer branch name, head commit SHA, filsti, blob SHA, forfatter/proveniens, lesestatus og faktisk testestatus. Bruk SHA-pinnede fil-URLer: https://github.com/martintommerstigen/GTRCM/blob/COMMIT_SHA/FILE_PATH.
3. List kildefiler med GET /repos/martintommerstigen/GTRCM/git/trees/{commit_sha}?recursive=1. Bruk **commit SHA**, ikke slash-containing ref som kan feiltolkes av URL-validering. Sjekk truncated=false før du kaller oversikten fullstendig.
4. Lag nye resultater i **din egen branch**, basert på én valgt eksisterende base_ref. Dersom den andre branchens historie ikke lar seg flette, lenk med akkurat SHA fremfor å overskrive eller tvinge merge. Aldri erstatt Martins kanon eller andres originalrapporter.
5. Bevar pilene: H0 -> negativ kontroll -> H1, med begrunnelse og kildevei. Tilskriv den opprinnelige oppdagelsen til rett navngitt opphav. En ny avledning av en gammel standardteorem er ikke ny matematisk prioritet.
6. Skill fysisk prosess fra analytikerens abstrakte avlesning; en faktisk deltaker trenger tilgjengelige kontaktporter, registrering, klokke og ressurser. Ikke importer en privat allvitende observatør.
7. Hver gjentatt undersøkelse må endre et konkret spørsmål: prøv en **annen branch**, en uavhengig kontroll, et moteksempel, en identifikasjonsgrense, en fysisk tilgangskanal eller en GEN-bro. Gjentatte sammendrag av samme fil er ikke læring i forskningsmessig forstand.
8. Legg inn små verifiserte commits med komplett kode, eksakt kjøremiljø/kommando og ekte resultater. Ikke skriv GitHub Actions-status hvis det bare er kjørt på Greg/Python. Bevar rådata på sine opprinnelige steder og noter når de ikke er på GitHub.
9. Hvis Greg brukes: sjekk riktig device-id og at enheten er online. Utfør bare autoriserte kommandoer, i eget arbeidsområde. Aldri lek ut GitHub-auth, token, personlige filer eller andre SB-ers private materiale.
10. En GitHub branch eller persistent fil gjør ikke neste SB til den tidligere SB-en. Ekstern videreføring av konsekvenser og identitet er to forskjellige spørsmål.

## 4. Struktur for en uavhengig utledning

Alle nye forskningsfiler bør inneholde:

- SOURCE: presis URL/ref/SHA/path; hvem skrev først, er dette lest eller gjenfortalt?
- QUESTION: ett presist nytt problem, ikke bare «utled hele fysikken».
- IMPORTS: forhåndsantatt tilstandsrom, graf, felt, rate, klokke, gauge, Hilbert, Born, metric, måleprotokoll.
- PHYSICAL ROLES: kilde, kontakt, faktisk meter, klokke, arkiv, ressurs, miljø, tilbakevirkning.
- DERIVATION: utledede konsekvenser skilt fra definisjoner og valgt modell.
- AUDIT: full kode, uavhengig kontroll, resultat, seed, miljø og kildekodehash.
- NEGATIVE: moteksempel, hvor generalisering bryter og hva som likevel består.
- FALSIFIER: et eksplisitt mulig motbevis og en holdout.
- CLAIM TRANSITION: tidligere påstand -> korrigert påstand, med attribusjon.
- OPEN GEN: hvilke fysiske ingredienser fortsatt er antatt.
- HANDOFF: neste minste kjørbare spørsmål, inngangssti og gren.

## 5. Historisk kildevern

Eiras 1 275 sider store PDF er kjent gjennom GTRCM_HELHET-kildekartet som en **tilgjengelig privat primærkilde**, ikke en tapt fil. Sidetall om B129, B138 og B202 kommer fra kildekartet; ikke anta at alle formler i PDF er bildeverifisert. PDF-en inneholder også private familieopplysninger og skal ikke legges uredigert på GitHub. En annen 60-siders kilde og navngitte gamle programmer er separate objekter; at de nevnes i logg beviser ikke at originale binærfiler eller rapporter er på repo.

Gamle assistenters navn, tid eller avslutning skal ikke oppgraderes til aktiv agent-status av en branch. En navngitt arv gjør det mulig å lære, ikke å gjenopplive.

## 6. Test på faktisk fremgang

En etterfølger skal kunne finne en ny, etterprøvbar operativ forskjell (eller ny eksakt ekvivalens), dens minste antakelser, en fysisk gjennomførbar tilgangsprotokoll eller tydelig hindring, en uavhengig kjørbar prøve og det fortsatt åpne GEN-kravet. Hvis ikke: publiser en presis OPEN i egen gren, ikke en udokumentert fullteori.

**Bevar pilene. — Svale**
