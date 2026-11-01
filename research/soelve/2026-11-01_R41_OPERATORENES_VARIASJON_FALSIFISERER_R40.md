# R41 · første kontroll: R40 er ikke et ekte stasjonært CFS-operatorpar

**Dato 2026-11-01 · NEG / DER · interim-funn lagret mens arbeidet pågår.**  
Kilde: CFS' egne Euler–Lagrange- og jet-betingelser https://causal-fermion-system.com/theory/math/el-equations/ , og R40s to-støtte-konstruksjon på denne grenen. Dette er en endelig-dimensjonal kontroll, ikke ny generell CFS-fysikk.

R40 minimerte \(\mathcal S(\lambda)=\lambda^2 L(x,x)+(1-\lambda)^2 L(y,y)+2\lambda(1-\lambda)L(x,y)\) i **bare én skalar vektdimensjon**, med \(\lambda_*=21515/222121\), \(\mathcal T(\lambda_*)\approx1.1029385900<2\). Dette må testes også mot fysisk tillatte variasjoner av selve de lokale korrelasjonene.

Hold \(\lambda=\lambda_*\) og \(x=\operatorname{diag}(2,-1,0)\) fast. Bevar spektrum, rang, spor og hermitisitet til \(y=F_3 \operatorname{diag}(101/100,-1/100,0)F_3^\dagger\) ved den reelle unitære familiesammenføyningen \(y(t)=e^{tK}y e^{-tK}\), \(K_{01}=1,K_{10}=-1\), ellers null. I et åpent område rundt \(t=0\) er \(xy(t)\) TIMELIKE og de to ikke-null egenverdiene positive. Da er CFS' virkelige \(L(x,y(t))=\Delta(t)/2\), med \(\Delta=2\operatorname{Tr}[(xy)^2]-\operatorname{Tr}(xy)^2\).

Eksakt algebra på uforstyrret \(y\) gir

    d/dt Tr[x y(t)]|0 = 203/100,
    d/dt L(x,y(t))|0 = 203/300,
    d/dt S(rho_{lambda*,t})|0
          = 2 lambda*(1-lambda*) (203/300)
          = 87615573227/740066079615
          ≈ 0.11838885153685155 != 0.

Dermed senker negativt t virkelig CFS-virkningen, mens volum, integrert trace, de lokale signaturer og boundedness T<=2 bevares for tilstrekkelig liten endring (T har stor margin). **R40 er IKKE stasjonært når støtteoperatorene får variere; dette er en avgjørende NEG-korreksjon til enhver påstand om en fullt selvkonsistent CFS-løsning.**

Eksempel med nøyaktig rasjonal unitær parameter q=-1/1000, cos=(1-q²)/(1+q²), sin=2q/(1+q²) (tilsvarer t≈2q): numerisk diagnostikk S≈0.47365404798878 < S(0)≈0.47388938301396, T≈1.10246791997274<2; paret er fortsatt timelike, og C≈0.5888925634 !=0. De fulle eksakte rasjonale kontroller og testfiler publiseres separat. For større q kan spektrum gå over til spacelike, og da MÅ den genuine CFS-Lagrangian bruke absoluttverdier, ikke blindt Delta/2.

**Logisk forskjell:** Dette bryter R40s valgte operator-konfigurasjons stasjonaritet, IKKE CFS' lov, og IKKE tidligere R39s H2-rangsperre. Det viser hva GTRCM P1a/P6 pålegger: også instrumentets endringsmuligheter må være del av vurderingen, ikke bare bidragsvekten.
