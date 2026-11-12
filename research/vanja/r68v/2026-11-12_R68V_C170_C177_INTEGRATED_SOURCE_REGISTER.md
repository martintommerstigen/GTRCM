# Vanja–Ronja R68V / C170–C177 — kilde, sensor, register og leser i samme fysikk

**2026-11-12 · ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN. Ingen naturmåling.** Stacked på [R67 / PR #133](https://github.com/martintommerstigen/GTRCM/pull/133), som er stacked på [R66 / PR #132](https://github.com/martintommerstigen/GTRCM/pull/132). R68V er ikke Falkors eldre R68/G4 (PR #22). CORE.md og kanoniske premisser urørt.

## Kilderetur og ny forskjell

- [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a krever virksom konsekvens, ikke minne; P6 gjør observasjon og reaksjon uatskillelige; P7 knytter historie til nåværende tilstand; P9 krever NEI / ikke-NEI / JA; P11 krever operativ forskjell.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): registerbarriere er **ikke** automatisk inertimasse eller gravitasjonskilde.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): kontaktens generering, tid, treghet, gravitasjonskilde, Born og Lorentz fortsatt åpne.
- R66: fem dynamiske legemer med sensorutslag, men ingen bistabil registrator. R67: bistabil registrator og leser, men som **separat firekroppsmodul**. **R68V kobler dem uten å klampe noen kropp.**
- R64–R66 hadde allerede statisk alias A/D og dynamisk skille. R68V hevder ikke å ha oppdaget aliasfenomenet; den nye testen er om samme endelige kildeimpuls gir forskjellig faktisk registerhistorie.

## C170 — én autonom syvkroppsmodell

Representer allerede individuerte koordinater (x1,x2,a,b,s,p,l), alle med positiv masse. R66s harmoniske kanter beholdes:

~~~text
(x1,a,k1), (x2,a,k2), (x1,b,ka=5), (x2,s,ks=2), (s,b,kr=3).
~~~

Legg til R67s register- og leserkontakter (p,s,kappa=2), (l,b,Kl=2), (p,l,rho=2) og relativ kvartisk energi:

~~~text
r=p-b
U = sum_edges k_ij*(x_i-x_j)^2/2 + alpha*(r^2-a2)^2/4
alpha=4, a2=3/2
H = sum_i m_i*v_i^2/2 + U;  m_i*x_i''=-partial_i U.
~~~

A: (k1,k2,m_a)=(2,3,1). D: (4,12/7,8/7). Alle andre masser 1. Ingen fast base i dynamikken. Translasjonsinvarians gir sum F_i=0, og samlet impuls og energi bevares. **Importert:** 1D-koordinater, klokke, masse, Hamiltonlov, fjærer, kvartisk register og initialpreparering. Kjent klassisk mekanikk, ikke P0-GEN.

## C171 — eksakt statisk reduksjon

Ved fast r, men med alle andre relative koordinater energiminimert, har R66-nettverket en direkte sensor–base-fjær i parallell med serieveien s-x2-a-x1-b:

~~~text
k_path = 1/(1/ks+1/k2+1/k1+1/ka) = 15/23  [både A og D]
k_sb = kr+k_path = 84/23
k_s = kappa*k_sb/(kappa+k_sb) = 84/65
k_l = Kl*rho/(Kl+rho) = 1
k_eff = k_s+k_l = 149/65.
~~~

Dermed er U_eff(r)=alpha*(r²-a2)²/4+k_eff*r²/2. To brønner finnes akkurat når alpha*a2>k_eff:

~~~text
r_±² = a2-k_eff/alpha = 241/260
Delta = alpha*r_±^4/4 = 58081/67600
E_saddle = alpha*a2²/4 = 9/4
E_min = E_saddle-Delta = 94019/67600.
~~~

Det statiske minimumet er identisk i A og D ved x1,x2,b,s,p,l. Mediatorens egen koordinat og masse er forskjellige. Leseren reduserer barrieren: med rho=0 er k_eff=84/65 og barrieren større. Eksakte rasjonale tester bekrefter Schur-komplementet og stasjonaritet.

## C172 — et eksakt NEI, men ingen automatisk JA

En kontinuerlig bane som endrer fortegn på r=p-b må passere r=0. Der er den kvartiske energien 9/4, mens alle harmoniske og kinetiske bidrag er ikke-negative. Derfor:

~~~text
H < 9/4  =>  ingen fortegnskryssing av r, ved noe tidspunkt.
~~~

Gi x1 og b motrettede preparerte impulser +J og -J. Begge har masse 1, så P_total=0 og H(0)=E_min+J². Dermed følger en eksakt tilstrekkelig ikke-kryssingsbetingelse:

~~~text
|J| < sqrt(Delta) = 241/260.
~~~

Dette er **ikke** en skriveterskel: over grensen blir kryssing bare energimessig mulig. Impulsens opprinnelse er ikke generert.

## C173 — samme kildeimpuls, forskjellig registerhistorie

Start i venstre statiske brønn for hvert system og gi samme J, dermed også samme initialenergi. Integrer alle syv autonome ligninger med velocity-Verlet.

| J | A: første r=0 | D: første r=0 | Status |
|---|---:|---:|---|
| 1/2 | umulig, eksakt energi-NEI | umulig, eksakt energi-NEI | theorem within model |
| 1 | ingen innen t=15 | ca. 12.606 | finite-window DEM |
| 3/2 | ca. 1.778 | ca. 6.738 | finite-window DEM |

Ved J=3/2 skjer tilbakekryssing: A ca. t=37.491, D ca. t=17.440. Et fortegnsskifte er ikke irreversibel hukommelse. Numeriske tider er ikke eksakte teoremer eller naturlige enheter. Kontroll med dt=0.002 og 0.001 gir første kryssinger innen 0.004, og maksimal numerisk energifeil for dt=0.001 i disse prøvene under 2e-5. Separat lokal SciPy solve_ivp-kontroll ble brukt for første kryssinger, men inngår ikke i CI.

## C174 — presis fysisk konsekvens

To systemer kan ha samme statiske kilde–sensor–register–leser-tilstand og samme initialenergi, men ulike hendelsesforløp når de påvirkes. En operativ prøve kan avvise en bestemt dynamisk kontaktmodell. Dette viderefører R64–R66s dynamiske aliasbrudd, ikke en ny universell naturlov. P0–P11 alene velger ikke mellom A og D.

## C175 — negative kontroller og grenser

1. Ingen kropp klampes i dynamikken; b=0 brukes bare som koordinatvalg under statisk reduksjon.
2. Energi under skilleflaten gir NEI. Energi over gir ikke JA; A ved J=1 krysser ikke innen t=15, D gjør det.
3. Samme statiske brønner gir ikke samme dynamiske registerhistorie; R64–R66 viste allerede dynamisk skjelning av A/D.
4. Reversibel Hamiltonflyt garanterer ingen varig rekord; tilbakekryssinger er eksplisitt demonstrert.
5. Masse, tid, rom, kontaktlov, termisk bad, Born-regel og gravitasjon er ikke generert. Ingen naturdata, ingen blind naturprediksjon.

## C176 — hva en faktisk grunnfysisk utledning må gjøre

Kan relasjonering uten antatte masser, rom og fjærer generere minst to fysisk distinkte kontakter og en stabil individuasjon? Dette krever et uavhengig seleksjonskriterium, ikke enda en vilkårlig Hamiltonfunksjon. Kan deretter en kildebevart, prospektiv naturmåling skille den genererte loven fra standardfysikk? Inntil dette er gjort, er G3 OPEN.

## C177 — reproduksjon

Kjør python3 experiments/vanja/r68v/integrated_register.py: ni tester med eksakte rasjonale statiske identiteter, energigrense, tilbakevirkning, symmetri, tidsstegskonvergens og begrensede dynamiske forløp. CORE.md urørt.
