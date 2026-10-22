# GTRCM — Sopp, dødelig risiko, kulturell proveniens og kollektiv differensiering

**22. oktober 2026. Status REP / DER / NEG / OPEN.** Videreføring av [trygg prøving og operativ individuasjon](2026-10-21-relata-safe-probes.md), [regimebro](2026-10-21-regime-bridge-viability.md), [kildeforskjell og isospektral levedyktighet](2026-10-21-competitive-boundary-and-source-alignment.md) og [dynamisk kapasitet](2026-10-22-adaptive-local-capacity-and-overlapping-closure.md).

**Empirisk motivasjon, ikke parameterkalibrering:** Papa (2025), *Cultural Transmission and Evolution of Mushroom Knowledge: Insights From Mycophobic Norway*, https://doi.org/10.1111/tops.70027, undersøkte 24 soppstimuli gjennom syv kjeder med åtte simulerte overføringsgenerasjoner. Spiselighets-/giftighetsklassifikasjoner ble bevart og konservatisert, mens detaljer om faktagrunnlag og opphav falt bort tidlig. Se også Bender & Oterhals (2025), https://doi.org/10.1111/tops.70011, om kulturell akkumulering og kunnskapstap. Dette dokumenterer **ikke** våre valgte numeriske sens/spesifisitet/kostnader og beviser ikke at sopp drev menneskelig intelligensevolusjon.

Ingen av disse beregningene er råd om soppidentifikasjon eller sanking. «Giftighet» er her en idealisert binær tilstandsvariabel for beregninger, ikke en ontologisk GTRCM-primitive.

## 1. Lokalt sosialt lært fareklasseskille (DER 49)

To mulige modellutfall X∈{T,S}, prior P(T)=1/20. Handling eat gir +G=+1 ved S, kostnad −D=−499 ved T; abstain gir 0. For betinget giftighetsanslag p blir eat bedre enn abstain iff

    (1−p)G−pD>0  <=>  p < pcrit=G/(G+D)=1/500.

En kilde avgir «advarsel» med sensitivitet s=9/10 og «ingen advarsel» for trygg mat med spesifisitet sigma=19/20. Etter én no-warning:

    P(T|0)= [p*(1−s)]/[p*(1−s)+(1−p)*sigma]
          ≈0.005509641873, større enn pcrit.

Etter to **betinget uavhengige, reelt separate** no-warning evidensveier:

    P(T|00)= [p*(1−s)^2]/[p*(1−s)^2+(1−p)*sigma²]
           ≈0.000582835495, mindre enn pcrit.

Samme mottaker med samme observerbare ordlyd velger dermed ulike handlinger avhengig av om det er to selvstendige evidensveier eller to identiske kopier av én kilde. Dette er *risikobetinget handlingsrepertoar* \Gamma_{epsilon}, ikke fysisk lovlig \Gamma[C] eller garanti for at mat er trygg. Faktisk individ kan fortsatt møte T etter to gode signaler.

## 2. Proveniens som operativ forskjell (DER 50)

Når to meldinger er **eksakte kopier** av samme opprinnelige vurdering, er de én betinget evidensobservasjon, ikke to. Posterioret blir 0.005509641873, ikke 0.000582835495.

La h være forhåndssannsynligheten for at begge ytringer har ett og samme opphav, ellers to uavhengige opphav. Sannsynligheten for *to no-warning ytringer* under T og S blir

    L_T(h)=h*(1−s)+(1−h)*(1−s)²
    L_S(h)=h*sigma+(1−h)*sigma²,

og posterior p_h=p*L_T/[p*L_T+(1−p)*L_S]. Den hypotetiske beslutningsgrensen p_h<1/500 er ekvivalent med

    h < 4863/17603 ≈0.2762597285.

Dette er matematisk nødvendig her: To identiske meldinger med usikker felles opprinnelse kan ha ulik operativ verdi under samme risikoaksept. Merknad: ekte kilders feil kan være delvis korrelerte også uten direkte kopiering; binær felles/selvstendig-mixtur er kun REP.

La E_r være uavhengige opprinnelige evidensrøtter. Ved n selvstendige no-warning røtter er posteriorodds

    O(T|E_1..E_n)=O(T) * [(1−s)/sigma]^n.

100 eksakte kopier av én rot tilsvarer n=1, ikke n=100. Hvis alle nye meldinger bygger utelukkende på én tidligere, Markovsk overført kilde X→M0→M1→..., krever databehandlingsulikheten

    I(X;M_{g+1}) <= I(X;M_g).

Flere kopier kan hjelpe å korrigere støy i *overføringen* av M0, men ikke gi mer evidens om X enn det som fantes i M0. Dette er informasjonsmatematikk, ikke fysisk negasjon av at hver kommunikasjon er ny relasjonering. En melding kan endre mange mottakeres videreføring uten en ny uavhengig kilde til sannheten.

## 3. Asymmetrisk konservativ overføring: stadig flere advarsler, mindre kunnskap (NEG 28)

En advarsel m∈{0,1} kopieres mellom kulturelle ledd. Sett

    alpha=P(0→1)=0.1,  beta=P(1→0)=0.02.

Hvis z_g=P(M_g=1|X) er advarselsrate betinget på matens faktiske klasse, følger

    z_(g+1)=alpha+(1−alpha−beta)*z_g
    z_g=z_inf+(z_0−z_inf)*lambda^g,

med z_inf=alpha/(alpha+beta)=5/6 og lambda=0.88. Opprinnelig z_T(0)=0.90, z_S(0)=0.05. Dermed

    z_T(g)−z_S(g)=0.85*(0.88)^g→0.

Advarselen blir mer vanlig for trygg mat mens faktisk diskriminering svinner. Med P(T)=.05 er gjensidig informasjon I(X;M_g), i bits:

    g=0:  0.1492330073
    g=1:  0.0935491009
    g=2:  0.0668067959
    g=4:  0.0384476452
    g=8:  0.0148005396
    g=16: 0.0023664696
    g=32: 0.0000480404.

Samtidig ved g=8 er z_T≈.857309, z_S≈.551620. Etter mange ledd nærmer begge seg .833333. Modellen demonstrerer «advarsler dominerer mens sannhetsinformasjonen går mot null» uten at noen ny sannhetskilde kommer inn. Valgene av alpha og beta er illustrative og IKKE målt av Papa (2025).

Hvis en mottaker hører n uavhengige **opprinnelige** evidensgrener etter g slike overføringer, kreves minst n=2 ved g=0, n=3 ved g=8, n=7 ved g=16, n=40 ved g=32 for posterior ved alle no-warning <.002. Uavhengighet gjelder både original evidens og overføringsfeil, ikke flere kopier av samme slektstre.

## 4. Faste rigide sikkerhetsregler kan tape gevinst ved mer selvstendig informasjon (DER 51)

Spis kun ved n no-warning meldinger fra uavhengige røtter; ingen annen bruk av svar tillates. Ex ante nytte per vurdert kandidat:

    V(n)=(1−p)*G*sigma^n−p*D*(1−s)^n.

Med p=.05,G=1,D=499,s=.9,sigma=.95:

    V(0)=−24
    V(1)=−1.5925
    V(2)=+.607875
    V(3)=+.78955625
    V(4)=+.7712859375
    V(5)=+.734842390625.

Differanse:

    V(n+1)−V(n)=p*D*s*(1−s)^n−(1−p)*G*(1−sigma)*sigma^n.

Denne er positiv iff

    n < log[p*D*s / ((1−p)*G*(1−sigma))] / log[sigma/(1−s)]
      ≈2.735557815.

Derfor optimal n=3 **for den spesifiserte rigide unanimity-politikken**. Dette betyr IKKE at mer tilgjengelig informasjon reduserer Bayes-optimal nytte: optimal mottaker kan ignorere et ekstra signal og dermed aldri få lavere forventet optimal verdi bare av ekstra tilgjengelighet (uten signal- eller behandlingskostnader).

## 5. Fatal egenprøving og seleksjonsskjevhet (NEG 29)

I idealisert modell: T betyr at en spist næringskilde alltid dreper den som spiste før egenrapport kan avgis; S betyr at organismen kan rapportere. Da er P(R_egenrapport|T)=0. Datamateriale betinget på overlevende egenerfaringsrapporter inneholder derfor ingen T blant de rapporterte konsumhendelsene selv om P(T)>0 i alle opprinnelige eksponeringer. Uten registrerte eksponeringsantall, dødsfall, vitner eller annen sideinformasjon identifiserer slike overlevenderapporter **ikke** fareprevalensen. Hvis fravær eller død observeres av andre, kan dette selv bli virksom evidens — det er en annen relasjonell kanal, ikke tilbakevirkning fra en fysisk eksisterende fortid.

Et vitne kan videreføre et virksomt farekriterium uten at offeret er noen «fortsatt identitet» i vitnet. Proveniens fra faktisk relasjonering må bevares; men historisk tilknytning er ikke personidentitetsfusjon.

## 6. GTRCM-implikasjon, med skille mellom ontologi og epistemologi

For aktuell mottakerorganisering C med observerbare meldinger M og kilde-DAG P, definer en **risikobetinget beslutningsmengde**

    A_epsilon(C)= {a | P(tap av valgt lukning | C,M,P,a) <= epsilon}.

Dette er ikke universell Omega, og ikke den fysiske genererbarhetsmengden Gamma[C]. Den avhenger av en modellert sannsynlighetsfordeling og et valgt risikokrav. Mottatt kunnskap kan endre A_epsilon uten å endre de objektive fysiske kompatibilitetene. Nøyaktig de samme ordene med ulik kilde-DAG kan produsere ulike A_epsilon.

Dette konkretiserer tidligere DER om operativ ekvivalens: (samme tekst, felles evidensrot) og (samme tekst, uavhengige evidensrøtter) er like i et rent tekstregime, men skillelige i et risikobetinget handlingsregime. Tidligere erfaring er ikke en fysisk eksisterende fortid; virkningen finnes som aktuelle meldings-, kildespor- og responskoblinger.

**VIKTIG KORREKSJON:** Den norske eksperimentstudien viste tidlig tap av opphavsopplysninger under kulturell formidling, men testet ikke våre Bayesian-terskler, faktiske sopptilgjengelighet, evolusjon av menneskelig intelligens, eller reell foraging-dødelighet. Omnivori/intelligens-koblingen er derfor en testbar hypotese, ikke etablert årsakslov.

## 7. Neste forskningsspørsmål

1. Hvilke lokale relasjoneringer gjør kilde-DAG/proveniens leselig for mottaker, og hvordan verdsettes uavhengig evidens ved begrenset kapasitet til å huske metadata?
2. Kan kollektivt lagret forsiktighet bli *adaptiv* i stedet for å degenerere til universell avvisning når ekte ny evidens tilføres?
3. Kan en levedyktig gruppe bevare et nytt farekriterium når den første fysiske konsekvensen avslutter individuasjonen til aktøren som prøvde?
4. Under hvilke forutsetninger er kildemangfold, ikke bare relasjonell tetthet eller antall meldinger, et robust mål på sosialt tilgjengelig kunnskap?
5. Hvordan forener vi risikobetinget handling med NEI / ikke-NEI / JA? Et posterior p>0 gir ikke et etablert fysisk NEI, og et p<pcrit gir bare valgt risikotolerert handling, ikke sikker fysisk JA.

Reproduksjon: \`python3 experiments/relata_safe_probes/cultural_provenance.py\` (standardbibliotek; eksakt brøkregning, full gjennomgang av 511 meldingssekvenser for n=0..8, kanalberegninger og assert-tester). Ingen GitHub Actions/empirisk verifikasjon er påstått.


## 8. Endret omgivelse gjør perfekt overførte spor mindre aktuelle (DER 52)

Et annet NEG/DER enn transkripsjonstap: Opphavsbeskjeden M0 beholdes **perfekt**, men egenskapen den tidligere beskrev, endres gjennom en lokal miljø-Markov-prosess. Sett u=P(S→T), v=P(T→S), og behold risikoandel pi=u/(u+v). Gitt opprinnelig betinget anslag p0=P(X0=T|M0), følger (Markovsk transport, ikke fundamental tid)

    p_(g+1)=u+(1-u-v)*p_g
    p_g=pi+(p0-pi)*(1-u-v)^g.

Velg u=1/20000=.00005, v=19/20000=.00095, pi=.05. To uavhengige originale no-warning-signaler gir p0≈.000582835495. Med perfekt bevart innhold, men endret miljø, er p29≈.0019960493 < pcrit=.002 og p30≈.00204405325>pcrit. Den samme informasjonen kan dermed falle ut av en risikotolerert handlingsmengde selv uten kopieringsfeil. Dette er ikke et empirisk anslag på giftighetsendring for en gitt soppart; «endret miljø» kan også være forskjellig relevant kontekst eller artsidentifikasjon.

Endres både miljøtilstanden X_g og varslingsetiketten M_g gjennom uavhengige Markov-kanaler fra sine tidligere verdier, og X0 har sin stasjonære fordeling pi, følger eksakt

    P(M_g=1|X_g=T) − P(M_g=1|X_g=S)
      = (s−false_positive)*(1-u-v)^g*(1-alpha-beta)^g.

Dette er kontrollert ved eksakt 4-tilstands joint-distribusjon for g=0..12. Dermed kan *kildetrofasthet* og *aktuell relevans* falle separat og multiplikativt under spesifiserte forutsetninger. Et historisk spor i nåværende organisering er ikke et privilegert vindu til en fysisk eksisterende fortid.

**NEG:** Høy overføringsfidelitet beviser verken fortsatt aktualitet, fysisk kompatibilitet eller individuasjonskontinuitet. Nye relasjoneringer mot omgivelsene kan være nødvendige for å vurdere om historiske kriterier fortsatt gjelder.


## 9. Den økonomiske verdien av bare én relevant proveniensforskjell (DER 53)

I det eksakte 2-meldings-mixtureksemplet over, la Z∈{SHARED,INDEPENDENT} angi om to no-warning-meldinger har felles evidensrot. P(SHARED)=h uavhengig av matens T/S-klasse (REP). La V1=−637/400=−1.5925 være *ex ante nytten per kandidat* av å spise når ett originalt no-warning forekommer, og V2=4863/8000=.607875 ved to uavhengige no-warning. Abstain gir 0. Hvis mottaker vet Z, spiser den bare i INDEPENDENT-tilfellet under de valgte payoffene, og dermed

    U_tag=(1−h)*V2.

Hvis den kun ser to no-warning-meldinger uten Z, er beste valg innen den avgrensede policyfamilien «spis etter 00 eller avstå»

    U_no_tag=max(0,(1−h)*V2+h*V1).

Følgelig er verdien av proveniensavlesningen (før lagrings-/verifikasjonskostnad)

    V_metadata=(1−h)*V2−max(0,(1−h)*V2+h*V1).

Ved h=1/2 er uten metadata beste politikk å avstå: U_no_tag=0, med én binær kildeklasse er U_tag=.3039375 per kandidat. En kostnad kappa per kandidat for å opprettholde/bruke denne kildeforskjellen er derfor forsvarlig i denne modellen iff kappa<.3039375. Ved h=.1 er metadataverdien .15925. Dette gir et *ressursbundet* kriterium for når bevart proveniens er operativt verdifull.

Det er IKKE et universelt krav om å bevare alt av historiske detaljer. Bare de historiske forskjellene som har faktisk betydning for beslutnings- eller videreføringskriteriet er nødvendige. I dette lille problemet er én binær proveniensklassifikasjon tilstrekkelig for valget, selv om den ekte kildehistorien kan være langt mer komplisert. Uten kostnad kan mer informasjon ignoreres; med kostnad er det et eget operativt spørsmål hva som er verdt å videreføre.
