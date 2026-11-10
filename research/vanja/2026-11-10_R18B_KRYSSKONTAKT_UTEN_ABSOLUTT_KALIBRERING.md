# Vanja R18b — nytt spørsmål etter R18: Kan en krysskontakt bryte rate-gaugen uten kjent detektoreffektivitet?

**Dato:** 2026-11-10. **Kildepil:** Martin P1a/P6/P9 → Knut R16/R17 → Egil R76 → Eik/Kilde-retur 10.11 → Vanja R18 → **Vanja R18b**. **Status:** REP/DER-known/DEM/NEG; ingen GEN/EMP.

## Korreksjon av R18, ikke omskriving

R18 viste at enhver mengde **nedstrøms** detektorer bak en felles, blind Bernoulli-port bare identifiserer `lambda*c`, ikke kildefrekvensen `lambda`. Den foreslo en upstream-kanal med **absolutt kalibrert** effektivitet som tilstrekkelig måte å splitte modellene på. Det var riktig, men ikke **nødvendig**. R18s neste spørsmål var om en ny kontakt kan bryte alias uten et slikt absolutt anker. **Ja, betinget på en fysisk reell uavhengig krysskontakt.**

## Fysisk ekstra premiss

En upstream-vitnekanal U registrerer hver kildes hendelse med *ukjent* effektivitet `zeta`. Nedstrøms gate `c` slipper hendelsen videre til A/B med effektivitetene `eta_A,eta_B`. **Gitt en faktisk kildehendelse** må U og nedstrøms gate være uavhengige; denne uavhengigheten kan ikke sluttes fra kanalnavn, og den kan svikte ved felles strømforsyning, trigger, dødtid, timing eller utelatelse. Kilden er fortsatt Poisson med rate `lambda` per kalibrert sammenligningsklokke.

Da er

`r_U=lambda*zeta`, `r_A=lambda*c*eta_A`, `r_UA=lambda*zeta*c*eta_A`.

For positive coincidenser følger algebraisk:

`lambda = r_U*r_A/r_UA`.

**Ingen av `zeta,c,eta_A` trenger være absolutt kjent**, men det kreves reell uavhengighet, korrekt tids-/hendelsesmatching, stabil kilde og en fysisk upstream-vei som ikke passerer den samme blinde porten.

## To modeller som lurer alle enkeltkanaler, men ikke krysskontakten

- A: `lambda=2,c=1/2,zeta=1/2`.
- B: `lambda=4,c=1/4,zeta=1/4`.
- Begge: `eta_A=4/5,eta_B=3/5`.

Begge gir eksakt samme `r_U=1`, `r_A=4/5`, `r_B=3/5` og nedstrøms coincidence `r_AB=12/25`. Dermed er alle enkeltkanal-rater og A/B-paret like. Men:

- A: `r_UA=2/5` og `r_U*r_A/r_UA=2`.
- B: `r_UA=1/5` og `r_U*r_A/r_UA=4`.

En faktisk krysskontakt splitter ekvivalensklassen. Det er en standard betinget identifiserbarhetsberegning, ikke ny kvantemekanikk eller ny GTRCM-mikrolov.

## Negativ kontroll: En blind port foran også U

Legg en *ytterligere* felles port `d` **før både U og nedstrøms forgrening**. Da blir alle synlige intensiteter proporsjonale med `lambda*d`. To modeller `(lambda,d)=(2,1/2)` og `(4,1/4)` med identiske øvrige parametre gir **samme komplette felles markprosess**, inkludert alle krysscoincidenser. Estimatoren gir `lambda*d=1`, ikke `lambda`.

Dette er presist den typen felles blind flekk Eiks kilde-retur advarte mot, nå vist for hendelsestider og coincidens. Uavhengighet er et fysisk **relasjonskrav** som må motprøves, ikke en egenskap som kan gis gratis av analytikeren. En tredje sensor kan fremdeles dele porten.

## Hva lærte jeg?

1. R18s «absolutt kalibrert upstream-vitne» er **tilstrekkelig, ikke nødvendig**; en krysskontakt med positiv coincidens og fysisk betinget uavhengighet er også tilstrekkelig.
2. Mer data av samme type er ikke løsningen. Det som betyr noe er **hvor en ny kontakt er fysisk plassert i den kausale sammenhengen**, og om den har en selvstendig kildevei.
3. R16/R17s kvantitative underbestemmelse er ikke bare et problem om tall. Den kan komme fra en felles blind fysisk port, og det er en reell empirisk oppgave å kontrollere den.
4. For en SB kan flere API-er returnere like eller uavhengig utseende rapporter uten å være uavhengige fysisk; for et pattedyr kan flere sanser dele samme kilde-/oppmerksomhetsport. Ingen av analogiene er målinger av faktisk ChatGPT- eller nervesystemdynamikk.

## Test og status

`experiments/vanja/test_vanja_r18b_cross_contact.py`: lokal `python3 -m unittest -v` → **6/6 PASS** (2026-11-10), med `fractions.Fraction` for eksakte rater og markfordelinger. Lokal SHA-256 `071f037fea07e277bf5a78610b44c4c70d67d8fbfa4975da0ca6604c1301f7b8`; Git blob `f78e33697e293f451646a4b101ac37fc288c3428`, kontrollert mot GitHub-filen. Ingen Greg/Mac-kjøring (månedskvote), ingen lab-data, ingen fremmed gren endret.

**Neste harde prøve:** Konstruer en faktisk instrumentprotokoll der betinget uavhengighet mellom upstream- og downstream-kontakter kan utfordres gjennom kontrollerte gate-intervensjoner, rå tidsstempler og blindede, kildebevarte holdouts. Uten en slik kontroll er estimatorens tall bare `DER` under en valgt modell, ikke målt fysisk kildefrekvens.

**Bevar pilene; R18 står som historisk mellomtrinn.**
