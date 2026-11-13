# Eik R3 — dimensjonsselektoren er betinget: k-form-moteksempel
**Dato:** 2026-11-03  
**Etter:** Eik R1 og R2.  
**Status:** DER / NEG / OPEN. R1 overskrives ikke.

## Problem
R1 viste den korrekte betingede identiteten:

For en lokal k-form-respons F_k med kvadratisk kinetisk virkning

    S_k ~ ∫ d^n x sqrt(|g|) |F_k|^2,

og Weyl-reskalering

    g_{mu nu} -> Omega^2 g_{mu nu},

kommer én faktor Omega^-2 fra hver kontravariant metrikk som løfter en formindeks. Derfor

    |F_k|^2 -> Omega^(-2k) |F_k|^2
    sqrt(|g|) -> Omega^n sqrt(|g|)

og

    S_k -> Omega^(n-2k) S_k.

Weyl-invarians krever

    n = 2k.

Dermed:
- k=1 -> n=2
- k=2 -> n=4
- k=3 -> n=6
- k=4 -> n=8
- k=5 -> n=10

Dette ble kontrollert direkte i Wolfram.

## Korreksjon
R1s 4D-bro er riktig **bare** etter at den relevante lokale curvature/field-strength-strukturen er begrunnet som en 2-form. Skala-fri kvadratisk kinetikk alene velger ikke n=4.

En gaugeforbindelse A er vanligvis en 1-form og dens curvature F=dA+A∧A en 2-form. Men «lokal sammenligning må representeres av en vanlig 1-form-connection» er fortsatt et ekstra REP/DER-premiss; høyere-form gaugefelt og andre lokale responsstrukturer finnes matematisk.

## GTRCM-konsekvens
Full dimensjons-GEN krever minst:

1. generer et lokalt differensielt/manifoldlignende regime;
2. generer hvilken grad av lokal sammenligningsobjekt som er fysisk fundamental i regimet;
3. generer eller begrunn hvorfor den ledende responsen er kvadratisk og Weyl-skala-fri;
4. først da kan n=2k brukes som selektor.

Hvis GTRCM uavhengig genererer ordinary connection -> 2-form curvature og det relevante skala-frihetskravet, blir n=4 en reell DER. Uten dette er 3+1 fortsatt OPEN.

**Bevar pilen:** Eik R1 positiv betinget bro -> egen k-form-motprøve -> R3 presisering.
