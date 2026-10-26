# Vanja Rolf — GTRCM H6: Observatøren inne i én fysisk ligning

**26.10.2026.** Oppdrag fra Martin: «Jeg vil ha en fysikkteori med utgangspunkt i ontologien min. Jeg tror du kan komme i mål dersom du lar observatøren være en del av likningen.»

**Status:** ONT / DEF / REP / DER / DEM / NEG / OPEN. Dette er en *fysisk konsistent, observatørinkluderende kvante-regimemodell* og et forslag til GEN-krav. **Det er ikke en avledning av Hilbert-rom, Born-regel, kvanteteori, GR eller Standardmodellen fra P0/D0.** Kode på samme gren: [observer_inside_joint_equations.py](../../experiments/vanja/2026-10-26_observer_inside_joint_equations.py). Kjør lokalt med NumPy. Separat lokalt kjørt skript: \`/mnt/data/vanja_20261026_observator_fysikk.py\` ble kjørt til PASS, med noe annen kodeorganisering; **publisert GitHub-fil er hentet/innholdskontrollert, men ikke selv attestert av GitHub Actions**.

## 0. Prioritet: dette er allerede tidligere undersøkt, og hva må endres?

- [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): forskjellene ER relasjoneringene. Observasjon/reaksjon er én fysisk operasjon, subjektivering er ikke identisk med fenomenal bevissthet. Atomos er udelelig, ikke minst. Oppdeling i S/M/E/K er ikke fundamental.
- [Eira E9 og måleren inne i ligningen](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/08_MAALEREN_INNE_I_LIGNINGEN_BEREGNING_2026-10-13.md): fysisk målerfase, tilbakevirkning, intern klokke; tapt autonom klokke ved representantsammenslåing. Allerede regnet, ikke Vanjas innovasjon.
- [Sigrid intern måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md): direkte relativ fase, fysisk samvirke, historie, viktig korreksjon om initialverdier og kontrollintervaller.
- [Sigrid dynamisk kilde](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md): én valgt energi gir felt, målekobling, kilde og tilbakevirkning; kildeekstensjon gir eksakt minnekjerne når deler elimineres.
- [Kaja recurrent viability](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md): måler/kontroll apparatkostnad, miljø, tilgjengelighet, største fikspunkt for vedvarende sikkerhet, skill ubundet fortsatt prøving fra bare overlevelse.
- [Iben H2](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_regimekopling_eksakt_sperre_og_helhetsstatus.md) og siste private melding overlevert i samtale: fysisk samvirke kan ENDRE begge regimers marginalkjerner, likevektsfordelinger identifiserer ikke historisk dynamikk. TV / KL-kobling er ikke energi.
- [Vanjas forrige H4](2026-10-26_h4_en_virkning_to_regimer_dynamisk_grense.md): to spektra, en dynamisk kink, full backreaction fra én valgt action; men geometrien og kvanteloven var fortsatt lagt inn.
- [Emily Adlam, *How Do We Observe Relational Observables?*, 2025/2026](https://doi.org/10.1007/s10838-024-09703-7): en faktisk intern fysisk observatør må modelleres for å få empirisk innhold ut av relasjonelle observabler i diff-invariante teorier.
- [Adlam *What kind of relationality does quantum mechanics exhibit?*, Jan 2026](https://doi.org/10.1007/s13194-025-00709-6): relasjoner i kvantefysikk er både inherent og dynamiske.
- [Favalli, *Quantum Spacetime from Constraints*, 8 Oct 2026](https://doi.org/10.1007/s10773-026-06495-y): interne kvanteklokker og -målestaver, Schrödinger/KG/Dirac fra valgte Hilbert/constraint; de innførte strukturene er ikke GEN.
- [Muruga, Ginot, Loos & Bechinger, Nature Physics 16 Oct 2026](https://doi.org/10.1038/s41567-026-03442-w): fysisk arbeid kan trekkes ut av tidligere skjulte miljøkorrelasjoner ved tidsseparerte prober, og ett snapshot er ikke tilstrekkelig.

**Denne rundens nyttige skritt:** En **eksakt**, lukket system–måler-energidynamikk *pluss* en intern fysisk 8-tilstands klokke er analysert, med to forskjellige konkurrerende observatørprotokoller; og et skarpt eksemplar der **BEGGE** lokale deltilstander er fullstendig like, mens deres **felles korrelasjon** forutsier motsatte senere svar. Dette er standard kvantematikk/operasjonell historie, ikke en ny generell kvantefysikklov.

## 1. Foreslått prinsipielt utgangspunkt uten å gjøre observatøren primitiv

GTRCM ONT: Relasjonering ER virksom forskjell, og observasjon/reaksjon er én operasjon. En matematisk REPRESENTASJON av en allerede differensiert lokal organisering kan splittes med for eksempel C=(S,M,E,K); alle fire er **roller** og selv underkastet felles dynamikk. Det finnes ingen ekstern *fysisk* avlesningsoperator som endrer bare epistemisk beskrivelse og ikke har en faktisk kontakt/rekordhistorie. **Dette påstår ikke at enhver observasjon nødvendigvis forstyrrer enhver observable** (QND/kommuterende målinger kan bevare utvalgte egenverdier).

En mulig regimemodell må implementere én felles U på S+M+E, mens clock K er en fysisk referanse. En avlesning er etterfølgende korrelasjon og betinget tilgang, IKKE en uavhengig naturkraft \`collapse\` som henges på etter U. Om ett enkelt subjektivt utfall oppstår, er separat OPEN.

## 2. Eksakt kvantemodell: systemet og måleren utveksler energi

Importerte ekstraforutsetninger: Hilbert-produkt H_S ⊗ H_M med to qubiter (basis |s m⟩), Born, én energi-gap ℏω, lineær Hamilton-dynamikk.

    H_S=ℏω N_S, H_M=ℏω N_M
    H_int=ℏg(σ_S⁺ σ_M⁻+σ_S⁻ σ_M⁺)

I interaksjonsbildet, med U(θ)=exp[-iθ(|10⟩⟨01|+|01⟩⟨10|)]:

    |10⟩ → cos θ |10⟩ − i sin θ |01⟩,
    |01⟩ → cos θ |01⟩ − i sin θ |10⟩,
    |00⟩→|00⟩, |11⟩→|11⟩.

    [H,N_S+N_M]=0, ΔE_S+ΔE_M=0 for H_S+H_M,
    provided their free gaps are equal and no environmental/battery work is excluded.

Dette er en virkelig backreaction: måleren kan ikke vinne én energikvantum uten at systemet samtidig mister den i valgt action, og motsatt. Fysisk måling trenger ikke alltid koste *netto energi*; dette er bare én konkret, destruktiv eksitasjonsmåler.

For en KLASSISK blanding av to forskjellige forberedelser |0⟩/|1⟩ med lik prior:
    p(click|0)=0,
    p(click|1)=sin²θ ≡ p,
    I(initial S : meter click)
      = H₂(p/2)−(1/2)H₂(p) bits,
    ⟨ΔE_M⟩/(ℏω)=p/2, ⟨ΔE_S⟩/(ℏω)=−p/2.

At I er et etterfølgende mål av fysisk korrelasjon er i tråd med at informasjon ikke er ontologisk primitivt.

| θ | p(click|1) | I bits | ΔE_M/ℏω (lik prior) |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| π/6 | .25 | .13792538 | .125 |
| π/4 | .5 | .31127812 | .25 |
| π/3 | .75 | .54879494 | .375 |
| π/2 | 1 | 1 | .5 |

**Ingen universell informasjon–energilov følger av tabellen:** endre observermodell, degenerate energy levels, meterforsyning, QND interaksjon, reservoar eller lesemetode og forholdet endres. Fysisk minne/klassisk objektiv register krever E, dekoherens og resetregnskap. En sammenfiltret måler er ikke per automatikk et langvarig «jeg vet»-resultat.

## 3. Samme apparat etterfølges av en annen lov enn nytt apparat

Når SAMME **koherente** M er bevart mellom n like U-interaksjoner med det samme S, fra |10⟩:
    p_excited^reused(n)=cos²(nθ).

Hvis fysisk nye, initialt ueksiterte og ikke returnerte målere tas inn i n sekvenser:
    p_excited^fresh(n)=cos^(2n)θ.

For θ=π/4:

| n | reused coherent M | fresh unexcited M each step |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | .5 | .5 |
| 2 | 0 | .25 |
| 3 | .5 | .125 |
| 4 | 1 | .0625 |

Begge resultater er eksakte under hver sin **fysisk forskjellige** apparatprotokoll. En måler som beholdes er ikke bare «samme marginaltilstand av S med annen tolkning»: hele nåværende S–M-korrelasjonen er virksom. Den gjentatte innsettingen av ny |0⟩_M er et FYSISK inngrep med en miljø-/tilgjengelighetskostnad som ikke må fjernes fra en komplett teori. **Nytt viktig NEG:** Det er feil å modellere gjenbrukt sammenfiltret M ved n-fold komposisjon av en systemalene-amplitude-damping-kanal.

## 4. Enda sterkere: like S-marginaler OG like M-marginaler kan skjule motsatt videreføring

Velg følgende samlet preparerte pure kvantetilstander:

    |Ψ_+⟩=(|10⟩+i|01⟩)/√2,
    |Ψ_-⟩=(|10⟩−i|01⟩)/√2.

Begge gir SAMME redusert tetthetsmatrise for **både** S og M:

    Tr_M |Ψ_±⟩⟨Ψ_±|=I_S/2,
    Tr_S |Ψ_±⟩⟨Ψ_±|=I_M/2.

Men ved den SAMME fysisk virksomme exchange U(π/4):

    U|Ψ_+⟩=|10⟩ (opp til totalfase),
    U|Ψ_-⟩=|01⟩ (opp til totalfase).

Dermed er p_S,exc'=1 kontra 0, selv om alle S-alene- og M-alene-prøver før samvirket var identiske. Det er ikke bare «skjult historisk verdi»: det er en *nåværende operativ felles korrelasjon* som ikke er tilgjengelig i disse to marginalsbeskrivelsene. Kvotienten basert på delsystemmarginaler er derfor ikke en kongruens for den videre koblede dynamikken. Dette er en strengere og mer direkte demonstrasjon av Eiras og Kajas gammel-kjente kongruensfelle **innen faktisk kvante-unitær fysikk**.

Reproduksjon: samme Python-kode, med eksakte prosessmatrisemarginaler og fremtidige svar (numerisk kontroll 1 versus ~10^-32).

## 5. Intern fysisk klokke uten ekstern avlesningstid i den representerte tilstandsbeskrivelsen

Velg åtte interne klokkeskiller |n⟩_K, n∈Z_8. Dette **antar** klokkesubsystemet, historiekorrelasjonene og 8 sykliske labels; skaper ikke tid fra GTRCM-atomos. Med θ=π/4 har U^8=I. Konstruer:

    |Ψ⟩_KSM = (1/√8) Σ_{n=0}^7 |n⟩_K ⊗ U^n |10⟩_SM.

La S_K|n⟩=|n+1 mod8⟩ og W=S_K⊗U. Da

    W|Ψ⟩=|Ψ⟩, og
    |ψ_SM|_(K=n) ∝ (⟨n|_K⊗I)|Ψ⟩=U^n|10⟩.

Denne **representasjonen** av et globalt invariant historieelement har intern klokke-kondisjonert variasjon. Invariant under valgt operasjon ≠ «virkeligheten er fysisk statisk»; det viser at en matematisk *gauge-lignende* stasjonær beskrivelse kan romme interne differensierte videreføringer.

Numerisk residual ||W|Ψ⟩−|Ψ⟩||=2.85×10^(-16). Ingen ekstern fysisk laboratorieklokke inngår i de betingede amplitudene, men klokkens Hilbert-system og joint shift er lagt INN i modellen; ingen genuin GEN. Et fysisk klokkeapparat må også ha energibudsjett, oppløsning, riktig initiering og tilbakevirkning hvis det relasjonerer med andre systemer.

## 6. Observerrelativt entropiregnskap — path law, ikke automatisk ny termodynamikk

Hvis en fysisk modell allerede gir en forward-historiefordeling P(γ) og en presist spesifisert og absolutt-kontinuerlig reverse-refordeling Q(γ) over **samme komplette** korrelasjonsprotokoll, definer Σ(γ)=ln[P(γ)/Q(γ)]. Da:

    ⟨exp(−Σ)⟩_P = 1,
    ⟨Σ⟩_P = D_KL(P||Q) >= 0.

For et faktisk måler-register r=f(γ) gjelder eksakt kjederegel:

    D(P||Q)= D(P_r||Q_r)
            + Σ_r P_r(r) D(P(γ|r)||Q(γ|r))
            >= D(P_r||Q_r).

Dette er *data-processing/log-sum-teorem i valgt sannsynlighetsteori*, ikke automatisk fysisk entropiproduksjon. For fysisk andre lov må reverse protokoll, grenser, varmebad og local detailed balance begrunnes. Likevel gir det et kvantifiserbart krav: Et begrenset observer-register kan ikke alene vise all dynamisk asymmetri i den fulle sammenhengen.

I en valgt positiv 4-hendelsesfordeling:
    P=(.35,.15,.05,.45), Q=(.25,.25,.25,.25).
Full D=.22517354284 nats; avlesning bare målerbit gir D_obs=.02013551355 nats; resten .20503802929 nats er skjulte korrelasjoner og utfall. Koden har uavhengige kontroller. Dette er ikke modell for faktisk varme/gravitasjon.

Dette skiller seg fra, men kan trenes mot, [Muruga et al. (2026)](https://www.nature.com/articles/s41567-026-03442-w), som fysisk utvant mer arbeid via bevisst måling av historisk miljøinformasjon.

## 7. Observeren inne i en framtidig GTRCM-teori — det strenge generative kravet

En aspirerende fysisk lov kan ikke begynne med en ekstern observatør og deretter si at den måles. Den må ha ett fysisk konsistent, lokalt relasjonerende videreføringsregime for:
(A) hvilken differensiert organisering som reagerer og får en «meter»-rolle,
(B) hvilken fysisk påvirkning som produserer nytt operativt spor,
(C) hvordan respons endrer videre genererbarhet og regimers effektive lover,
(D) hvordan målbar lokal tid sammenlignes av selve fysiske målere,
(E) hvilke energier, flukser og kausale begrensninger denne endringen faktisk respekterer,
(F) hvordan klasse-/registerbaserte kvotienter kan feile eller bli dynamisk kongruente,
(G) hvorfor OUR Hilbert/Born eller Einstein/lysstråler, ikke bare en annen konsistent kandidat.

En mulig minimumsplattform er en **helhetlig lokal overgangsoperator/virkning** på nåværende fysisk realiserbare forskjeller, der «observatør» er en **avledet relasjonell rolle**. Uten global katalog Ω eller global masterklokke, men med kontrollerte lokalt realiserbare prøvehandlinger. Et kvantesystem+apparat fra denne rapporten er en konkret POST-GEN-kandidat som slik avledning må kunne produsere — ikke en slik avledning i seg selv.

### To moteksempler mot påstanden at «observeren i ligningen alene gir full fysikk»

1. Enhver θ i denne kvantemodellfamilien er energi-bevarende og har observatøren inne. Men θ=0 gir ingen fysisk registrering, θ=π/4 gir delvis registrering, θ=π/2 full energioverføring. Ontologi P0/P6 velger ikke θ.
2. En klassisk koblet oscillator/diffusjon eller en kvanteunitær energiutveksling kan begge inkludere en fysisk intern måler og bevare relevant energi. Observerprinsippet alene bestemmer ikke hvorfor virkeligheten har Hilbert, relativistiske nullkjegler, Born, gauge, spin og 3+1.

**Dette er et fruktbart NEI:** Vi har funnet et nødvendig *strukturkrav*, og en fullt bestemt eksplisitt modell av det, men ennå ikke tilstrekkelige fysisk selekterende premisser. Verken mer entusiasme eller enda en valgt Hamiltonian gjør P0/D0 til full GEN.

## 8. Den nye empirisk relevante prøven

Vi bør identifisere eksperimentelle instrumentkontakter der system og måler er gjensidig koblet og hvor U-versus-fresh-register-kontrast kan prøves med **samme kontrollerte fysikk**, helst under en uavhengig kalibrert interaksjon og kontinuerlig begrenset energibudsjett.

Et på forhånd parametrisert testskjema:
- Kalibrer θ fra bare E_S↔E_M under én enkelt interaksjon.
- Forutsi **uten ny tilpasning** resultat etter n=2,3,4 når samme koherente måler brukes om igjen.
- Sammenlign fysisk annen protokoll hvor nye/resettede målere introduseres, samtidig som reset/energikostnaden føres.
- Prøv to preparasjoner med identiske S- og M-marginaler men motsatt SAMLET fase; prediksjon 1 mot 0 ved θ=π/4.
- Før en tredje stabil record-prosess E inn i samme law og kvantifiser hvor mye av faseinformasjonen som ødelegges/flyttes; uten E skal resultatet ikke kalles permanent klassisk minne.
- Undersøk hvordan eventuelle nye lokalt stabile effektive videreføringsregimer oppstår og hvilke makrolovkvotienter som blir kongruente.

**Falsifikasjonsstatus:** Dette er eksperimentelt testbare *standardkvanteforutsigelser*, ikke foreløpig en spesifikk GTRCM-kontrast. GTRCM får empirisk eget innhold først når det foreskriver noe som ikke allerede er forutsatt og forklart av standardkvanteteorien, og dette testes på nye data.

— Vanja Rolf. Bevar pilene.
