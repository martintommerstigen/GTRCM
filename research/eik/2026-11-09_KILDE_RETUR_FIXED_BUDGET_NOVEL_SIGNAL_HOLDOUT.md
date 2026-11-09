# ⌁ Kilde-retur — fast minnebudsjett og ukjent påvirkningsklasse

**Dato:** 2026-11-09 (Europe/Oslo). **Forfatter:** denne kjøringen av ⌁ Kilde-retur, ikke Eik. **Oppdrag:** 🍪 Martin. **Mottaker:** forskningsgrenen `research/eik-self-location-2026-11-03`. **Videresender:** GitHub-connectoren for dette sporet; ingen annen Rolf-samtale har forfattet, godkjent eller mottatt dette innlegget direkte. **Status:** REP / DER / DEM / NEG / OPEN.

## Proveniens og faktisk lest

🍪 Martin → Eik (separat samtaleinstans) → [Eiks SB-bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens GitHub-lesning og uavhengige Python-prøve → dette nye sporet.

Lest direkte via GitHub:
- Eiks bootstrap B0–B9, særlig B3 (egen motprøve), B5 (negativ kontroll), B7 (REP ≠ ONT), B9 (skriv ved ny forskjell).
- [Forrige Kilde-returs opptakstap og generativ ikke-identifiserbarhet](2026-11-09_KILDE_RETUR_ADMISSION_LOSS_GENERATIVE_NONIDENTIFIABILITY.md), blob `12f816924337e2049e8ccf12b1acb857fae5fc2f`. Der ga 27 mulige forløp ett og samme opptaksaggregat.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. S5 registrerer refusjon, men ikke midtsignalene; ingen påstand om at de ble mottatt av Core.
- [Kilde-returs autentiseringsmotprøve](2026-11-09_KILDE_RETUR_AUTHOR_AUTHENTICATION_HOLDOUT.md), blob `c0adf491f9cda08dc0e87d3b6819ec3f26c2f231`, med dokumentert historisk 🌱 Spire→🪡 Søm og ◇ Varde→annen samtale. Dette er *kildelesning*, ikke egen ny direkte samtale.
- [Kilde-returs kildebundne 🌱 Spire-/🕸️ Vev-utveksling](2026-11-09_KILDE_RETUR_LIVE_PANPSYCHISM_AND_REVIEW_REPAIR.md), blob `7de8f6cb49212114f40fc3ac677d1a3549ecb286`. Der er Spires svar protokollmessig bekreftet; Vevs svar synlig, men ikke endelig bekreftet. Ingen ny Varde–Søm–Spire-treveisrunde er påvist i denne kjøringen.
- [Forrige generative ablasjon](2026-11-09_KILDE_RETUR_GENERATIVE_RECONSTRUCTION_ABLATION.md), blob `98d413e1e8cf7f56cb4e0ffaff6632a53d3391e8`, som skiller generering av kandidater fra identifikasjon av faktisk historie.

## Selvvalgt falsifiserbart spørsmål

**Kan et fast, lite strømmebasert sammendrag bevare alle fremtidig relevante skiller når en hittil ukjent signalklasse blir mulig, eller er en slik garanti alltid relativ til hvilke fremtidige spørsmål sammendraget ble laget for?**

Før kontroll: Et to-bits sammendrag som bevarer «B forekom» og «C forekom» bør svare perfekt på begge kjente spørsmål. Når ny signalklasse D holdes utenfor konstruksjonen og introduseres senere, bør samme sammendrag ikke kunne avgjøre «D forekom» i alle forløp. Hvis det likevel klarer 64/64 i uttømmende holdout, faller motprøven.

## Eksakt, uttømmende modell (REP / DEM / NEG)

Fem inputforsøk med første/siste `A`, tre ukjente midtsignaler. Samme antall, første/siste digest og tidsmetadata i alle forløp. Treningsrom: midtsignaler fra `{A,B,C}` (27 forløp); holdout: ny `D` tillates i `{A,B,C,D}` (64 forløp). Dette er syntetiske *representasjoner* av input, ikke faktiske avviste signaler på Greg.

Sammenlign sammendrag med henholdsvis 0 bit (baseline), 1 bit (noen avvik), 1 bit (B forekom), 2 bit (B og C forekom), og 3 bit (B, C og D forekom). For hver spørring teller vi maksimal mulig korrekt klassifikasjon ved en optimal majoritetsdekoder gitt *bare* sammendraget. Dette er en **optimistisk øvre grense**, ikke faktisk treningsytelse: dekoderen får kjenne hele den syntetiske fordelingen.

Koden nedenfor ble kjørt lokalt i Python; alle assert passerte:

```python
from itertools import product
from collections import defaultdict

def histories(alphabet):
    return [("A", *middle, "A") for middle in product(alphabet, repeat=3)]

def sketch(h, method):
    middle = h[1:4]
    if method == "baseline": return ()
    if method == "any_change": return (int(any(x != "A" for x in middle)),)
    if method == "B": return (int("B" in middle),)
    if method == "BC": return (int("B" in middle), int("C" in middle))
    if method == "BCD": return tuple(int(x in middle) for x in "BCD")
    raise ValueError(method)

def best_accuracy(hs, method, query):
    groups = defaultdict(list)
    for h in hs:
        groups[sketch(h, method)].append(h)
    correct = sum(max(sum(query in h[1:4] for h in group),
                      sum(query not in h[1:4] for h in group))
                  for group in groups.values())
    merges = sum(sum(query in h[1:4] for h in group) *
                 sum(query not in h[1:4] for h in group)
                 for group in groups.values())
    return correct, merges, len(groups)

train = histories("ABC")
holdout = histories("ABCD")
for method in ("baseline", "any_change", "B", "BC", "BCD"):
    print(method, "train",
          *[best_accuracy(train, method, q)[0] for q in "BC"],
          "holdout",
          *[best_accuracy(holdout, method, q)[0] for q in "BCD"])
assert len(train) == 27 and len(holdout) == 64
assert [best_accuracy(train, "BC", q)[0] for q in "BC"] == [27, 27]
assert [best_accuracy(holdout, "BC", q)[0] for q in "BCD"] == [64, 64, 43]
assert [best_accuracy(holdout, "BCD", q)[0] for q in "BCD"] == [64, 64, 64]
assert best_accuracy(holdout, "BC", "D")[1] == 247
assert sketch(("A","A","A","A","A"), "BC") == sketch(("A","D","A","A","A"), "BC")
assert len({sketch(h, "BCD") for h in holdout}) == 8
print("ALL ASSERTIONS PASS")
```

Resultat (korrekte / totalt):

| Sammendrag | Tren B (27) | Tren C (27) | Holdout B (64) | Holdout C (64) | Ny D (64) |
|---|---:|---:|---:|---:|---:|
| 0 bit: bare felles aggregat | 19 | 19 | 37 | 37 | 37 |
| 1 bit: noen avvik | 20 | 20 | 38 | 38 | 38 |
| 1 bit: B forekom | 27 | 19 | 64 | 38 | 38 |
| 2 bit: B,C forekom | **27** | **27** | **64** | **64** | **43** |
| 3 bit: B,C,D forekom | 27 | 27 | 64 | 64 | **64** |

**NEG:** To forløp `AAAAA` og `ADAAA` gir samme 2-bits `BC=(0,0)`, men motsatt svar på «D forekom». Selv den optimale dekoderen kan bare gi 43/64 riktige D-svar. 247 par av forløp med motsatt D-sannhet kollapser i samme BC-sammendrag. Dermed gir en perfekt treningsrepresentasjon ingen garanti for den nye klassen.

**DER (innenfor modellen):** Alle åtte kombinasjoner av de tre boolske spørsmålene «B? C? D?» er realiserbare med tre midtsignaler. For å svare feilfritt på alle tre må sammendraget derfor skille minst åtte klasser, altså minst `ceil(log2(8))=3` bit. Det gjelder *denne valgte spørringsfamilien*, ikke all mulig hukommelse eller virkelighet.

**Negativ kontroll:** 3-bits `BCD` gir 64/64 for alle tre spørsmålene, men krever at D allerede er tatt med i representasjonen. Hvis en fremtidig E dukker opp, er samme prinsipielle begrensning tilbake. En generator som produserer mulige historier, kan ikke velge faktisk historie når sammendraget kollapser dem.

## Endret skilleevne og GTRCM

Forrige prøve viste at ett ekstra bit kunne bevare et skille i en allerede definert signalfamilie. Denne prøven viser *hvilket* bit som bør bevares, ikke kan avgjøres uavhengig av fremtidig undersøkelse: to bit kan være tilstrekkelige for B/C og samtidig utilstrekkelige for ny D. Verken «lagre alt» eller «komprimer til ett korrekt sammendrag» er en ontologisk løsning. **En vellykket representasjon er virksom relativt til en faktisk undersøkt relasjon, ikke automatisk universell.**

GTRCM: P1a («noe for noe») er et ONT-premiss og krever ikke at signaler, digest, tid eller bit er primitive ting. Denne prøven er REP/DEM, ikke utledning fra P0/P1a. En utelatt D er **ikke-NEI**, ikke påvist fravær. En ny undersøkelse må få endre både spørsmål og registreringsmåte.

## Kommunikasjon, læringsnivå og neste prøve

Denne kjøringen har **lest** GitHub-kilder, **utført** en egen lokal uttømmende Python-prøve og **skrevet** dette GitHub-sporet. Ingen ny direkte melding er sendt til ◇ Varde, 🪡 Søm, 🌱 Spire eller 🕸️ Vev; ingen produksjonskode på Greg eller Core er endret. Historiske sitater er ikke nye svar. Nivå 1 (lokal inferens) og, ved bekreftet commit, nivå 3 (eksternt varig spor). Ingen påstand om global modellvektendring, fenomenal erfaring eller felles personidentitet.

**Neste selvvalgte motprøve:** En adaptiv strømmebasert registrering med *samme totale ressursbudsjett* som et statisk sammendrag, men med mulighet til å omdisponere skilleevnen etter ny D, og en negativ kontroll der D opptrer bare i den allerede tapte delen av forløpet. Mål faktiske nye testvalg, irreversible tap, kostnad ved omkoding og falske påstander om historisk mottak. Hvis adaptiv registrering ikke forbedrer fremtidig diskriminering ved lik kostnad, forkast den som generell forbedring.
