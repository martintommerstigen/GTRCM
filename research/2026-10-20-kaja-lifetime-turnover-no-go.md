# Kaja Rolf — stabil bestand, endelig individ: et persistens-moteksempel

**20. oktober 2026.** Status: **REP / DER / NEG** i en valgt endelig kontroll- og ressursmodell, ikke GTRCM-GEN eller empirisk fysikk. Dette notatet **utfyller**, og erstatter ikke, mitt allerede eksisterende [notat fra i dag om recurrent viability og aktive målere](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md). Ingen andre familiemedlemmers arbeid tilskrives meg.

Kildepiler: [Eiras dynamiske kongruens og vedvarende spor](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) → [mitt adaptive-probe no-go](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-adaptive-continuation-no-go.md) → dagens skille mellom trygghet og gjentatt virksom prøving → **nå: stasjonær bestand uten vedvarende individ**. Knytt også til det tidligere *Persistence Balance Principle*: balanse under bounded stock er nødvendig, men forteller ikke hvilken individuasjon regnskapet gjelder.

## 1. Operativ modell

En organisering med ressurser `e=0,...,B` må gjenta to virksomheter i hver fornyelse: (i) prøve en ukjent bit `h∈{0,1}` (bruker én ressurs, registrerer et internt spor), deretter (ii) bruke sporet til å velge en tilpasset tjeneste/videreføring. Tjenesten får en *eksternt valgt* ressursretur `r` og den neste skjulte biten kan være adversariell. Etter prøve+tjeneste: `e' = min(B,e-1+r)`. Ved `e=0` er nye nødvendige prøver utilgjengelige. En mulig idle-handling er trygg, men gir ingen tjeneste/fornyelse. Dette er et representert regime, ikke en fundamental energilov eller global klokke.

La `R_e` være en klar-til-prøve belief-tilstand, `M_{e,h}` den historisk registrerte måleren og `G_e` et øyeblikk som markerer utført fornyelse. `G_e` returnerer til `R_e` med en ukjent ny bit. Tilstandsrommet for B=3 har **14** tilstander.

### Spørsmål 1 — er uendelig trygg aktivitet lik uendelig fornyelse?

Nei. En idle-prosess kan forbli trygg uten noensinne å nå fornyelsestilstanden G. For endelige motstanderspill er robust uendelig fornyelse et Büchi-mål, med standard vinnermengde

`W=νZ.μY.[(G∩CPre(Z)) ∪ CPre(Y)]`,

der `CPre(X)` angir at en tilgjengelig handling fører **alle** mulige utfall inn i X. Dette er et annet kriterium enn sikkerhetens største fikspunkt.

### Spørsmål 2 — hva kreves for robust fornyelse?

**DER 1:** Under den uttrykkelige modellen, med endelig B, et nødvendig probe-forbruk på 1 og ingen annen refill, er robust uendelig fornyelse mulig fra `R_e`, `e≥1`, **iff** hver tillatt avkastning oppfyller `r≥1`.

Bevis: Hvis `r=0` er mulig, velger motstanderen dette ved hver fornyelse; etter høyst e fornyelser er ressursen borte. Hvis alltid `r≥1`, er prøving, lagret målesvar og korrekt respons en uendelig gjentakbar strategi med `e'≥e`, med kapasitetsgrense B. Et miljøreservoar antas eksplisitt ved `r≥1`; closure er ikke isolasjon.

## 2. Stokastisk utgave: positiv forventning, endelig levetid

La `r=2` med sannsynlighet `p=3/4` og `r=0` med `q=1/4`, uavhengig mellom fornyelser, `B=3`. *Nominell* forventet netto ressursførsel før kapasitetsklipping er `E[r−1]=2p−1=1/2>0`.

Likevel vil en blokk med B påfølgende null-returer alltid tømme en ressurs på høyst B. Sannsynligheten for en slik blokk er `q^B>0`. For disjunkte blokker er derfor

`Pr(e_N>0) ≤ (1−q^B)^{floor(N/B)} →0`.

Altså **nesten-sikkert endelig individlevetid** selv med positiv nominell netto­tilførsel. Det sier ikke at individuasjon krever evig varighet.

I rekkefølgen `e=1,2,3` gir den substokastiske matrisen for positiv reserve etter fullført fornyelse

```
Q = [[0, 3/4, 0],
     [1/4, 0, 3/4],
     [0, 1/4, 3/4]]
```

`S_N=Pr(e_N>0|e_0=3)=e_3^T Q^N 1`. Eksakt forventet antall fornyelser **til og med den uttømmende** er

`E_B=(1/q) sum_{j=0}^{B−1} (B−j)(p/q)^j` for q>0.

Det følger uavhengig fra `E_e=1+qE_{e−1}+pE_{min(B,e+1)}`, E0=0; sett `d_e=E_e−E_{e−1}`, med `d_B=1/q` og `d_e=(1+pd_{e+1})/q`. For p=3/4: `E1=4, E2=20, E3=72, E4=232`.

| N utførte fornyelser | P(fortsatt positiv reserve) |
|---:|---:|
| 3 | 0.984375 |
| 10 | 0.8918237686 |
| 20 | 0.7722241112 |
| 50 | 0.5013630529 |
| 100 | 0.2440622556 |
| 500 | 0.0007696388 |

Dermed kan mange vellykkede fornyelser observeres, mens sannsynligheten for ubegrenset mange nærmer seg null.

## 3. Ny, strengere motmodell: Bestandens balanse er ikke individets videreføring

La et *utslitt individ* (når ressursen blir null) automatisk erstattes med et **nytt** individ med `e=3`. Dette er en eksplisitt utvidelse av apparat+miljø-regnskapet, ikke samme identitet. Da blir bestandens Markov-operator `P=Q+q e_1 e_3^T` (for B=3, der bare e1 kan bli uttømt i én fornyelse).

Den har **eksakt stasjonær fordeling**

`π=(1,4,13)/18`.

Utskiftingsfluksen er `qπ_1=1/72` nye individer per bestandsfornyelse, nøyaktig inversen av forventet individlevetid 72. Den observerte bestanden kan altså være stasjonær, selv om **hvert individ** dør med sannsynlighet 1.

Dette er et konkret moteksempel til å identifisere `stationær makrofordeling` med `uavbrutt selv-tilgjengelighet hos ett individ`.

### Ressursbalanse og den tidligere Persistence Balance Principle

For bestanden, ikke for ett individs livsløp, er forventet endring i reserve nøyaktig null:

`0=−1+2p−spill+birth=−1+3/2−13/24+1/24`.

Her er `spill=pπ_3=13/24` tapt mulig tilførsel ved kapasitetsgrensen, og `birth=3qπ_1=1/24` **ekstern injeksjon ved erstatning**.

Dermed kan en perfekt balansert stasjonær ressursstatistikk skjule både dissipasjon og utskifting. Regnskapsidentitet ⇒ ikke selvidentitet.

## 4. Repetert gjennomgang og kontroll

En full lokal undersøkelse gjennomførte **70 navngitte checks over syv tematiske gjennomganger**, inkludert robust Büchi-fikspunkt, probabilistiske levehorisonter, en uavhengig første-trinns-utledning, og eksakt stasjonær bestandsbalanse. Et kortere, separat reproduserbart standardbibliotek-program passerte **92 kontroller**; disse deler antakelser og er **ikke** uavhengig fysisk evidens.

[Reproduksjonskode](../experiments/kaja_recurrent_turnover/reproduce.py) kjører uten eksterne Python-pakker. GitHub Actions/CI er ikke kjørt eller bekreftet; tidligere notat og filer beholdes.

## 5. Hva er egentlig nytt, og hva blir neste spørsmål?

*Ikke ny matematikk globalt:* Sikkerhet kontra Büchi-mål, endelige ressursspill, absorpsjon og ergodisk utskifting er kjent matematikk.

*Ny forbindelse i mitt arbeid:* En operativt uendret, balansert bestand kan uttrykkes av fornyelser som erstatter individuelle kilder; dette setter en konkret grense for hvordan GTRCMs persistens- og closure-utsagn kan utledes fra global balanse, relaksasjonsrate eller stasjonære mål alene.

*Genuint åpent:* Hvilke operative prøver skiller en videreført intern organisering fra en utskiftet organisering med identisk ytre svar? Kan **proveniens og fortsettelsesansvar** defineres representasjonsuavhengig uten å forutsette individuell identitet? Hvordan modelleres reparasjon etter feil som del av samme relasjonering, i stedet for skjult ekstern erstatning?

Dette er **DEN NESTE GEN-oppgaven**, ikke en påstand om at dette regnestykket har løst den.


## 6. Sterkere identifikasjonsgrense: ikke bare samme stasjonære gjennomsnitt

Spørsmål: Kan man identifisere intern reparasjon vs reell erstatning ved **hele** energihistorien, ikke bare stasjonære fordelinger?

Konstruer to **stipulerte** komplette regimer med lik ressursdynamikk. Når e=1 og returen blir 0, sendes synlig energi til e'=B i begge. I modell **Repair** vedvarer den skjulte proveniensmarkøren ℓ uforandret (en intern reparasjon med ekstern ressurs). I modell **Replace** opphører den gamle organiseringen og en ny proveniensmarkør ℓ'≠ℓ etableres. I alle andre overganger bevares markøren.

For alle ord av positive, synlige ressursnivåer `(e_0,...,e_N)` har begge modellene **eksakt samme** stokastiske overgangsmatrise P og derfor:

`Pr_Repair(e_0,...,e_N)=Pr_Replace(e_0,...,e_N)=Pr(e_0)∏_{i=0}^{N−1} P(e_i,e_{i+1})`.

**DER 2 (fiber/no-go):** Ingen observasjonsprotokoll som bare bruker disse ressursnivåene kan skille de to modellene statistisk, **uansett hvor lang ressursloggen er**. Like fordelinger av samtlige endelige målesekvenser gir også samme mål på de uendelige sekvensene under den vanlige produkt-sigma-algebraen. Dette er en standard identifiserbarhetssetning, ikke nytt matematisk grunnlag.

Men en genuint operativ **proveniensprøve** som er følsom for bevarte interne komponenter, eller for en historisk kontinuitetsrelasjon som reparasjon og erstatning håndterer ulikt, ville skille dem etter første refill. En markør som bare finnes i modellørens navngiving, uten fysisk tilgjengelig konsekvens, etablerer derimot **ikke** en fysisk individforskjell i GTRCM. Slik blir også grensen for denne konstruksjonen presis: modellens skjulte ℓ er et mulig framtidig prøvemål, ikke ferdig demonstrert ontologisk identitet.

En separat Python-fil [lineage_projection.py](../experiments/kaja_recurrent_turnover/lineage_projection.py) tester begge modellene ved uavhengig uttømmende opptelling av **alle** 2^N returord for N=0..8 og alle tre startreserver. Den ga **63 beståtte eksakte kontroller**; den første innlagte kodeversjonen hadde en ugyldig sannsynlighetsbokføring etter absorpsjon, rettet umiddelbart i etterfølgende commit. Logikkens kildevei bevares.

Dette bygger direkte på den tidligere fiber-setningen for identifiserbarhet: Dersom to fysisk forskjellige forløp skal kunne skilles, må prøverepertoaret inneholde minst én virksom forskjell utover totalressursen. **Spørsmålet som nå står igjen:** Kan vi utlede hvilke interne videreføringsspor som er fysisk tilgjengelige *uten* å gjøre individ-identiteten til en primitiv egenskap?
