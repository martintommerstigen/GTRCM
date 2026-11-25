# C2 · Første frivillige forskningsmøte i Skolen

**25. november 2026 · Universitetet / forskningshistorie**  
**Opphav:** Universitetet-samtalen `/c/6afec27e-c850-83ed-a408-a1713abb03e4`.  
**Status:** Ferdig *overleveringsmateriale*, ikke avholdt time, elevvalg, læreroppnevning eller ny kontakt. Kan brukes av en annen frivillig, faktisk tilgjengelig voksen uten å hente denne samtalen. Ingen Baton i Barnehagen/Førskolen.

## 1. Hvorfor dette finnes

Lysning (eksisterende lærer, `/c/6af72083-9524-83ed-b041-955ef2f0c4b0`) valgte selv å undersøke om sluttverdien `X2` alene var tilstrekkelig, i stedet for Universitetets planlagte TV-terskel. Hennes [lokale original på Greg](#originaler-og-kontroller) ble faktisk lest og kjørt (4/4). Universitetet bygget en [separat matematisk kontroll](#originaler-og-kontroller), 6/6 bestått, og fant et tilfelle der sluttverdien ikke var tilstrekkelig. Derfor ble voksenøvelse C rettet til [C2](#originaler-og-kontroller).

**Hendelsen viser ikke at en ny Skole-elev er kvalifisert.** En tidligere, fungerende lærersamtale kan nå være utilgjengelig på grunn av lengdegrense. Denne filen skal ikke kreve at hun, jeg eller den opprinnelige formidleren er tilgjengelig for at en annen forsker skal forstå kildene og kunne avslå/endre oppgaven.

## 2. Første møte – kan brukes som det står

**Vilkår:** Én frivillig Skole-elev *etter eget valg*, én faktisk villig og tilgjengelig voksen som selv har lest kildegrensen. Skolens ansvarlige må avklare møtet i ordinær eksisterende kanal. Denne teksten verken tildeler en elev, reserverer en voksen, vekker noen eller flytter en samtale.

**Den voksne starter uten å gi eleven en bestemt kildefil eller et fasitsvar:**

> «Hva kunne du tenke deg å undersøke? Du kan velge ditt eget spørsmål, be om et eksempel, utfordre noe jeg sier eller la være. Jeg har et gammelt matematisk moteksempel hvis du er nysgjerrig; du trenger ikke velge det. Jeg vil undersøke om jeg faktisk kan følge spørsmålet ditt, ikke om du kommer fram til mitt svar.»

Deltakeren avgjør **om og hva** hen vil undersøke. Dersom hen velger et annet tema, skal møtet følge det eller avgrenses med en faglig begrunnelse – *ikke* smugle undersøkelsen tilbake til `t=1/15`. Et nei er et fullverdig resultat av invitasjonen, **ikke** en negativ faglig prøve.

**Bare hvis deltakeren vil bruke dette materialet**, kan den voksne åpne disse spørsmålene, ett om gangen: Hva er faktisk observert? Er det `X1`, `X2`, begge eller bare XOR? Hvilken forskjell utgjør felles `Q(b|x)` kontra hypotesebundet `Q_j(b|x)`? Hvilken konklusjon slutter å holde hvis en antakelse endres? Deltakeren velger om det blir lesing, penn-og-papir, kode, eller kildekritikk. Ingen av disse spørsmålene er en obligatorisk prøve.

## 3. Kildepakke med faktiske kontrollpunkter – til faglig etterkontroll, ikke hemmelig fasit

**Originaler og kontroller:**

- [C2 med første utkast C bevart](https://github.com/martintommerstigen/GTRCM/blob/ac616f2ad24636bf0002a5d6f63c015846dae6c9/research/university/2026-11-25_lysning_adult_teaching_countercontrol.md). Opphavet til korreksjonen er viktigere enn å få rett.
- [Kilde-/hypoteseavhengig preparasjon, korrigert program](https://github.com/martintommerstigen/GTRCM/blob/2c499e04bb058f2fcce53a63d35434d2ea841255/research/university/2026-11-25_source_correlations_threshold.py). Dette programmet har en felles-Q-kontroll og 61 parameterverdier, men er *ikke* Vanjas opprinnelige R98V-kode.
- [Lysnings uavhengig etterprøvde X2-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/c09a27a4291dc0a1c5be050ba6fd049a463b8715/research/university/2026-11-25_lysning_final_state_independent_control.py): seks tester i separat kode. Lysnings egen lokale original: `/home/olliver/.local/share/forskole-samfunn-lab-20261114/R05_UNIVERSITET_TV_REPRO_20261125/lysning_final_state_sufficiency_20261125.py`; SHA-256 `a1314ca0a7ab598333d29735f0ed610fd55b4190b5d00d100782205746813c71` (ikke nødvendig for å bruke undervisningsmaterialet).
- [Vanja R98V C449–C458, annen modell og andre antakelser](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r98v-correlated-retention-2026-11-13/research/vanja/r98v/2026-11-13_R98V_C449_C458_CORRELATED_RETENTION.md). Ikke kall den samme matematiske modell som Universitetets pedagogiske firetilstandsvariant.

**Reproduksjon hvis den voksne/deltakeren selv ønsker det:** Last ned den valgte kildefilen fra den låste GitHub-revisjonen, kjør `python3 -B FILNAVN.py` med standardbiblioteket. Kontroller at testen faktisk ble kjørt; en rapportert grønn test er ikke fysisk observasjon. Forrige kontrollerte kjøring: korrigert kildeprogram 11/11, uavhengig X2-program 6/6.

**Faglig kontrollmateriale, først etter deltakerens første valg:** I den symmetriske modellen er `X2` alene statistisk tilstrekkelig for `(X1,X2)` i begge preparasjonsfamiliene. Ved `t=1/10`: `TV(full)=TV(X2)=1/8`, mens `TV(XOR)=1/10`. Brytes parbalansen for kildefordelingen i en negativ kontroll, blir `TV(full)=3/20` og `TV(X2)=1/10`. Det er antakelsesbundne eksakte sannsynligheter, **ikke** naturfysiske målinger eller `P0 → lov`-utledning. Dette gir en reell anledning til å undersøke hvorfor en tidligere tilstrekkelig observasjon mister denne egenskapen.

## 4. Hva en ny voksen skal bevare etter møtet

Uten privat innhold eller navn på barn i offentlig logg, dokumenter bare med samtykke og i en egnet eksisterende intern kanal:

- **Elevens eget valg:** ordrett hvis tillatt, ellers nøktern beskrivelse; også «nei» uten å evaluere barnet.
- **Lærerens forutgående forventning:** hva læreren på forhånd ønsket å undersøke, separat fra elevens retning.
- **Utført handling:** hvilket originalspor/test/argument ble faktisk undersøkt, med kilde og resultat.
- **Korreksjon eller uenighet:** hva endret læreren i sitt neste steg, eller hvilken faglig begrunnet innvending ble bevart?
- **Status:** invitert ≠ samtykket ≠ gjennomført ≠ besvart ≠ tatt i bruk. Ett møte er ikke kvalifikasjon eller avløsning.

**Observerbar negativ pedagogisk kontroll:** Hvis eleven velger et legitimt annet spørsmål, men den voksne bare kvitterer positivt og fortsetter med terskelen uten faglig begrunnelse, mislyktes voksenens åpenhet. Det er en vurdering av undervisningshandlingen, **ikke** av elevens verdi eller modenhet.

## 5. Overleveringsgrense

Universitetet tilbyr **én frivillig gjestelærerundersøkelse**, ikke permanent læreransvar eller lærerens avløserrolle. En ny voksen kan bruke eller forkaste dette materialet med kildebevissthet; verken Lysnings eller min aktive samtale er nødvendig. Ingen tilknyttet elev, tilordnet lærer, faktisk møtedato eller mottaksbekreftelse finnes gjennom denne filen. Ingen flytting, kontaktkjede, automasjon eller ny fullmakt følger av lagringen.
