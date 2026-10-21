# GTRCM — Selvmodifiserende mekanisk grense fra lokal relasjonering

**21. oktober 2026 — REP / DER / NEG / OPEN.** Fortsetter [lokal restvirkning](2026-10-21-local-refractory-emergence.md), [regimebro](2026-10-21-regime-bridge-viability.md) og [trygg prøving](2026-10-21-relata-safe-probes.md). Alle påstander er modellbetingede. Her finnes ingen utledning av mekanikk, energi, fenomenal erfaring eller P0/D0 fra minimal relasjonering.

## 1. Ingen ferdig grammatisk veto-instruksjon

To lokalt samvirkende prosesser: en kraftbegrenset driver (maksimal kraft F>0, ønsket full slaglengde x=1) og en elastisk kobling med oppsamlet rest s>=0 og stivhet k>0. Motkraften ved slagkoordinat 0<=x<=1 er

    f(x)=k(s+x).

En hendelse 1 betyr at slaget *faktisk fullføres*. Fullføring er mulig iff k(s+1)<=F. Uten fullføring når den elastiske delbevegelsen maksimalt

    x_max = clip(F/k-s, 0, 1).

Hvis et delslag reverseres elastisk uten skade, kan et mislykket forsøk være ikke-fatalt, uten separat logisk «veto». Men maks-kraft, elastisitet, et eventuelt retursignal og trygg retraksjon er fortsatt **ANTAKELSER**; en virkelig kontakt kan sprekke, skade organiseringen eller mangle måling.

Ved fullført 1 settes rest s'=1; ved realisert 0 blir s' = lambda*s, 0<lambda<1. En fullført 1 resetter lokalt remanent spor; nødvendig arbeid til å endre s må inngå i fysisk ressursregnskap, ikke skapes gratis. Forsøk uten fullføring skaper ingen 1 og resetter ikke s. Hvis hvert tilbud/ventesteg der ingen 1 fullføres også teller som 0, avtar s gjennom det steget; dette spesifiseres separat fra kostnaden ved et delslag.

Etter j null-hendelser siden siste fullførte 1: s=lambda^j. Dermed

    m(k)=min{j>=0 : k(1+lambda^j)<=F}

(for k<F) og ingen endelig m for k>=F. For 0<k<F:

    m(k)=max(0, ceil[ln(F/k-1)/ln(lambda)]).

For m>=1 forekommer den effektive grammatikken m iff

    F/(1+lambda^(m-1)) < k <= F/(1+lambda^m).

Dette er en **DER** av diskrete operative klasser fra valgt kontinuerlig lokal kraftbalanse, ikke fundamental kvantisering. Hvis A uavhengig forbyr «11», er totalt m_eff=max(1,m(k)).

## 2. Hendelsesdrevet forsterkning — ingen målverdi m lagt inn

La en fullført 1 forsterke lokal stivhet etter

    k_(n+1)=k_n+eta*(K-k_n),   0<eta<1.

Ingen forsterkning ved avvist forsøk; n teller antall *fullførte* 1-hendelser, ikke universell tid. Løsning:

    k_n=K-(K-k0)*(1-eta)^n.

Eksakt eksempel F=3, lambda=1/2, k0=9/5, K=5/2, eta=1/10:

    k_n=5/2-(7/10)*(9/10)^n.

- n=0..3 gir m=1 (k_3=1.9897).
- n=4..18 gir m=2 (k_4=2.04073).
- n>=19 gir m=3 (k_19≈2.40544038), med k→2.5.
- Tersklene k=2 og k=12/5 ble **ikke** lagt inn i forsterkningsregelen; de følger av lokal kraftgrense og restitusjon.

Ved n=4 og s=1/2 er x_max≈0.97006218: foreslått 1 fullføres ikke etter bare én 0. Ved n=19 og s=1/4 blir x_max≈0.99717288: foreslått 1 fullføres ikke etter bare to 0-er.

## 3. Kontroll av grammatikk med faktiske delhendelser

[Reproduksjonskoden](../experiments/relata_safe_probes/mechanical_boundary.py) enumererer alle ord av lengde 0..14 for hver av k=9/5 (m1), 11/5 (m2), 5/2 (m3), altså **98 301** testede ord, og sammenligner mekanisk fullføring ved hvert symbol med *uavhengig* avstandsregel mellom 1-hendelser. Ingen avvik. Det kontrollerer frossen k, ikke en påstand om at samme faste DFA beskriver hele læringsforløpet.

**Negativt resultat:** Et regime klassifisert bare ved nåværende m er ikke nødvendigvis en korrekt tilstandskvotient for adaptiv k. Start med s=1 og k=1.8 versus k=1.87; begge har m=1. Utfør (0001)^3, som er kompatibelt for begge; da blir k henholdsvis k_3=1.9897 og k_4=2.04073. Fortsettelsen 01 aksepteres i første og avvises i andre. Nåværende frossen-m er altså utilstrekkelig for arbitrært lange framtidige videreføringer når k selv lærer.

## 4. Et beskyttelsesregime kan ødelegge aktiv lukning

Hvis K=F og k0<F, nærmer k_n seg F nedenfra og

    theta_n = F/k_n-1
            = Delta0*(1-eta)^n / [F-Delta0*(1-eta)^n].

Dermed er m_n asymptotisk lineært voksende i antall fullførte 1-er:

    m_n / n -> ln[1/(1-eta)] / ln[1/lambda].

Med eta=0.1 og lambda=0.5 er vekstraten ≈0.152 per vellykket 1. Når lager B er endelig og hver null koster d>0, blir m_n en gang større enn floor((B-rmin)/d). Organiseringen kan da ikke lenger generere en ressursgivende 1 innenfor reservegrensen dersom andre forsyningskanaler mangler. For F=K=3, k0=1.8 og eta=.1 øker m til 4 etter **13** fullførte 1-er. Med B=4,rmin=d=1 er m4 utenfor mulig reservekapasitet, selv om R>=5 kunne ha balansert en full syklus hvis lageret var større.

Hvis K>F, finnes endog endelig n med k_n>=F. For K=3.2, F=3, k0=1.8, eta=.1 skjer det etter **19** fullførte 1-er; deretter kan ingen ny 1 fullføres etter et endelig antall 0-er. Dette er opphør av *1-aktivitet*, ikke bevis for at absolutt all relasjonering stanser: en evig følge av 0 kan fremdeles være kompatibel uten en positiv kostnad eller et positivt aktivitetskrav.

**NEG:** Mer styrket grense og flere operative historietilstander er ikke monotont mer persistens.

## 5. Tilbakekoblet, *selvregulert* grense i en annen modell

For å motvirke ubegrenset stivning legger vi til lokal avspenning mot k_base, og antar at tilbud om 1 kommer med Bernoulli-sannsynlighet p, hver gang ingen 1 fullføres skjer en restitusjon (0). For *frosset k* med påkrevd avstand m er akseptert hendelsesrate via fornyelsesregning

    f_m = p/(1+m*p).

Ved liten læringshastighet eta og relaksasjon delta kan man bruke en **adiabatisk middelverdimodell**

    dk/dn ≈ eta*f_m(k)*(K-k) - delta*(k-k_base).

Dette er ikke en eksakt autonom ODE for den stokastiske mikrodynamikken når k endrer seg i hvert steg.

Med F=3,lambda=1/2,p=1/2,K=5/2,k_base=9/5,eta=1/100,delta=7/1000 ligger terskelen mellom m1/m2 ved k_c=F/(1+lambda)=2. Vekstratene er

    G_1(k_c)=1/3750 > 0,
    G_2(k_c)=-3/20000 < 0.

En hel parameterregion med G_1(k_c)>0>G_2(k_c) har innadvendte strømmer. I den idealiserte Filippov-inntolkningen blir k_c en tiltrekkende glideovergang, ikke en entydig klassisk ODE-løsning med vanlig diskontinuerlig høyreside.

Separat grenlikevekter er k_1*=314/155≈2.025806 (>2 og derfor utenfor m1-grenen) og k_2*=377/190≈1.984211 (<2 og derfor utenfor m2-grenen). Betingelsen for generell tiltrekning til k_c er

    eta*f_2*(K-k_c) < delta*(k_c-k_base)
                     < eta*f_1*(K-k_c),

når k_base<k_c<K. Dette krever IKKE at man programmerer et mål «m=2», men parameterne velges slik at grensedynamikken gjør k_c tiltrekkende.

Gjennomsnittlig hendelsesrate som balanserer drift ved grensen:

    f_eff=delta*(k_c-k_base)/[eta*(K-k_c)]=7/25=0.28.

Mixingbrøk i m1-grenen ved den idealiserte stykkevise grensen:

    q=(f_eff-f_2)/(f_1-f_2)=9/25=0.36.

Etter 100000 burn-in og 100000 målesteg i den **deterministiske diskrete middelverdimodellen** var k∈[1.999850666,2.000266591], og andelen m1 var ≈0.36126. Dette er en tallkontroll, ikke et bevis for statistisk persistens.

I en separat seeded stokastisk mikromodell med 300000 målesteg var k omkring 2 med større svingninger og observert aksepteringsrate ≈0.27814. Svingningene illustrerer at mean-field sliding ikke er et perfekt virkeliggjort, støyfritt punkt.

## 6. Prøvetilgang, oppløsning, og arbeid

Når et tilbudt 1-slag stopper ved x_max<1, kan slaglengden gi et tilgjengelig signal. Et helt elastisk delslag krever midlertidig arbeid

    ΔU=k[s*x_max+x_max^2/2],

som *kan* gjenvinnes ved reversibel retraksjon. Positiv netto probe-kostnad c eller måleenergi følger ikke av denne ligningen alene; friksjon, sensor og eventuell restdeformasjon må spesifiseres.

Nær terskel k_c=2, s=1/2 får vi for k>2:

    Δx = 1 - x_max = 3/2 - 3/k -> 0 når k↓2.

Hvis en sensor måler slaglengde med ukjent feil inntil ±epsilon, er fullført kontra ufullført slag robust separerbare ved en enkelt måling bare når Δx>2epsilon. Ingen fast epsilon>0 garanterer slik klassifikasjon vilkårlig nær terskelen. Ved n=4 er Δx≈0.0299378, så epsilon<0.0149689 er nødvendig i denne binære sammenligningen. Ved n=19 etter to nuller er Δx≈0.00282712, så epsilon<0.00141356.

En annen fysisk grensesensor (f.eks. latch) kan gjøre utfallet diskré avlesbart. Den må da modelleres som faktisk kobling, ikke utledes fra idealisert slaglengdemåling.

## 7. Negative resultater og nye tester

- Et *passivt* kraftbegrenset delslag kan blokkere fullføringen uten en ekstra logisk veto-maskin; men det beviser IKKE at den lokale grensen oppsto fra P0/D0. Mekanikk, kraftgrense, materialminne og oppdatering er antatt.
- Et brått effektivt «NEI» krever et faktisk eksklusjons- eller fullføringskriterium. Hvis fullføring bare har en glatt sannsynlighet 0<P<1 ved alle endelige parametre, er uønskede ord ikke strengt utelukket; de er bare sjeldne.
- Forsterkning kan produsere funksjonell beskyttelse og deretter fysisk lockout av 1-aktivitet.
- Frossen DFA-klassing gir ikke nødvendigvis operative ekvivalenser i selvmodifiserende dynamikk; historiespor i k kan være framtidsvirksomme.
- Å ha en mekanisk blokkering betyr ikke å kunne lære av den; en tilgjengelig, tilstrekkelig presis og ikke-fatal feedbackkanal må påvises.
- Positiv nominell hendelsesrate i Bernoulli-modellen garanterer ikke ubegrenset overlevelse med endelig ressurslager og positive kostnader: lange perioder uten 1 oppstår nesten sikkert.
- **OPEN:** Utled lokal compliance, sensorisk tilbakesignal og stivhetsendring fra lavere-nivå relasjonering uten å velge ønsket grense på forhånd.
- **OPEN:** Hvilken invariant markerer historisk individuert lukning gjennom et endogent regimebytte, og hva skjer under forgrening/sammenslåing?

Kjør: \`python3 experiments/relata_safe_probes/mechanical_boundary.py\`. Reproduksjon er lokal/finite eller statistisk illustrasjon, ikke uavhengig fysisk evidens, og heller ikke automatisk bevis på subjektivitet.
