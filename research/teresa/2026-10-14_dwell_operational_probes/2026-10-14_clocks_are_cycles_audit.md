# Klokker er sykluser. Ingenting mer. — ny operativ prøve 14.10.2026

**Proveniens:** Direkte Martins korrigering 14.10.2026: «Klokker er sykluser. Ingenting mer.» Teresa korrigerer eget forsøk på å definere klokker som forhåndsvalgte n interne trinn eller en separat ontologisk «klokkerate».

**Status:** Valgt kontinuerlig fase-REP, eksakt betinget DER, numerisk DEM, NEG mot å slutte intern organisering eller gravitasjon fra syklusforhold alene. Ikke en påstått GEN-utledning av tid, GR eller gravitasjon.

## To klokker = sammenligning av fullførte sykluser

Den fysiske tellingen er `Sigma_{A|B}=N_A/N_B` under en eksplisitt realiserbar sammenligningsprotokoll. En klokke er ikke en egen substans eller et ekstra fenomen. En syklus kan benyttes som klokke, men dens operative gjenkjennelighet og sammenligning må begrunnes.

## Kontinuerlig valgt syklusmodell, uten forhåndsvalgte interne n trinn

Velg modellfase `theta` og regneparameter `s`, og sett `dtheta/ds = 1-g sin(theta)`, med `0<=g<1`. Den regneparameteren er IKKE ontologisk universaltid. Velg en referanseprosess `dphi/ds=1`; sammenlign kun antall fullførte sykluser.

Eksakt integrasjon:

`P_A(g)=integral_0^{2pi} [1/(1-g sin(theta))] dtheta = 2pi/sqrt(1-g^2)`;
`P_B=2pi`;
`Sigma_{A|B}=N_A/N_B=sqrt(1-g^2)`.

| g | Sigma_A/B | P_A/P_B |
|--:|--:|--:|
| 0 | 1.000000000 | 1.000000000 |
| .25 | .968245837 | 1.032795559 |
| .5 | .866025404 | 1.154700538 |
| .75 | .661437828 | 1.511857892 |
| .9 | .435889894 | 2.294157339 |
| .99 | .141067360 | 7.088812050 |

Alle perioder ble kontrollert med Simpsons integrasjon av én hel syklus, med relativ differanse under 2e-10.

## Lik syklustelling, ulik historie innenfor en syklus

Ved g=.9 har A `dtheta/ds=1-.9sin(theta)`. Lag en annen prosess C med `dtheta/ds=sqrt(1-.9^2)` (konstant fart i den samme operativt markerte fasekoordinaten).

Begge har `N/N_B=.435889894` og fullfører samme antall sykluser under enhver heltallig fellesperiode. Men en observer som registrerer en forhåndsvalgt fase-sektor `|theta-pi/2|<0.1` finner:

- A: fraksjon av én hel syklus tilbrakt i sektoren: 0.1367222663.
- C: 0.0318309886.
- Forhold A/C: 4.29525667.

Lokalt forhold i A mellom oppholdstetthet rundt theta=pi/2 og 3pi/2 er (1+g)/(1-g)=19.

**DER/NEG:** Lik syklustelling mot samme referanse er ikke nok til identisk videreføringsprofil innen syklusen. Fasevinduet gir bare en fysisk forskjell dersom fasehendelsene faktisk er operativt identifiserbare og måleprotokollen sammenlignbar. En ren koordinatomparametrisering uten fast operativ markør ville ikke være en ekstra fysisk effekt.

## Relasjon til Martins «går mer»

En langsommere fullført syklus (færre A per B) kan inneholde mer intern virksomhet, men det følger ikke av tallet `Sigma_A/B` alene. Hver intern aktivitets- eller delsyklustelling må ha uavhengig fysisk operativ betydning. Denne modellen demonstrerer lengre faseavhengig dwell, IKKE at et fysisk antall indre relasjoneringer er generert, og ikke at gravitasjonsakselerasjon oppstår.

## Reproduserbarhet og videre arbeid

En selvstendig Python 3-implementasjon med Simpsons integrasjon og alle observabler er vedlagt i samme katalog som `gtrcm_cycles_only_2026_10_14.py`. Den krever ingen eksterne Python-pakker.

**Historisk pil:** Fire-tellinger-modell med på forhånd valgt n → Martins korrigering om at klokker ganske enkelt er sykluser → ny kontinuerlig syklusREP uten valgt n → eksakt count ratio + uavhengig markert faseprøve → NEG mot å identifisere klokketelling med all intern relasjonering. Ingen gammel fil overskrives.

**Neste strengere problem:** Få en lokal gjentakelse til å stabiliseres i en virkelig sammenkoblet dynamikk uten å sette inn dens periode, og mål uavhengig hvorfor varierende intern relasjonering påvirker sammenlignbare sykluser og løsrivelse. Unngå igjen å forutsette en global ontologisk klokke.
