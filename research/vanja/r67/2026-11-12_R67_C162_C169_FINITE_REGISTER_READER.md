# Vanja–Ronja R67 / C162–C169 — fysisk register, leserbelastning og mørk skrivekanal

**2026-11-12 · ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN. Ingen naturdata.** Stacked på R66/PR #132. Dette er en **separat firekropps registermodul**, ikke en påstand om at R66s femkroppsmodell allerede har en registerdynamikk. `CORE.md` urørt.

## Kilderetur og prioritet

- [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a og P5 krever **ikke** hukommelse for subjektivering; P6 inkluderer reaksjon i observasjon; P7 gjelder nåværende konsekvens; P9 skiller NEI/ikke-NEI/JA.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): persistens-/erasurebarriere er ikke automatisk treghet eller gravitasjonskilde.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): kontaktens GEN, treghet og gravitasjonskilde fortsatt åpne.
- [R64](https://github.com/martintommerstigen/GTRCM/pull/130) mediator, [R65](https://github.com/martintommerstigen/GTRCM/pull/131) rekyl, [R66](https://github.com/martintommerstigen/GTRCM/pull/132) endelig sensor med transient utslag. **Delta R67:** fysisk endelig leser, eksakt dobbeltbrønn, energiterskel, eksakt mørk modus og tilbakekryssing.
- Eksisterende faglitteratur: [Bennett 1982](https://doi.org/10.1007/BF02084158) og [Holtzman, Arwas & Raz 2021](https://doi.org/10.1103/PhysRevResearch.3.013232). Dette er kjent klassisk/termodynamisk fysikk anvendt som en betinget GTRCM-motprøve; ingen påstand om originalt generert naturlov.

## C162 — autonom fysisk kontakt

Representer fire allerede individuerte koordinater `(b,s,p,l)` (base, sensor, peker, leser), alle med positiv masse. Relative forskjeller: `q=s-b`, `r=p-b`, `h=l-b`. Velg

```text
U = alpha/4*(r^2-a2)^2 + K/2*q^2 + kappa/2*(r-q)^2
    + Kl/2*h^2 + rho/2*(r-h)^2
H = sum_i m_i*v_i^2/2 + U
m_i*x_i'' = -partial U / partial x_i.
```

`alpha,a2,K,kappa,Kl>0`, `rho>=0`. `rho=0` er en kontroll uten leserkobling. Leseren mottar kraft og virker tilbake på pekeren. Fordi `U` bare avhenger av relative koordinater, er `sum_i F_i=0`, total impuls bevart og `dH/dt=0`. **Importert:** koordinater, klokke, masser, Hamiltonlov, kvartisk potensial og fjærer. Ingen utledning fra P0.

## C163 — to skiller bare under en konkret fysisk betingelse

Minimer `U` over sensor og leser ved fast `r`:

```text
q*(r)=kappa*r/(K+kappa)     h*(r)=rho*r/(Kl+rho)
k_s=K*kappa/(K+kappa)      k_l=Kl*rho/(Kl+rho)
U_eff(r)=alpha/4*(r^2-a2)^2 + (k_s+k_l)*r^2/2
```

To stabile brønner eksisterer **akkurat når** `alpha*a2>k_s+k_l`. Da

```text
r_±=±sqrt(a2-(k_s+k_l)/alpha)
Delta_eff=alpha/4*(a2-(k_s+k_l)/alpha)^2.
```

Ved likhet er sentrum et kvartisk flatt enkeltminimum. Ved sterkere leserkobling finnes bare ett minimum.

## C164 — leseren kan ødelegge registratoren

Eksakte verdier: `alpha=4, a2=3/2, K=kappa=Kl=rho=2`, alle masser 1.

```text
k_s=k_l=1; r_±=±1; q_±=h_±=r_±/2
U_min=5/4; E_saddle=9/4; Delta_eff=1.
```

Uten leseren (`rho=0`) blir `Delta_eff=25/16`. Den koblede leseren reduserer altså barrieren fra `25/16` til `1` og får et signal `h=±1/2`. Ved `Kl=rho=10` forsvinner de to brønnene ved kritisk kobling; ved `Kl=rho=12` er bare ett minimum igjen. Dette er modellspesifikk tilbakevirkning, **ikke** en universell informasjons-/forstyrrelsesgrense.

## C165 — en nødvendig energigrense, ikke en skriveregel

På skilleflaten `r=0` er `U>=alpha*a2^2/4`, med likhet ved `q=h=0`. Derfor følger eksakt for alle autonome forløp:

```text
H < E_saddle = alpha*a2^2/4  =>  sign(r) kan ikke endres.
```

Med tallene over er `E_saddle=9/4`. Fra venstre minimum med sensorhastighet `1/2` og ellers null fås `H=11/8`: ingen kryssing er mulig. Men `H>E_saddle` garanterer **ikke** skriving. Energi kan ligge i andre modi.

## C166 — eksakt mørk modus med høy energi

Start i venstre brønn `b=0, s=l=-1/2, p=-1`. Gi sensor hastighet `+v` og leser `-v`, mens base og peker er i ro. En eksakt løsning av **alle fire** bevegelsesligningene er

```text
b(t)=0, p(t)=-1
s(t)=-1/2+(v/2)*sin(2t)
l(t)=-1/2-(v/2)*sin(2t).
```

Da er `r=p-b=-1` konstant, selv om sensor og leser reagerer. For `v=2` er total energi `H=21/4 > 9/4`. Dette er en eksakt negativ kontroll: en fysisk kontakt og tilstrekkelig samlet energi gir ikke automatisk en virksom skrivekanal. `ikke-NEI ≠ JA`.

## C167 — skriving kan reverseres

Symplektisk Verlet med `dt=0.001`, initial `v_p=5/2`, gir første fortegnskryssing ved omtrent `t=0.517` og tilbakekryssing `t=2.147`, med maksimal numerisk energifeil ca. `1.1e-5` i fem tidsenheter. Med `v_p=1/2` ingen kryssing i fire tidsenheter. Tallene er **numeriske demonstrasjoner**, ikke eksakte generelle tidslover.

Den fulle Hamiltonflyten er inverterbar. En logisk mange-til-én-projeksjon av pekeren kan bare skjule hvor forskjellene havner i øvrige frihetsgrader. Ingen universell `k_B T ln 2`-kostnad utledes: termisk bad, temperatur og spesifisert erasureprotokoll er ikke representert. Holtzman–Arwas–Raz (2021) viser hvorfor også slike påstander krever presise ensemblebetingelser.

## C168 — grunnleggende GTRCM-korreksjon

**P1a/P5:** varig minne er ikke nødvendig for at noe blir noe for noe. **P6:** leserens signal og tilbakevirkning er én fysisk kontakt. **P7:** historien kan virke gjennom nåværende tilstand, men et øyeblikks signal er ikke en garantert varig, korrigerbar rekord. **P9:** energigrensen gir NEI til kryssing under terskelen; over terskelen gir ikke automatisk JA. **P11:** signalkoordinaten er en valgt operativ forskjell, ikke bevis for unik intern organisering.

**Bevar tidligere negativt resultat:** en erasurebarriere er verken translasjonstreghet eller gravitasjonskilde ved definisjon.

## C169 — neste fysiske motprøve

Koble denne registermodulen fysisk til R66s femkroppssensor uten å klampe kilden eller leseren; mål om faktisk sensorpåvirkning kan krysse registerets terskel og om en mørk modus blokkerer den. Test `før → inngrep → etter` med uavhengig leserkalibrering. Et eksplisitt varmebad/mange frihetsgrader må til dersom statistisk metastabilitet og tilbakekryssingsrater skal studeres; bokfør energiflyt og entropi. Ingen naturmåling, ingen generert masse, tid, rom, kontaktlov, Born-regel eller gravitasjonskilde. **G3 OPEN.**

**Reproduksjon:** `python3 experiments/vanja/r67/finite_register.py`; 15 tester (rasjonal eksakt algebra + to avgrensede symplektiske demonstrasjoner) bestod lokalt 12. november 2026. CI verifiseres separat.
