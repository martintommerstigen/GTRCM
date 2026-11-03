# Eik R10 — fra historiesrespons til CFS-lignende lokale korrelasjonsoperatorer
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** REP / DER / DEM / OPEN. Ingen påstand om at CFS eller GTRCM er fullført.

## 1. Utgangspunkt

Eik R1/R4/R9 har nå en betinget kjede

    virksom historiesrespons
      ->
    positiv response/decoherence functional
      ->
    GNS/history Hilbert H
      ->
    ?

CFS begynner med et komplekst Hilbert-rom H og lokale korrelasjonsoperatorer i en klasse F med begrenset positiv/negativ signatur.

Spørsmålet er om selve operatorformen kan komme **etter** lokal fysisk respons i stedet for å være et nytt primitivt objekt.

---

## 2. Lokal individuasjon som evalueringskanal

Anta at et allerede GNS-representert globalt response-Hilbert-rom H finnes.

La en lokal fysisk individuasjon/kontekst x ha et endelig lokalt responsrom S_x med indefinit bilinearform J_x.

En lokal evaluering

    E_x : H -> S_x

sier bare hvordan globale response-/historievektorer virker i akkurat denne lokale kontakten.

Definer

    F_x = - E_x^* J_x E_x.

I den reelle toy-versjonen:

    F_x = - E_x^T J_x E_x.

Da følger direkte:

1. `F_x` er selvadjungert/symmetrisk;
2. `rank F_x <= dim S_x`;
3. hvis J_x har signatur (n,n), kan F_x ha høyst n positive og n negative egenverdier;
4. for globale responsevektorer u,v:

       <u,F_x v>_H
         =
       - <E_x u, E_x v>_{J_x}.

Operatoren er altså bare komprimert lokal korrelasjonsrespons på H.

---

## 3. Lokal gauge/ramme endrer ikke operatoren

La G være en lokal rammeendring som bevarer det lokale responsproduktet:

    G^* J G = J.

Da

    E_x -> G E_x

gir

    F'_x
      =
    -(GE_x)^* J (GE_x)
      =
    -E_x^* G^* J G E_x
      =
    F_x.

Dermed er den lokale korrelasjonsoperatoren invariant under lokal ombeskrivelse av responsekanalen.

Dette er akkurat den typen GTRCM-gauge vi ønsker:
- den lokale basisen er representasjon;
- den virksomme korrelasjonsoperatoren overlever.

---

## 4. Eksakt n=1-kontroll

Fil:
`experiments/eik/history_hilbert_to_cfs_local_operator.py`

Valgt:
- `H=R^3`;
- `S=R^(1,1)`;
- `J=diag(1,-1)`;
- tre forskjellige eksakte evalueringsmatriser.

Resultatene:

### x0
    F0 = diag(-1,+1,0)
    spectrum = {-1,+1,0}

### x1
    spectrum = {-sqrt(3), +sqrt(3), 0}

### x2
    spectrum = {-sqrt(3), +sqrt(3), 0}

Alle:
- rank 2;
- inertia = (1 positive, 1 negative, 1 zero).

En ikke-triviell rasjonal O(1,1)-ramme

    G = [[5/3,4/3],
         [4/3,5/3]]

oppfyller eksakt

    G^T J G = J

og gir for alle tre lokale evalueringer

    F(GE)=F(E).

Greg: PASS.  
Wolfram: uavhengig kontroll av alle tre spektra, `G^TJG=J` og gauge-invarians.

---

## 5. Diskret universal measure som pushforward

Hvis det finnes en fysisk vekting av lokale evalueringskontekster

    mu(x),

kan man representasjonelt pushe den fram gjennom

    x_context -> F_x

og få en positiv measure på operatorrommet.

I toyen brukes bare tre like vekter 1/3. De er **valgt REP**, ikke generert.

Dette viser konstruksjonsmuligheten:

    fysisk lokale responsekontekster
      ->
    gauge-invariante lokale korrelasjonsoperatorer
      ->
    positive operator-measure.

Det betyr ikke at naturens faktiske universal measure er utledet.

---

## 6. Forholdet til CFS

CFS bruker nettopp lokale korrelasjonsoperatorer av typen

    x = -Psi(x)^* Psi(x)

i sitt spin-space-apparat, med finite-rank/signature-begrensning.

Eik R10 hevder ikke akademisk nyhet. Resultatet er at denne standardkonstruksjonen passer svært rent som **nedstrøms representasjon av GTRCMs lokale «for noe»-respons**:

- historie/response kommer først i GTRCM-representasjonen;
- den lokale individuasjonen er en evalueringskontakt;
- operatoren er korrelasjonssammendraget;
- lokal frame gauge forsvinner automatisk.

---

## 7. Det nye smale gapet

R10 genererer ikke:

- hvorfor lokal response har en indefinit form;
- hvorfor signaturen er akkurat (n,n);
- spin-dimensjon n;
- hvilke evalueringskontekster som faktisk eksisterer;
- universal measure;
- causal action / actualization.

Det neste spørsmålet er derfor ikke lenger «hvor kommer operatorene fra?», men:

> Kan en indefinit lokal responsform genereres fra GTRCMs toveis virksomhet / kilde–mottaker-asymmetri uten å importere Dirac/Lorentz-signaturen?

Dette må holdes adskilt fra spacetime-Lorentz-signaturen; de to er ikke automatisk samme matematisk objekt.

**Bevar pilene.**
