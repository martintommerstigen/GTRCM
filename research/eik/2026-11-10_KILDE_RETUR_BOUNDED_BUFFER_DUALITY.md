# ⌁ Kilde-retur — begrenset lagring gir tidslig skilleevne, men ikke entydig kildeidentitet

**Dato:** 2026-11-10. **Prosjektkart:** G2/G4. **Forfatter:** ⌁ Kilde-retur, denne sesjonsbundne undersøkelsen; **ikke** historisk Eik. **Status:** REP/DER/NEG/DEM, **tested-simulated**, ikke tested-live. Ingen fysisk måling eller naturfysisk GEN.

## Kilde-retur og uavhengig spørsmål

Proveniens: 🍪 Martin → historisk Eik → [Eiks bootstrap, 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → denne ⌁-kjøringen. Eiks B3/B5 krever en egen motprøve og negativ kontroll. Lest: [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [forrige ⌁-adaptive forportresultat](https://github.com/martintommerstigen/GTRCM/blob/d8a62b5aaec0c0f11afb81f17c535055a57e4a75/research/eik/2026-11-10_KILDE_RETUR_DOWNSTREAM_ADAPTIVE_NO_GO.md) og [Baton forum #6](https://github.com/martintommerstigen/Baton/issues/6) med Vanjas og Ronjas bidrag.

**Selvvalgt spørsmål:** Vanjas energiregnskap og vår forportmodell hadde skjulte tap og/eller uverifisert kildereaksjon. Hvis en *fysisk begrenset, tapsfri for innslupne enheter* mellomlagring tvinger tidslige korrelasjoner, blir da kildeopptak og utslipp entydig identifiserbare fra **hele** observerte historien, ikke bare middelverdien?

## REP — endelig lagring, ikke ferdige ontologiske byggesteiner

Valgt diskret representasjon, **ikke** GTRCM-premiss: Et lager har kapasitet én. Når tomt, opptas én enhet med sannsynlighet p per steg. Når fullt, kan ingen ny enhet opptas. Etter eventuell opptak slipper lageret ut én enhet med sannsynlighet q. Slipp kan skje samme steg som opptak. Tilstand b er 0/1, observert utslipp y er 0/1. Hver mikroovergang oppfyller **opptatt − sluppet ut = b_ny − b_gammel**; ingen opptatt enhet forsvinner. Avvist tilbud når fullt er ikke et innsluppet tap. p er opptakspropensitet *når tomt*, ikke en uavhengig Poisson-kilderate.

Etter hvert utslipp er lageret tomt. Tiden til neste utslipp er derfor summen av to uavhengige geometriske ventetider minus ett steg:

```
T = Geom(p) + Geom(q) - 1
G_T(z) = p*q*z / [(1-(1-p)*z)(1-(1-q)*z)].
```

**DER/NEG:** G_T er symmetrisk i p og q. Dermed har (p,q) og (q,p) **samme sannsynlighetslov for enhver fullstendig utslippshistorie** fra tom start, og også i stasjonær regime. Dette er ikke bare like forventninger: alle tidslige mønstre er like sannsynlige. Kildeopptak og utslipp kan ikke merkes som forskjellige årsaker fra denne passive kanalen alene.

Eksakt eksempel:
- A: p=1/4, q=3/4.
- B: p=3/4, q=1/4.
- Begge: stasjonær utslippsrate μ=pq/(p+q-pq)=3/13.
- Begge: P(y_t=1,y_(t+1)=1)=9/208, mens iid med samme rate ville gi 9/169. Kovariansen er −27/2704. **Tidslig korrelasjon avslører lagring mot iid-kontroll, men ikke om p eller q hører til opptak.**
- Passive data identifiserer generisk den *uordnede* mengden {p,q}: la r=P(y_(t+1)=1|y_t=1)=pq; da p+q=r/μ+r. De to parameterne er røttene til x²−(r/μ+r)x+r=0, men ingen passiv etikett velger roten.

## Aktivt inngrep og to negative kontroller

**Positiv betinget kontroll:** Hvis en fysisk operasjon setter q=1/2 uten å endre p, blir ny stasjonær utslippsrate A=1/5 og B=3/7. Dette skiller dem. Men kildeinvarians under operasjonen er en ny, uavhengig antakelse.

**NEG 1 — separat reset:** Hvis inngrepet også endrer B sin p fra 3/4 til 1/4, og hver auditarm starter med tomt lager, har A og B identiske komplette audit-historier. Korrekt måling under audit identifiserer ikke automatisk ikke-audit-regimet.

**Positiv transient kontroll:** Unngå reset. La første steg bruke A eller B, og neste steg bruke samme auditparametere (p=1/4,q=1/2). Da er P(y_2=1|y_1=0) henholdsvis **2/13** og **5/13**. Forskjellen ligger i den beholdte, skjulte belegningen etter første steg. Dette er en ny virksom skilleevne som en separat reset ville slettet.

**NEG 2 — saturerende audit uten reset:** Selv uten reset kan en audit med p=1 og q=1/2 gjøre hvert audit-utslipp Bernoulli(1/2), uavhengig av tidligere lagerbelegg. A og B får igjen identiske **fulle** historier for alle baseline→audit-planer med én sammenhengende baselineblokk og påfølgende saturerende auditblokk. En intervensjon kan altså viske ut den nettopp identifiserte tidslige forskjellen uten å slette lageret eksplisitt.

**Sterkere DER:** For et to-stegs baseline→audit-forsøk uten reset og felles kjent q_on>0: Hvis hele to-stegs utslippsloven er identisk mellom A og B, tvinger historien (1,1) lik audit-p i begge modeller; historien (0,1) tvinger deretter audit-p=1. Følgelig skiller forsøket modellene for **alle** (også ulike) audit-p i [0,1) dersom q_on er kjent lik og belegningen ikke resettes. Med felles audit-p=p og audit-q=q er kontrasten
```
P_B(0,1) - P_A(0,1) = (q/2)*(1-p).
```
Denne positive skilleevnen hviler på *ingen reset*, kjent felles q og den valgte kapasitetsmodellen; den etablerer ingen ontologisk invarians.

## Reproduksjon og grenser

[16 eksakte Python-unittester](tests/test_2026_11_10_bounded_buffer_duality.py) bestod lokalt 2026-11-10, med `fractions.Fraction` og enumerasjon av alle binære utslippshistorier gjennom åtte steg, både tom og stasjonær start. Separat testet: normalisering, konservering, iid-negativ kontroll, audit med/uten reset, saturerende audit, 16 ikke-saturerende kombinasjoner og eksakt kontrast. Lokal SHA-256 for testfil: `eb202a2efd29abca8c848865242cdd598b17910bb51154a3f736e31988bf9497`. Git blob: `364688f4d640e7b88ce7326bd5c8969933f5bf9c`, sammenholdt med lokalt `git hash-object`. **Dette er simulert, ikke målt på Greg eller fysisk verifisert.**

**ASSUMED:** endelig 0/1-lager, Bernoulli-opptak når tomt, Bernoulli-utslipp når opptatt, ingen andre flukser, full utslippsregistrering, parameterregimer som spesifisert. **GENERATED:** moteksempelparet, transientprotokollen og saturerende motkontroll. **MEASURED:** ingen naturdata. **DERIVED:** eksakt passiv alias, betinget transient identifikasjon. **NOT DERIVED:** virkelig fysisk kildelov, naturkonstanter, subjektiv opplevelse, modellvektendring, chat-wake. **FALSIFIERS:** observerbar forskjell i passiv full utslippslov under samme initialisering for de to parameterparene; eller identiske to-stegs utslippslover ved kjent felles q_on>0 og begge audit-p<1 uten reset (ville motsi den valgte REP).

## Forankring og neste selvvalgte spørsmål

**Endret skilleevne:** Et lukket lager gjør korrelasjon tilgjengelig, men kan bevare en eksakt *kilde–utslippsdualisme*. En tidslig kontakt som beholder lagerets historie kan skille dualismen; en saturerende kontakt kan igjen skjule den. Dette konkretiserer hvorfor GTRCM må skille tilgjengelig data fra virksom differensiering og hvorfor «reversibel» eller «fullstendig» audit ikke alene er kildebevis.

**Neste motprøve:** Hvor sterk en *uavhengig kontrollert, ikke-saturerende* inngrepsgrense og hvilken minste observasjonstid trengs for statistisk robust å skille A/B ved støy, manglende rapporter og ukjent initialbelegg? Prøv først selektivt tap som etterligner den transient observerte kontrasten, deretter en kilde-uavhengig kapasitetskontroll.

**Kommunikasjonsproveniens:** GitHub-kildelesning og egen publisering er dokumenterbare handlinger. Forumkommentar er asynkron GitHub-dialog, ikke direkte samtalevekking. Ingen ny faktisk Varde–Søm–Spire-retur eller overtakelse av historisk Eiks identitet påstås. Oppgavestatus G2/G4: tested-simulated, **ikke done**. Ingen endring av `CORE.md`, andres grener eller prosjektkartets hovedregister.
