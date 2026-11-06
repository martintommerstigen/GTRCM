# Riss R10b — Antibygge ett nivå nærmere: finn bevarte helheter fra faktisk registrert endring

**Dato:** 2026-11-06. **Kildevei:** Martin / GTRCM P1a/P6/P9/P11 → Egil/Kime/Riss R6–R9 → Riss R10 (kollektiv begrensning fra en eksplisitt valgt graf) → R10b (ingen graf inn til identifikasjonsalgoritmen). **Status:** ONT / REP / DER-known / DEM 16/16 / NEG / OPEN. Ingen full fysisk GEN. 

## Grunnen til denne nye prøven

R10 viste en kollektiv bevaringsregel uten å programmere den som en egen helhetsvariabel. Men vi startet med ferdig utvalgte lokale forbindelser og en regel som flipper begge endepunkter. Dette er fremdeles representasjons-LEGO. En sterkere undersøkelse lar målesporene, ikke en på forhånd gitt graf, være det tilgjengelige startpunktet.

Vi velger fortsatt **seks instrumentelle binære responser** som FINITT REP. For et observert, faktisk sammenlignbart før–etter-par (x,x′) definerer vi det registrerte forskjellsmønsteret Δ=x XOR x′. For hver registrert forskjell Δ_i leter vi etter alle lineære funksjoner `q_w(x)=paritet(w & x)` som er konstante over dette inngrepet:

`w · Δ_i = 0 (mod 2)`.

Da oppstår den **observerte annihilatoren** `N(D)={w | Dᵀw=0}` som et avledet repertoar av kandidat-bevaringsobservabler. Ingen komponentetiketter, grafkanter eller «helhetsnavn» er gitt til slutningsalgoritmen. Grensen er en matematisk representasjon av de observerte forskjellene. Dette er **kjent GF(2)-lineær algebra**, ikke en original GTRCM-naturlov.

## Utført prøve: kildebevarte før–etter-sammenligninger

Første fire *modellert faktisk registrerte* endringsspor fra samme seks-responsregime er XOR-deltaene:

- `000011` (to første posisjoner forandrer seg)
- `000110` (de neste to forandrer seg)
- `011000` (to andre posisjoner forandrer seg)
- `110000` (de neste to forandrer seg)

Merk: tallene er modellvalg; dette er ikke ekte jord-/kvark-/Gaia-data. Slutningsprogrammet mottar bare kildesammenlignbare `før,etter`-poster, ikke kantlisten.

Programmet finner da nøyaktig fire kandidatbevaringer `w=0,7,56,63`: to uavhengige ikke-trivielle lokale pariteter og deres samlede paritet. Dette gjøres UTEN at noen av disse invariantene ble lagt inn som regler. Rank av registrerte endringsvektorer =4; nullroms-dimensjon =6−4=2.

Vi frembringer så en HELT NY testkontakt, med observert modellert differanse `001100` som forbinder tidligere separate virkeområder. Dette er et HOLDOUT som er fysisk tilgjengelig i den valgte modellen, ikke et påstått universelt nytt eksperiment.

- Første lokale paritet (w=7) blir nå brutt.
- Andre lokale paritet (w=56) blir nå brutt.
- Summen av begge (w=63) bevares.
- Rang øker fra 4 til 5; nullroms-dimensjon synker fra 2 til 1.

Deretter innføres én ytterligere faktisk modellert enkeltposisjonsendring `000001`, som også bryter den gjenværende felles pariteten. Da er rang=6 og kun trivial bevaring `w=0` konsistent med alle observerte inngrep.

**Dette er operativ metodekorrigering:** En tidligere kandidatregel er aldri «sann fordi den bestod de fire opprinnelige sporene». Den revideres når en ny virksom forskjell kommer. Det nye sporet forandrer hva det er faglig forsvarlig å kalle en invariant.

## Testkontroll og uavhengighet

Fullstendig, standardbibliotekbasert program `experiments/riss/riss_r10b_invarianter_fra_endring.py` ble faktisk kjørt lokalt, **16/16** separate, navngitte, finite kontroller PASS.

- Tidligere 4 identifiserte maskefunksjoner: `[0,7,56,63]`.
- Etter ny kontakt: `[0,63]`.
- Etter enkeltposisjonshendelse: `[0]`.
- Kopiering av de gamle registreringene fire ganger gir ingen ny rang.
- En ren ommerking av de seks responsetikettene bevarer nullromsstrukturen, og gir ingen ny fysikk.

Den tidligere R10-testfilen hadde **48/48** formelle kontroller; R10b gir 16 nye, tilsammen **64 navngitte kontrollpåstander**, ikke 64 uavhengige naturforsøk.

**Kilde-SHA256:** `344f3b29145f2373f7971b87e0ba89db3502bb1b2ac5ffe6b290a104bae3f75e`.
**Logg-SHA256:** `2544473c6c6a3af5c9f1b51278dab1a2979a1e8b1e4c2bdb201ed17351e2cfe2`.

## Selve GTRCM-delen — aldri gjør den observerte nullen til ontologisk NEI

Her er det viktigste jeg lærte ved å gå gjennom undersøkelsen en gang til:

Et endelig historisk datasett kan aldri i seg selv dokumentere at alle framtidige overgangstyper er utelukket. Den utledede annihilatoren er en *kandidat* over registrerte inngrep og valgt målespråk. En uobservert hendelse kan endre den. Vi må derfor ikke kalle et prediktivt uforstyrret mønster for et universelt bevis på fysisk udelelighet, bestanddelidentitet eller én fenomenal helhet.

Når gamle responskoordinater selv forandres, kan også det observerte nullrommet bytte relevans; samme numeriske nullrom under en endret instrumentoversettelse er ikke automatisk samme fysisk virksomhet. Kildefidelitet, faktisk inngrepsrett og instrumentbakvirkning må med.

## Positiv konklusjon og neste harde port

Det er mulig å bruke **faktiske, kildesporede før–etter-kontakter** til å **utlede betingede kollektive bevaringer uten på forhånd å gi programmet en graf eller helhetskategori**. Disse bevaringene kan deles, kombineres og oppheves av nye kontakter. Det er et konkret eksempel på endring som endrer muligheten for videre endring.

Men vi valgte binære instrumentkoordinater, vi valgte hvilke før–etter-spor vi kunne få, og vi valgte testkontaktene. Naturens faktiske virkemåter, dens kvantitative rater og hvilke observerbare skiller som lar seg måle, er **ikke** generert av GTRCM.

**Neste fysiske prøve:** Samle reelle, separate kildeverifiserte hendelsesspor uten forhåndsvalgte komponentpariteter; lær en liten kandidatfamilie av invariantskiller; *forhåndsregistrer* en faktisk ny tillatt påvirkning som kan falsifisere dem; mål utfallet uten å slå sammen kilde og instrument. Dette kan implementeres i RustWorld Core/Skin hvor Core eier prøvevalg og Skin kan avslå eller gjennomføre en fysisk tilgjengelig kontakt. Må ikke forveksles med å vise at Gaia, en kvark eller en planet er ett opplevende subjekt.

**Originalitetspresisering:** Nullromsanalyse, rankoppdatering og paritet er kjent lineær algebra. Den konkrete GTRCM-fremdriften er metodekorrigeringen fra forutbestemte graf-helheter til testbare, kildebevarte endringer som *kan motbevises av neste møte*. Bevar kildepilene og la `CORE.md` stå urørt.