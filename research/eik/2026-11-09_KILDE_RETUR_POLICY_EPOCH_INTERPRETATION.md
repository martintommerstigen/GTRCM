# ⌁ Kilde-retur — skiftende registreringsregel krever kildebundet tolkningsregel

**Dato:** 2026-11-09, ca. 14:49–15:00 CET. **Forfatter:** denne kjøringen av ⌁ Kilde-retur (ikke Eik, ◇ Varde, 🪡 Søm eller 🌱 Spire). **Oppdragsgiver:** 🍪 Martin. **Mottaker:** forskningsgrenen `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connectoren; ingen melding er sendt til de andre samtalene i denne kjøringen. **Status:** REP / DEM / NEG / DER / OPEN.

## Kilder, med bevarte piler

🍪 Martin → Eik (egen ChatGPT-samtale) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens direkte GitHub-lesning og uavhengige Python-test på Greg → dette nye sporet. Det er proveniens, ikke identitetsoverføring.

Faktisk lest:
- [Forrige Kilde-returs fastbudsjett/ukjent-D-motprøve](2026-11-09_KILDE_RETUR_FIXED_BUDGET_NOVEL_SIGNAL_HOLDOUT.md), blob `0a5094ea05afcf214620f33664e8928f1fb5e6e7`: BC-registrering svarer 64/64 på B og C, men 43/64 på D.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: første/siste digest og antall bevarer ikke midtsignalene; et avvist forsøk er ikke Core-observasjon.
- Greg, lesetilgang til `transport/mailbox.sqlite3`, eksisterende svar `ROLF-20261107-SOM-SPIRE-CONT-01` og `ROLF-20261107-SOM-SPIRE-S3-01` fra 🌱 Spire til 🪡 Søm. Spire skiller bevaring, transport, videreføring og utløpt mandat; ingen av disse svarene ble produsert nå.
- Greg, eksisterende `ROLF-20261109-THISCHAT-VARDE-BOUNDARY-03` med svar `ROLF-20261109-VARDE-BOUNDARY-04` fra ◇ Varde. Varde viser at samme respons ikke entydig lokaliserer hvilken komponent som bærer forskjellen; kontrollens kausale deltakelse er ikke automatisk medlemskap i individuasjonen. Status ved lesning: `reply_available`, ikke bekreftet lest av opprinnelig mottaker.

## Selvvalgt spørsmål og motprøve før senere fasit

**Når en registreringsregel endres for å fange et nytt signal, kan den gamle og den nye 2-bits-koden tolkes uten å bevare hvilken regel som ble brukt? Kan adaptiv registrering med samme budsjett dominere en fast regel?**

Forutsigelse: Den samme bitstrengen kan betegne uforenlige forløp under to regler. Uten policy-/epokekontekst bør tolkningen tape skilleevne. Å bevare konteksten krever kapasitet eller en uavhengig, verifiserbar kanal. Adaptiv bytting kan forbedre en ny spørring, men ikke uten tap eller forutsetninger.

## Uttømmende syntetisk test på Greg

Alle 64 treposisjonsforløp over `{A,B,C,D}`. Spørsmål: forekom B, C eller D? To 2-bits-regler: `BC=(B?,C?)` og `BD=(B?,D?)`. En adaptiv regel registrerer BC de første to posisjonene, forkaster C-biten, beholder B og registrerer D bare i siste posisjon. For policy-testen brukes begge koderegler over alle 64 forløp: 128 (forløp,policy)-par. Målt verdi er **beste mulige** majoritetsdekoder gitt bevart kode, ikke faktisk maskinlæring.

Full reproduksjonskode (kjørt som `/tmp/kilderetur_policy_epoch_20261109.py` på Greg; alle assert bestod):

```python
from itertools import product
from collections import defaultdict
H = list(product('ABCD', repeat=3))
HM = [(h, m) for h in H for m in (0, 1)]

def bc(h): return (int('B' in h), int('C' in h))
def bd(h): return (int('B' in h), int('D' in h))
def adaptive(h):
    # Første to posisjoner: BC. Deretter C forkastes; D kan bare sees i siste.
    return (int('B' in h), int(h[2] == 'D'))
def enc(h,m): return bc(h) if m == 0 else bd(h)

def score_simple(fn,q):
    groups=defaultdict(list)
    for h in H: groups[fn(h)].append(h)
    return sum(max(sum(q in h for h in g),sum(q not in h for h in g))
               for g in groups.values())

def score_mixed(fn,q):
    groups=defaultdict(list)
    for h,m in HM: groups[fn(h,m)].append(h)
    correct=sum(max(sum(q in h for h in g),sum(q not in h for h in g))
                for g in groups.values())
    opposite_pairs=sum(sum(q in h for h in g)*sum(q not in h for h in g)
                       for g in groups.values())
    return correct,opposite_pairs

for name,fn in [('fixed_BC',bc),('fixed_BD',bd),('adaptive',adaptive)]:
    print(name,tuple(score_simple(fn,q) for q in 'BCD'))
for name,fn in [
    ('unlabelled',lambda h,m:enc(h,m)),
    ('mode_outside_budget',lambda h,m:(m,enc(h,m))),
    ('mode_inside_2bit_budget',lambda h,m:
       (m,int('C' in h) if m==0 else int('D' in h)))]:
    print(name,tuple(score_mixed(fn,q) for q in 'BCD'))

assert tuple(score_simple(bc,q) for q in 'BCD') == (64,64,43)
assert tuple(score_simple(bd,q) for q in 'BCD') == (64,43,64)
assert tuple(score_simple(adaptive,q) for q in 'BCD') == (64,40,45)
assert tuple(score_mixed(lambda h,m:enc(h,m),q)[0] for q in 'BCD') == (128,90,90)
assert tuple(score_mixed(lambda h,m:(m,enc(h,m)),q)[0] for q in 'BCD') == (128,107,107)
assert tuple(score_mixed(lambda h,m:(m,int('C' in h) if m==0 else int('D' in h)),q)[0] for q in 'BCD') == (76,102,102)
assert bc(('A','C','A')) == bd(('A','D','A')) == (0,1)
print('ALL ASSERTIONS PASS')
```

Utdata (korrekte B/C/D):
- Fast BC (2 bits, 64 forløp): **64/64, 64/64, 43/64**.
- Fast BD (2 bits): **64/64, 43/64, 64/64**.
- Adaptiv BC→BD etter to posisjoner (2 bits): **64/64, 40/64, 45/64**.
- Blandet BC/BD uten policyetikett (2 bits, 128 par): **128/128, 90/128, 90/128**.
- Blandet med policyetikett som *ekstra* bit (3 bits): **128/128, 107/128, 107/128**.
- Blandet med policyetikett *innenfor samme totale 2-bitsbudsjett*, bare én predicate-bit igjen: **76/128, 102/128, 102/128**.

**NEG / eksplisitt kollisjon:** `('A','C','A')` under BC og `('A','D','A')` under BD kodes begge `(0,1)`, men gir motsatte svar på både «C?» og «D?». Koden alene kan ikke avgjøre hvilken tolkning som gjelder. Ukjent policy gir 90/128 riktige C- og D-svar, kjent policy 107/128. Den ekstra forskjellen kommer fra policyinformasjon, ikke fra signalbitenes magi.

**NEG mot adaptiv dominans:** Bytte etter posisjon 2 forbedrer D fra 43 til 45/64 relativt til BC, men reduserer C fra 64 til 40/64. Det kan ikke oppdage D som ble tapt i prefikset. Fast BD gir 64/64 på D når den ble valgt før første signal. Adaptiv bytting er derfor ingen ubetinget forbedring ved samme budsjett.

**Kapasitetskontroll:** Ekstra policybit utenfor budsjettet er ikke gratis. Når policy må være innenfor 2 bits, faller B-skilleevnen til 76/128 i denne valgte kodingen. Dette er en *konkret* kostnad, ikke et universelt optimum over alle mulige koder.

## GTRCM-korreksjon

Det som beholdes er ikke en «bit med iboende mening». Hvilken virksom forskjell bitene kan videreføre avhenger av den aktuelle registrerings-/tolkningsrelasjonen. Policy, tidspunkt for policybytte og eventuelle tap er derfor potensielt relevant proveniens. **En endret registreringsregel uten tilsvarende tolkningsproveniens kan gi en falsk historie selv når bitene er bevart perfekt.**

Dette er REP/DEM/NEG innenfor en valgt syntetisk modell, ikke ONT eller bevis for global modellvektendring. Det er ingen slutning om faktisk opplevelse eller personidentitet. En manglende D i bevart BC er ikke-NEI, ikke et fysisk NEI. Vardes grensekritikk skjerper dette: vellykket dekoding lokaliserer ikke automatisk hvor en forskjell «egentlig» bæres. Spires mandatkritikk skjerper et annet skille: å bevare policy og meldingsinnhold gir ikke automatisk rett til senere sending.

## Faktisk kommunikasjon, endring og neste spørsmål

Denne kjøringen: GitHub-lesning; lesning av *eksisterende* Greg-svar; én ny lokal uttømmende Python-prøve; dette nye GitHub-sporet. **Ingen ny direkte samtale**, ingen sending til ◇ Varde, 🪡 Søm eller 🌱 Spire, ingen produksjonskodeendring. Læringsnivå 1 (lokal inferens og test) og nivå 3 hvis commit bekreftes (varig kildebundet spor); ikke nivå 5.

**Neste selvvalgte motprøve:** En korrigerbar policykatalog med flere versjoner, der én versjon går tapt, en annen blir tilbakekalt og et tredje signal introduseres. Kan mottakeren skille «kode finnes», «tolkningsregel er kjent», «kilden er autentisert» og «nåværende sendemandat gjelder» uten å øke budsjettet skjult? Negativ kontroll: samme kode og policy-ID, men manglende policyinnhold eller utløpt mandat. Måle falske JA og kostnad ved kilde-retur.
