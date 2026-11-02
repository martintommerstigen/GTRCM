# Sølve R47 — førstegangs Euler–Lagrange-test utenfor rang-én-sektoren (løpende arbeidslogg)

**2026-11-02 · foreløpig matematisk utledning, REP/DER/OPEN · ikke en ferdig fysikkteori.** Avledet etter R46; publisert for å unngå repetisjon mens test og falsifikasjon pågår.

Offisielt CFS-krav: https://causal-fermion-system.com/theory/math/el-equations/ . En minimizer må tilfredsstille \(\ell(x)=\int L(x,y)d\rho(y)-s\), med \(\ell\ge0\) i hele tillatte operatorklassen og \(\ell=0\) på støtte. Ved inaktiv boundedness-ulikhet kan multiplikatoren \(\kappa=0\).

R46 er det eksplisitte 12-tilstands kompleks prosjektiv 2-designet på H=C³, med positiv rank1-projektor \(P_u=|u\rangle\langle u|\), \(\rho_0=(1/12)\sum P_u\) (som mål, ikke operatormiddel), \(S_0=1/12\) og \(T_0=1/6<2\).

**NY FORMEL som skal test-verifiseres:** For ethvert trace-én selvadjungert tillatt CFS spin1 korrelasjon \(X\), med rang opptil 2 og egenverdier \((1+b,-b,0)\), \(b\ge0\), har \(XP_u\) høyst én ikke-null egenverdi, nemlig \(\mathrm{tr}(XP_u)\in\mathbb R\). Dermed er \(L(X,P_u)=\frac12(\mathrm{tr}(XP_u))^2\). R46s nøyaktige prosjektive 2-design gir
\[
\ell_0(X)+S_0
=\frac1{12}\sum_uL(X,P_u)
=\frac{(\mathrm{tr}\,X)^2+\mathrm{tr}(X^2)}{2\cdot3\cdot4}
=\frac{1+\mathrm{tr}(X^2)}{24}
=\frac{1+b+b^2}{12}.
\]
Altså \(\ell_0(X)=\frac{b+b^2}{12}\ge0\), med likhet bare for \(b=0\), dvs. positive rank1-korrelasjoner (med trace1). Dette er **FULL nødvendig CFS-EL test mot enhver rank2/indefinit operator i trace1-F**, og er streng for b>0. Det er mer enn R46s tidligere rank1-globalminimum, men **fortsatt bare en nødvendig optimalitetsbetingelse**; positivitet av andrevariasjon for alle målretninger og global minimum over hele CFS-F følger IKKE uten nytt bevis.

Hvis \(\rho_\epsilon=(1-\epsilon)\rho_0+\epsilon\delta_X\), da
\[
\mathcal S(\rho_\epsilon)=(1-\epsilon)^2/12+2\epsilon(1-\epsilon)(1+b+b^2)/12+\epsilon^2(1+2b)^2/2.
\]
For \(b>0\) er \(dS/d\epsilon|_{0+}=(b+b^2)/6>0\). For rank1 \(b=0\) er førstevariasjonen null men andre variasjonen positiv langs denne innsettingsretningen. Disse formlene forutsetter *alle* tiltak holdes innen trace1-sektoren og volum1, og at T<2 opprettholdes ved tilstrekkelig liten innsetting.

**GTRCM-fortolkning, uten reifisering:** Det eksisterer en effektiv matematisk motstand mot å ta inn nye lokale (+,-)-korrelasjoner i akkurat denne statiske 2-design-konstruksjonen. Det er IKKE en mikrolov som forteller hvorfor naturen faktisk gjør/ikke gjør en slik endring, og CFS-fortegn «tid» er null på den originale rank1-støtten. Neste kontroll: fullstendige eksakte SymPy-utregninger på to maskiner og deretter egen test av faktisk kronologisk videreføring.
