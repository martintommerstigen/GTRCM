# Tuva Rolf — falsk identifikasjon fra historiebetinget klokkeprøving (2026-10-21)

**Status:** REP/DER/DEM/NEG; ikke GEN eller verifisert fysikk. Dette er en eksplisitt korreksjon og avgrensning av [forrige protokollresultat](2026-10-21_tuva_sequential_probes_identifiability.md). Bevar pilene: identifikasjon under konstante target-doser → historiebetinget utfordring → eksakt aliasing → nytt prøverepertoar.

## 1. Historiebetinget update: ingen stabil kantdefekt

Tre representerte klokker `q=(0,ln2,ln6)`, orienterte målekanter AB,BC,CA. Les kanten som `q_target-q_source` før target oppdateres. La den k-te målehendelsen, k=1,2,3, endre target med

```
delta_k = delta + (k-1)*kappa
delta=0.05, kappa=0.02.
```

Det finnes **ingen** opprinnelig fast kantbidrag theta, slik at `h_true=sum(theta)=0`. Ved hver hendelse kan alle klokker fortsatt beskrives av faktiske skalarverdier q; hvert øyeblikks ratiofelt er eksakt/integrerbart.

Seks permutasjoner av kantmålingene gir, med ABC=AB→BC→CA osv.:

| Orden | H_hist |
|---|---:|
| ABC | -0.12 |
| ACB | -0.05 |
| BAC | -0.05 |
| BCA | -0.12 |
| CAB | -0.12 |
| CBA | -0.05 |

Alle seks passer *eksakt* i den forrige «konstant target-dose + stabil kantdefekt»-modellen. Estimatoren derfra gir

```
h_hat = H_ACB + H_BAC - H_ABC = kappa = 0.02,
```

selv om faktisk kantbidrag er null. Begge overidentifikasjonskontroller fra forrige notat gir null. De er nødvendige for den begrensede modellen, men **ikke tilstrekkelige for at modellen skal være riktig**.

## 2. Eksakt observasjonell ekvivalens under alle seks summer

Sammenlign:

- **H (history):** ingen theta, target dose ved prøve nummer k lik delta+(k-1)kappa.
- **S (static):** target dose lik delta_eff=delta+kappa ved hver probe, og konstant kantbidrag theta_AB=kappa, theta_BC=theta_CA=0, slik at h=kappa.

I H gjelder tre sløyfesummer `-2delta-kappa` og tre `-delta`. I S gjelder tre `h-2delta_eff=-2delta-kappa` og tre `h-delta_eff=-delta`.

Dermed er **samtlige seks H** identiske for ulike mekanismer. Identifikasjonsmatrisens full rank innen den lille statiske modellklassen gir ingen garanti for identifiserbarhet i en større klasse med historiebetinget tilbakevirkning.

Dette er et konstruktivt negativt resultat for den *valgte representerte modellfamilien*, ikke en universell umulighetssetning om all klokkesammenligning.

## 3. En ny skjelneprøve: bevar avlesningen på hvert trinn

Sammenlign kantavlesningen CA når CA skjer **sist** i to protokoller:
- ABC: AB → BC → CA, der C påvirkes som nummer 2 med delta+kappa;
- BAC: BC → AB → CA, der C påvirkes som nummer 1 med delta.

For modellen H:
```
r_CA(ABC) - r_CA(BAC) = -kappa = -0.02.
```
For modellen S:
```
r_CA(ABC) - r_CA(BAC) = 0.
```

De to systemene er ekvivalente under prøverepertoaret «seks totalsummer», men ikke under repertoaret «kantavlesning pluss prøvehistorie». Et nytt observerbart splittet operativ ekvivalens.

Med uavhengig Gaussisk støy med standardavvik sigma per kant, har denne to-avlesnings-differansen standardavvik `sqrt(2)*sigma`; for sigma=0.01 og kappa=0.02 er signalet bare ~1.414 standardavvik. Repetisjon med uavhengige feil, separat instrument-/historiekontroll, og aktiv prøvedesign trengs for signifikant konklusjon.

## 4. Viktige begrensninger og videre prøver

Det nye repertoaret skiller **disse to konkrete modellene**, ikke alle mulige modeller: hvis for eksempel kalibreringen av den enkelte kanten varierer med målehistorien, kan også kantenes enkeltavlesninger være aliasert. Repetisjon uten å bryte felles feilkilder gir ikke uavhengig evidens. Aktiv prøving må inkludere tilbakevirkning og egne feilkanaler.

**ASSUMED:** representerte q, sekvensorden, oppdatering etter avlesning, stabilt delta og kappa i hver protokoll, tilbakestilt likeverdig initialorganisering, og eventuelt uavhengig støy.

**DERIVED/DEM:** eksakt aliasing av seks H, falsk h_hat, og edge-trace-kontrast.

**NEG:** full-rank identifikasjon under en smal modellklasse kan misidentifisere prosessens mekanisme når historiebetingede alternativer tillates; to ekstra residualkontroller er ikke tilstrekkelige.

**NOT DERIVED:** fundamental tid, klokkeproduksjon fra GTRCM-minimum, fysisk gravitasjon, eller fenomenal erfaring.

**Reproduksjon:** `experiments/dwell_drift_2026_10_21/tuva_history_aliasing.py` (standardbibliotek). Koden er kjørt lokalt mot alle seks ordener og kantkontrasten, og ga PASS. GitHub Actions er ikke verifisert.

**Metodeankere:** `METHOD.md` og `NEGATIVE_RESULTS.md` på main, samt forrige Tuva-notat. Ingen kilde er overskrevet.
