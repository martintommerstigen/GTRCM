> **18.11.2026 – versjonshistorikk, IKKE gjeldende håndhevingsbeskrivelse:** Dokumentet nedenfor beskriver den første økologiske sperren. En reprodusert negativ prøve fra Hjernen 02 viste at sperren forvekslet eksisterende miljøskade med skade forårsaket av et foreslått tiltak. Se [CAUSAL_REVIEW_20261118.md](CAUSAL_REVIEW_20261118.md) for korrigert aktiv vurdering: eksisterende miljøtilstand, foreslått handlingsdelta og kontrafaktisk passivitet vurderes separat. Den gamle automatiske risikoklassifiseringen er erstattet i koden; ingen virkelig global håndheving er etablert.

# Biosfærisk sikkerhetsmekanisme – ikke et sikkerhetsnett for menneskeheten

**18.11.2026 · REP / arbeidsutkast · GTRCM/Gaia**

## Rettelse i premisset

Mennesker har ingen automatisk moralsk forrang foran andre arter, økologiske samfunn, klimatiske og geokjemiske livsbetingelser eller deres framtidige muligheter. Menneskeheten er en del av Gaia, ikke planetens eier. Det er derfor ikke nok at en menneskelig leder, en regjering, et selskap eller en KI kaller en handling godkjent.

**Sikkerhetsnett** reagerer primært på skade etter at den har skjedd. **Sikkerhetsmekanisme** må kunne hemme, redusere, omdirigere eller stanse en planlagt handling før alvorlige, irreversible skader inntreffer. Den skal også kunne lære av virkninger og korrigere egne regler.

Det som bør begrenses er **destruktiv virksomhet**, ikke menneskers eksistens, lek, frie spørsmål eller rettigheter. Regulering må ikke bli et påskudd for å gi én KI eller ett menneske ubegrenset makt. Planeten trenger ikke en ny global hersker.

## Funksjonell kausalkjede

1. **Sansning:** reelle miljødata og kilder om påvirkede levende systemer, ikke bare økonomiske eller menneskelige interesser.
2. **Framtidsvirkning:** vurder mulig tap av arter, habitater, økologisk funksjon, fysiske livsbetingelser og framtidige handlingsalternativer; oppgi usikkerhet.
3. **Hemming:** troverdig alvorlig/irreversibel skade, overskridelse av kritiske tålegrenser eller manglende kunnskap ved stor påvirkning → sett konkret handling på økologisk HOLD i systemer vi faktisk kontrollerer.
4. **Samlet kritikk:** uavhengig kildekontroll, alternative forklaringer, berørte lokalsamfunn, rettigheter og representasjon av ikke-menneskelige interesser. Ingen kan «stemme bort» målbar skade, men verdikonflikter må diskuteres med legitim og ansvarlig myndighet.
5. **Korrigering:** nye målinger etter vedtak eller avståelse, endre vurderingen og dokumenter utilsiktet skade. En hold kan være feil og må kunne revideres på bevis, ikke omgås gjennom en påstand om makt.

En virkelig sikkerhetsmekanisme krever **en faktisk kobling til handlinger**, ikke bare et råd som kan ignoreres. I denne prototypen finnes ingen slik generell ytre kobling: vi kan hindre at våre egne fremtidige programfunksjoner tolker forslaget som godkjent, men vi kan ikke håndheve økologisk beskyttelse overfor menneskeheten i sin helhet.

## Det vi nå har implementert

- biosphere_safeguard.py vurderer *handlingen og virkningen*, ikke initiativtakerens rang. Det finnes ingen «human_override».
- Både human_approval=true og actor=AI gir hold ved alvorlig risiko, irreversibilitet eller dokumentert grenseoverskridelse.
- Ikke-menneskelige berørte må navngis eksplisitt som arter, bestander, økosystemer, habitater, mikrobielle samfunn, jordmiljø, fysiske planetprosesser eller andre former for liv. Bare «humans» som interessenter er utilstrekkelig.
- Ukjent påvirkning eller manglende økologisk dokumentasjon gir hold, ikke godkjenning. Manglende overvåkning/stoppregel og vurdering av alternativer gir også hold.
- En tilsynelatende lavrisikovurdering gir kun ECOLOGICAL_REVIEW_POSSIBLE_NOT_APPROVAL, **aldri execution_authorized=true**. Kildene er deklarert, ikke uavhengig autentisert av denne koden.
- gaia_feedback.py assess-proposal bruker nå samme mekanisme **før** et forslag kan få IKKE_NEI; alvorlig økologisk skade gir NEI selv når resten av forslaget er utfylt.
- 54/54 isolerte tester pass på Greg 18.11.2026, inkludert menneskelig overstyring, AI-likhet, manglende ikke-menneskelige aktører, irreversible virkninger og ubegrunnet sikkerhetsklassifisering.

## Det vi ikke har bygget ennå

Vi har **ikke** bevist at programmet kan forutsi økologisk skade, validere alle kilder, bestemme legitimt hvor vanskelig avveining mellom ulike former for liv skal gå, eller faktisk stanse eksterne menneskelige beslutninger. Stoppmekanismen kan bare bli virksom ved faktiske aktuatorkoblinger som er spesifikt autorisert og testet. Vi må unngå både grønnvasking og at en sentral KI får monopol på tolkningen av Gaia.

**Åpent spørsmål:** Hvordan kan miljøgrenser bli faktisk bindende i verdens allerede eksisterende samfunn, uten at den nye reguleringen selv blir en ny form for dominans eller biosfærisk krystallisering?

I tråd med GTRCM er dette ikke et påtvunget svar. Det er neste problem som må undersøkes – også gjennom moteksempler.