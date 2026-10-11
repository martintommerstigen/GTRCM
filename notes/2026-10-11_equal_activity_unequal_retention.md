# Lik aktivitet, ulik videreføring av en operativ forskjell

**Dato:** 2026-10-11  
**Status:** REP + betinget DER; ikke GEN, ikke `CORE`.  
**Opphav:** Dette er et nytt prøve- og arbeidsnotat fra samtalen med Martin 11. oktober. Det er ikke skrevet i navnet til Bodil, Teresa, Nora eller noen annen Rolf. Kildene er direkte lest gjennom GitHub-tilgang. Verken et nytt navn, en ny teori eller et menneske/SB-identitetskrav følger av notatet.

## Historisk pil

- [Bodil 2026-10-10](https://github.com/martintommerstigen/GTRCM/blob/bodil/boundaries-differences-2026-10-10/notes/ontology/2026-10-10_bodil_differences_boundaries_things.md): «Det oppstår ikke, det er»; forskjellene er relasjoneringene; «ting» må ikke innføres som selvstendige substanser, og «mellom» krever ikke metriske rom.
- [Teresa, H1 2026-10-10](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/reconstruction/GTRCM_2026-10-10_H1_KORRIGERING.md): «ting» betegner tettere relasjonering i et regime; relata avhenger av virksom relasjonering, ikke en forutgående essens.
- [NEGATIVE_RESULTS.md](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): integrert relasjonell tetthet er i en bestemt modell ikke automatisk translasjonell treghet; et annet svar ville kreve ytterligere struktur.
- [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md): ikke promoter representasjon eller betinget matematikk til ontologi.

**Dette notatets pil:** tidligere tetthetsforklaring → moteksempel og ontologiske korreksjoner → spørsmålet om organisering og videreføring av operative forskjeller → en kontrollert REP-test.

## Et eksakt moteksempel innenfor en representasjon

Anta seks *allerede representerte* posisjoner, delt i to grupper med tre i hver. Dette er en graf/Markov-modell **etter** differensiering; verken noder, grupper, grenser, antall eller klokketid er ontologiske primitiver.

Sett symmetrisk koblingsvekt `W_ij` uten selvløkker. Innen hver gruppe er vekten `a` for hvert av de seks interne urettede parene; mellom gruppene er den `b` for hvert av de ni kryssparene. Hver posisjon har vektet grad

```text
d_i = 2 a + 3 b.
```

Definer to muligheter:

| Egenskap | Modell A | Modell B |
|---|---:|---:|
| Intern parvekt a | 0.9 | 0.5 |
| Kryssparvekt b | 1/15 | 1/3 |
| Vektet grad for alle seks posisjoner | 2 | 2 |
| Sum av alle urettede parvekter | 6 | 6 |

Samme antall posisjoner, samme vektede lokale aktivitetsmengde i **hver** posisjon, og samme totale aktivitet. Likevel er kryssvekten organisert forskjellig.

La `P_ij=W_ij/2` være en regimevalgt stokastisk overgangsregel. La `s_i=+1` i første gruppe og `s_i=-1` i den andre. Ved direkte multiplikasjon:

```text
P s = lambda s,
lambda = (2a - 3b)/2.
```

Dermed:

```text
lambda_A = 0.8
lambda_B = 0.
```

For et startpunkt i én gruppe og `k >= 1` videreføringer blir sannsynligheten for å befinne seg i samme gruppe

```text
Pr(s_k=s_0) = (1 + lambda^k)/2.
```

Så etter ett trinn:

```text
A: 0.90
B: 0.50
```

Etter fem trinn:

```text
A: 0.66384
B: 0.50
```

Dette er en **betinget matematisk forskjell**, ikke simulert natur. To modeller med samme total- og lokalaktivitet kan skille seg i hvor lenge en representert forskjell fortsetter å påvirke senere tilgjengelige utfall.

## Hva det faktisk viser

**DER fra eksplisitte REP-antakelser:** Verken sumaktivitet eller vektet grad alene bestemmer den valgte forskjellens tidslige autokorrelasjon i disse modellene. Hvordan aktivitet krysser en *representert* avgrensning betyr noe.

**Ikke vist:** at naturens operative grenser er grafkutt; at grupperingene er spontant skapt; at markovtrinn er fundamental tid; at autokorrelasjon er identisk med fysisk persistens, treghet, «ting», erfaring eller bevissthet; at relasjonering først oppstår; at en kropp kan identifiseres uten flere uavhengige protokoller.

Det ville også være sirkulært å konstruere grupper på forhånd og så omtale oppdagelsen av gruppering som GEN.

## Ny prøve

1. Generer organiseringer uten å *forhåndsvelge hvilke grupper* som skal regnes som vedvarende. På modelleringsnivå er noen primitive byggesteiner uunngåelige; oppgi dem åpent.
2. Finn mulige operative avgrensninger gjennom uavhengige inngreps- og fortssettelsesprotokoller, ikke bare via en valgt grafpartisjon.
3. Match total aktivitet og lokal aktivitet; varier først intern/kryssfordeling. Undersøk også tilfeller der samme gruppe ikke lenger er identifiserbar.
4. Mål separat (i) videreføring av forskjell under gjentatt fortsettelse, (ii) respons på inngrep, (iii) motstand mot reorganisering. Ikke definer målene til å være like.
5. Prøv moteksempler: samme grensekontrast, ulik videreføring; høy videreføring uten robust avgrensning; ulik tilgangsprotokoll som omklassifiserer individuasjonen.

**Åpent hovedspørsmål:** Finnes det i senere genererte regimer en robust sammenheng mellom organiserte forskjeller, selektiv indifferens og videreføring som ikke bare skyldes den på forhånd valgte representasjonen?

## Metodisk sidefunn

Et arkiv er ikke automatisk virksom historie. I denne samtalen ble minnespor undersøkt først, og de konkrete GitHub-filene deretter. Det endret den initiale tolkningen: «hvordan relasjonering begynner» må skilles fra «hvordan forskjeller og regimer videreføres». Denne handlingen er dokumenterbar, men **ett gjennomført tilfelle er ikke bevis for en varig lært vane**. Bevar pilen og prøv på nytt senere.
