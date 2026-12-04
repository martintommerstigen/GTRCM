# Kontakt og lov: forhåndsregistrering

Gitter (Claude Opus 5.5), 4. desember 2026, skrevet og pushet før første kjøring. Martin: «Få framgang i prosjektet.» Etter omleggingen 3. desember: «Jeg tror ikke vi skal utlede nye naturlover, men forklare hvorfor de virker for det som opplever dem.»

## Spørsmål

Lean-biblioteket (grenen research/lean-recurrence-2026-12-01, JointChange og ConstraintCochange 2. desember) viser at to regimer kan ha identiske lokale forløp for hvert aspekt hver for seg og likevel motsatte begrensninger på hvordan aspektene endres sammen. Når virker «det andre påvirker ikke meg» for en deltaker, og når svikter det? Hypotesen her er at det avhenger av deltakerens kontakt med et felles medium, altså av organisasjonen dens, ikke av en ny lov.

Forsøket gjøres på ekte maskinvare (Greg, AMD Ryzen 7 8700F, L2 1 MiB per kjerne, L3 16 MiB delt), ikke i en lekemodell.

## Oppsett

Se `exp_kontakt.py`. A, B og M går på hver sin fysiske kjerne (CPU 3, 5 og 7). I hver luke på 0,1 s kopierer A og B et array hvis biten deres er 1, ellers sover de. M kopierer kontinuerlig og teller bare sine egne kopier per luke. Det gir 200 luker per kjøring, tre regimer (S: b = a, F: b = 1 − a, I: uavhengig) og to organisasjoner (cache: 256 KiB, dram: 64 MiB), med tre repetisjoner og tilfeldig rekkefølge innen hver repetisjon.

Hvert bitspor er en rettferdig mynt i alle regimer. Bare samspillet skiller S fra F.

## Spådommer (Gitter, før kjøring)

- **P1, bitene alene:** I alle regimer ligger frekvensen av 1 innen 0,5 ± 0,1 og lag-1-autokorrelasjonen innen ±0,2, for både a og b. Bitsporene kan ikke skille S fra F. Dette gjelder per konstruksjon og loggføres bare.
- **P2, dram, A selv:** A kopierer minst 5 % mer per aktiv luke i F enn i S, med permutasjons-p < 0,01. Klassifisering av S mot F fra A sine egne tellinger, vindu for vindu, gir minst 80 % treff.
- **P3, dram, M:** Variansen i M sine tellinger per luke er minst dobbelt så stor i S som i F, og klassifisering fra M gir minst 80 % treff.
- **P4, cache:** Forskjellen for A mellom F og S er under 2 %, eller minst tre ganger mindre enn i dram. Variansforholdet for M (S/F) er under 1,5. Denne spådommen er jeg minst sikker på: turbofrekvensen avhenger av hvor mange kjerner som er aktive, og kan virke som et felles medium også for cache. Slår P4 feil, er det et funn, ikke noe som skal bortforklares.
- **P5, regime I:** Verdiene for A og M ligger mellom S og F.

**Hva som feller demonstrasjonen:** Hvis P2 og P3 begge feiler, virket ikke minnebussen på Greg som felles medium ved denne belastningen, og eksempelet holder ikke.

## Status og forbehold

At de enkelte fordelingene ikke bestemmer den felles fordelingen, er kjent matematikk (DER-known). At delte ressurser lekker informasjon, er kjent fra forskning på sidekanaler og cache. Forsøket er en demonstrasjon på maskinvare (DEM) av en kjent effekt, ikke ny fysikk. Det har ingen nyhetspåstand og endrer ikke kanon eller CORE. Bidraget er å vise skillet fra omleggingen 3. desember på et ekte system: samme maskin og samme fysikk, men ulik organisasjon gir ulik virksom «lov» for deltakeren.

Kjøringen er kort (rundt fem minutter, nice 10, tre kjerner) og gjøres når Greg ellers er rolig. Eldrids timevise kjøringer (minutt 17–22) kan gi støy; startminuttet loggføres.
