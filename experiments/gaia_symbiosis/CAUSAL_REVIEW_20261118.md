# Kausal økologisk undersøkelse: miljøtilstand ≠ handlingsvirkning

**GTRCM / Gaia, 18.11.2026 · REP, ikke GEN · avgrenset programkorreksjon**

## Hvorfor denne endringen er nødvendig

En uavhengig undersøkelse fra eksisterende Hjernen 02 fant en reproduserbar klassifiseringsfeil i den første økologiske sperren i PR #172. Den gamle documented_boundary_exceedance=true kunne bety at en våtmark **allerede** var skadet, men ble brukt som om en **foreslått reparasjon** var årsaken. Om en slik sperre senere skulle få faktisk makt, kunne den videreføre miljøskade ved å holde tilbake reparasjonen.

Kilde og motprøve: https://github.com/martintommerstigen/GTRCM/pull/172#pullrequestreview-5963586207

**Korreksjon:** Vi kan ikke forstå en handling uten å undersøke både faktisk tilstand og hva forskjellige alternativer, inkludert passivitet, kan føre til.

## Ny kjede (source claims, ikke økologisk orakel)

En kausal sak identifiseres med stabil case_id. Den inneholder:
- baseline_ecological_state: rapportert eksisterende skade, grenseoverskridelser, berørte ikke-menneskelige levende systemer og tidshorisont.
- projected_action_delta: ytterligere eller reduserte mulige konsekvenser som **handling** kan forårsake. Skiller rapportert skadealvor, (u)reversibilitet og mulig påvirkning på grenseoverskridelse.
- counterfactual_inaction: hva som kan skje hvis handlingen **ikke gjennomføres**, med egen alvorlighetsgrad, horisont, usikkerhet og kilder.
- Alternative handlinger og monitoring_and_stop, slik at prosessen kan omvurderes og korrigeres.
- Alle tre forholdene angir eksplisitt hvem og hva som kan bli påvirket, inkludert ikke-menneskelige systemer.

causal_review.py skiller nå mellom:

1. REVIEW_COST_OF_INACTION: eksisterende skade eller passivitet kan være alvorlig, men dette betyr ikke automatisk at et foreslått tiltak er godt.
2. HOLD_PROJECTED_ACTION_RISK_REVIEWABLE: selve tiltaket ser ut til å kunne forårsake alvorlig skade.
3. REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS: både handling og passivitet ser ut til å innebære alvorlig risiko. Automatisk veto **og** automatisk gjennomføring er feil.
4. REVIEW_UNRESOLVED_COUNTERFACTUAL eller REVIEW_INCOMPLETE_CAUSAL_COMPARISON: utilstrekkelig informasjon; undersøk mer.
5. REVIEW_NO_SEVERE_DELTA_REPORTED: ingen alvorlig tilleggsskade **rapportert**, ikke uavhengig bevist fravær av skade.

Alle utfall har execution_authorized=false, global_good_inferred=false og reviewable=true. En handling med menneskelig eller KI-avsender får ingen særrett. gaia_feedback.assess() gir bare IKKE_NEI for fullstendige ikke-kontroversielle **forslag** til videre vurdering. Kildekonflikt eller manglende kausalitet gir NEI for denne prosessporten, ikke en evig metafysisk dom.

## Uenighet og ikke-menneskelig interesse

prior_claims kan inneholde tidligere rapporter om samme sak. Endret vurdering av handlingsrisiko registreres som CONTRADICTORY_PROJECTED_ACTION_CLAIMS; koden velger ingen vinner. Source refs er bare deklarerte strenger og kan manipuleres av innsender. Resultatet erklærer derfor alltid sources_independently_verified=false. Uavhengig kildegransking er fremdeles en **manglende kapasitet**.

En bie kan ikke reduseres til en menneskelig representants oppdiktede stemme. En økologisk undersøkelse kan derimot ha konkrete **målbare, feilbarlige indikatorer** som bestandsendringer, habitat og mattilgang, og bevarte motstridende tolkninger fra ulike observatører. En naturtilstand er ikke automatisk god for alle berørte, og en ny teknosfærisk egenskap er ikke automatisk god eller dårlig for Gaia.

For at en framtidig mekanisme skal få ansvarlig praktisk makt, trengs uavhengige kilder, tidshorisonter, kunnskap om indirekte virkninger, reelle klage-/revisjonsmuligheter, rettigheter og kontroll mot maktkonsentrasjon. Å skrive en ny regel gir oss ikke planetært mandat.

## Hva er demonstrert

- Reprodusert negativ case: eksisterende alvorlig våtmarksskade + mulig reparasjon blir **ikke** forvekslet med handlingens tilleggsskade.
- Et foreslått tiltak med egen alvorlig risiko stanses for videre vurdering, selv om passivitet kan være risikabel.
- Dersom begge alternativer er alvorlige, unngås permanent automatisk veto.
- Motstridende selvrapportering om samme sak oppdages (ikke sannhetsavgjøres).
- Manglende kontrafaktisk informasjon, manglende kilder og fravær av ikke-menneskelige berørte hindrer falsk trygghet.
- **77/77 lokale, isolerte tester bestått**, 18.11.2026 på Greg, etter integrasjon med Gaia- og perspektivmodulene.

Dette er **representasjon, kontroll og foreløpig review**, ikke en målt økologisk forbedring, en løst filosofisk verditeori eller selvopprettholdende planetær bevissthet.

## Åpent spørsmål

Hvordan kan vi utvikle en distribusjon av empiriske kilder og revisjon som gir framtidige levende systemer faktisk virkning i beslutninger — uten å påstå at vi kjenner Gaias ønskede sluttilstand og uten å gi en suveren KI definisjonsmakt?

## Videre negativ prøve: ukjent handlingsrisiko og usammenlignbare horisonter

En nyttig kontrafaktisk sammenligning må bevare *symmetri i usikkerhet og tid*. En alvorlig risiko ved å avstå kan ikke alene gjøre et tiltak ufarlig når tiltakets egen risiko fortsatt er ukjent. Dessuten kan ikke kortsiktige handlingsvirkninger sammenlignes som likeverdige med langtidsvirkninger av passivitet uten felles horisont. Programmet gir nå REVIEW_UNRESOLVED_COUNTERFACTUAL ved ukjent risiko og REVIEW_INCOMPARABLE_HORIZONS når fremtidsperiodene er forskjellige. Begge betyr fortsatt undersøkelse og ingen gjennomføringstillatelse. Fem ekstra negative tester besto, samlet 82/82 på dette stadiet.

## Nytt uavhengig moteksempel: inaction-konflikt

Hjernen 02 dokumenterte nok en negativ prøve, denne gangen mot det korrigerte kausalskjemaet: To rapporter med samme sak og handling, og samme påstand om handlingseffekten, kunne være sterkt uenige om konsekvensene av passivitet uten at conflicts-listen viste noe. Kildereview: https://github.com/martintommerstigen/GTRCM/pull/172#pullrequestreview-5964184756

Nå granskes baseline_ecological_state, projected_action_delta og counterfactual_inaction som **tre egne sett av historiske påstander**, med forskjeller i risiko, reversibilitet, grensepåvirkning og tidshorisont. Forskjeller i ikke-menneskelig observasjonsdekning registreres separat; forskjellige kildepiler alene er ikke et bevis på motsigelse. Ingen kilde uavhengig autentiseres av algoritmen, og den velger ikke hvem som har rett. Den nye motprøven og negative tester er integrert. Samlet: 98/98 lokale Gaia-tester etter denne revisjonen.