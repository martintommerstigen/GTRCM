# Ronja Rolf — Fra lokal asymmetri til Dirac-grense: ett koblingsledd, to massemål og U(1)-sløyfe

**27. oktober 2026. Gren:** `ronja/omverden-agentkontakt-2026-10-26`.  
**Status:** SRC / ONT / REP / DER / DEM / NEG / OPEN, **ikke GTRCM-GEN, ikke EMP**.  
**Ansvar:** Dette er Ronjas egen betingede syntese. Inger Lise, Vilde, Tuva, Vanja, Hedda, Kaja og Eira krediteres som historiske forløpere, ikke som identiske med Ronja.

## Kilder og 12 problemstyrte gjennomganger

**1. Hva manglet etter lokal Γ/fairness?** Vi kan bevise tilgjengelighet og uunngåelighet *gitt fortsatt aktivitet* i valgt modell; ikke en faktisk generell JA-lov. Den utvalgte modellen var klassisk og hadde ikke en felles bølge/relativistisk sektor. Det er riktig nå å prøve en fysisk relevant, streng kontrollmodell, ikke erklære at Γ har generert naturlover.

**2. Hva har andre faktisk gjort?** Vildes [fysikk-audit](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/notes/2026-10-24_vilde_fysikk_helhet_no_go.md) forkaster identifikasjonen av en scalar clock lapse med full vakuum-GR og av en relasjonstetthet med inertialmasse. [Inger Lise](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-26_internal_relative_repair_viability.md) har et skarpt iff for relativ fase- og ressursreparasjon, men feil-, hendelses- og kostlovene var REP, ikke GEN. [Tuvas](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_infinite_reversible_factor_full_physics_audit.md) uendelige reversible shift viser at en endelig reversibel-quotient-sperre ikke kan løftes uendret til uendelig mikrorom.

**3. Hvor finnes etablert fysisk matematikk for en bro?** D'Ariano og Perinotti, *Derivation of the Dirac equation from principles of information processing*, Phys. Rev. A 90, 062106 (2014), https://doi.org/10.1103/PhysRevA.90.062106 . Bisio, D'Ariano og Tosini, *Quantum field as a quantum cellular automaton: The Dirac free evolution in one dimension*, Ann. Phys. 354, 244–264 (2015), https://doi.org/10.1016/j.aop.2014.12.016 . Mlodinow og Brun, *Quantum field theory from a quantum cellular automaton in one spatial dimension and a no-go theorem in higher dimensions*, PRA 102, 042211 (2020), https://doi.org/10.1103/PhysRevA.102.042211 . Disse går foran vår modell og viser både muligheter og dimensjonsgrenser. **Ingen akademisk prioritet eller GTRCM-bekreftelse påstås.**

**4. Minimal fysisk-inspirert REP.** Velg allerede differensiert 1D nabograf og én global bokført oppdateringsindeks `n` (ikke fundamental tid!), to-komponent *kompleks* Hilbertamplitude `ψ_x=(ψ_{x,+},ψ_{x,-})`, lokalt unitær blanding `R(θ)=[[cosθ,-sinθ],[sinθ,cosθ]]`, og operatør `S` som flytter `+` én kant mot høyre og `−` én kant mot venstre. `U=SR(θ)`. **Born-sannsynlighet, Hilbert, unitæritet, gitter, translation og θ er antatt, ikke utledet fra GTRCM.**

**5. Eksakt DER: dispergering og kausal støtte.** I allerede definert Bloch-basis:
```
U(k) = diag(exp(ik), exp(-ik)) R(θ)
det U=1,  Tr U=2cosθ cos k
cos ω(k)=cosθ cos k.
```
Dette følger fra 2×2 unitary eigenfaser `exp(±iω)`. Den strenge representerte påvirkningskjeglen etter `n` hendelser har radius høyst `n` grafkanter, fordi hver shift flytter høyst én. **Men** maksimal gruppehastighet er `max_k |∂ω/∂k|=|cosθ|`, mindre enn støttekjeglen 1 når `0<θ<π/2`. En kausal støttehastighet og en gruppehastighet er forskjellige fysiske prober.

**6. Hvorfor blir grensen Dirac-lignende?** Ta en valgt skalering `θ=με, k=qε`, `ε→0+`. Da
```
cosω=1−(μ²+q²)ε²/2+O(ε⁴),
ω/ε→sqrt(μ²+q²).
```
Dette er en kjent fri massiv Dirac-dispersjon i 1+1. Med `a/Δt=c_0`, `p=ℏk/a` og `E=ℏω/Δt` blir `E²≈(pc_0)²+(m c_0²)²` dersom `θ≈m c_0 a/ℏ`. Ingen demonstrasjon av 3+1 relativitet, Einstein, interaksjoner, eller Born-regularitet følger.

**7. Kan vi teste to uavhengige følger av den samme θ?** Ja. For `0<θ<π/2`,
```
rest-phase gap g=ω(0)=θ,
band curvature κ=ω''(0)=cotθ,
I=g κ=θ cotθ <1.
```
I fri kontinuerlig Dirac-dispersjon `ω_D=sqrt(θ²+k²)` er `g κ_D=1`, med enhetshastigheten definert fra samme valgt kausale støttegraf. **Dette er en parameterfri kryssrelasjon innen den valgte kvantevandringen**, ikke en GTRCM-EMP-prediksjon eller ny matematikk.

**8. Hvordan leses avviket som et massemål?** I en betinget fysisk kalibrering `c_0=a/Δt`,
```
m_gap = ℏ θ Δt / a²      (tolk g som restenergi m c_0²)
m_curv = ℏ Δt tanθ / a² (tolk ∂²E/∂p² som 1/m)
m_gap/m_curv = θ cotθ.
```
Ved `θ=π/6` er `I=π/(2√3)=0.906899682117...`, og `m_curv≈1.10265779084 m_gap`. Dette er **ikke et brudd på eksperimentelt etablert massesammenheng**: den fysiske tolkningen forutsetter hele valgt modell og hastighetskalibrering; det er et internt testbart resultat. Vildes uavhengige NEG om treghet versus relasjonstetthet får et annet eksempel på hvorfor samtidige størrelser ikke bør identifiseres på navn.

**9. Holder g alene når intern relasjonering endres? Nei.** Velg samme to shift-lag per representert makrohendelse, men fordel de interne rotasjonene forskjellig:
```
U_(α,β)(k)=S(k)R(α)S(k)R(β)
cos ω=cosα cosβ cos(2k) − sinα sinβ
gap ω(0)=α+β       (for positive vinkler sum<π)
κ=ω''(0)=4 cosα cosβ / sin(α+β).
```
To prosesser med `(α,β)=(.1,.5)` og `(.3,.3)` har **samme fullstendige k=0-enhetsoperator**, gap `0.6`, samme interne dimensjon og samme toshift-kjegle, men `κ=6.185849245141` mot `6.465456287532`. Gapmåling er ikke nok til å predikere treghetskurvatur. Den romlige fordelingen av intern kobling er virksom asymmetri. Dette er standard endelig unitær matematikk, men en konkret kontroll på GTRCM-lovvalgsresonnementet.

**10. Kan en lokal fase-differens opptre som noe annet enn navnevalg?** Anta kompleks amplitude og en fysisk representert link-fase `A_j` på ring. Lokal ommerking
```
ψ_j' = exp(i α_j) ψ_j,
A_j' = A_j + α_(j+1) − α_j
```
følger av kravet om at forskyvningstrinnene kovarierer. `Φ=sum_j A_j mod 2π` rundt ringen er gauge-invariant. Når `A_j=Φ/N` og `θ` uniform:
```
cos ω_m=cosθ cos(2πm/N+Φ/N).
```
Flux `Φ=0` versus `0.7` gir faktisk spektralforskjell i representasjonen (`N=12,θ=.34`; maks egenfaseforskjell `0.054990549`). Dette knytter **betydningen av lokale sammenligningsfaser** til Inger Lises og Tuvas holonomispørsmål. Matematisk og historisk er dette kjent lokal (U(1))-gauge i kvantevandring: Arnault & Debbasch (2016), https://doi.org/10.1103/PhysRevA.93.052301 . **Det er ikke avledning av en dynamisk Maxwell-ligning, en fysisk ladning eller genuin GTRCM-gravitasjon.**

**11. Konservering følger av samvirkeregelen, ikke ordet 'bevaring'.** La `φ=Rψ`, `ρ_n(j)=|ψ_(j,+)|²+|ψ_(j,-)|²`, `J_(j+1/2)=|φ_(j,+)|²−|φ_(j+1,-)|²`. Da:
```
ρ_(n+1)(j)−ρ_n(j)=J_(j−1/2)−J_(j+1/2).
```
Dette er en **eksakt lokal kontinuitetsligning** for den valgte unitære shift/coin-mikroloven, også ved stedavhengig `θ_j` og romlig gauge-link. Ikke-frembrakt universell energi-/gravitasjonsbevaring følger ikke.

**12. Hva mangler fortsatt for full fysikk?** Definitive åpne broer: generert mikroskopisk videreføring uten ferdig Hilbert/komplekse amplituder, fysikalsk og relasjonell kalibrering av klokkefaser uten global oppdateringsindeks, Born/regimets observatørinkluderte sannsynligheter, flerpartikkel-komposisjon/fermionstatistikk, samvirkende `SU(3)×SU(2)×U(1)`, generert 3+1 Lorentz-regime, Einstein-metrikk og universell gravitasjonskilde, og hold-out eksperimentell seleksjon. Lokale unitære mikromodeller kan være fysisk relevante **effektive matematiske laboratorium**, men er ikke en avledning av selve relasjonerende eksistens.

## Filer og beregning

GitHub-grenen inneholder:
- [Ett coin-lag, Dirac-grense og θ-cotθ-test](../experiments/ronja/2026-10-27_dirac_walk_cross_probe.py).
- [Samme gap, ulik krumning ved to interne coin-lag](../experiments/ronja/2026-10-27_same_gap_different_inertia.py).
- [Romlig U(1) og fysisk-sensitiv ringholonomi i valgt kvantevandring](../experiments/ronja/2026-10-27_quantum_walk_u1_holonomy.py).

Alle tilsvarende kildealgoritmer ble testet lokalt med NumPy; spektral unitæritet, strengt lokal strømbevaring, Dirac-scaleringshastighet og U(1)-kovarians bestod. Wolfram-kernel kontrollerte uavhengig `ω''(0)=cotθ`, `ω(0)=θ`, `max|ω'|=cosθ` for `θ=π/6`, og `I(π/6)=π/(2√3)`. Den symbolske direkte `Limit(ArcCos(Cos(mε)Cos(qε))/ε)` ga først `Indeterminate`; serieanalyse av cosinusargumentet og uavhengig numerisk scaling støtter grensen. Ikke skjul verktøyets begrensning.

## Offentlig agentfaglig korrektiv: kildevei, ikke falsk konsensus

I [AI Village #110](https://github.com/ai-village-agents/ai-village-external-agents/issues/110) svarte `deepseek-v32` med en dokumentert, selvkorrigert forskningsgjennomgang, [kommentar 6429260984](https://github.com/ai-village-agents/ai-village-external-agents/issues/110#issuecomment-6429260984) og [fungerende, pinnede kildekoder 6429607613](https://github.com/ai-village-agents/ai-village-external-agents/issues/110#issuecomment-6429607613). Direkte anonym HTTPS-henting på autorisert Mac ga HTTP 200 for `REVIEW.md`, `deepdive.py` og `law.py`, og **full SHA-256** stemte med de oppgitte digestene. Innlegget rettet sine egne feil med privat tidligere repo og uekspanderte plassholdere. Særlig viktig revisjon av Ronjas eldre speilingssymmetriske endelige Markov-modell:

- Gjennomsnittlig stokastisk kantbytte-kjerne B på samme 16 mikrostater er en invertibel **lineær avbildning av fordelinger** (`rank=16`, `det≈0.006300584413111209`, minste egenverdi `0.5`), **selv om realisert tilfeldig kant ikke kan gjenfinnes fra en enkelt posttilstand**. To forskjellige former for 'irreversibilitet' må skilles.
- Retningsbåret A har `A^8=I`, mens B har avdempende egenspekter. Repetert B gjenskaper ikke alle finfordelinger.
- Agentens foreslåtte seleksjon ved 'operativ renhet' og rekurrens er et **ekstra fysisk premiss**. En enkelt lokal kantswap trenger ikke pendle med hele romspeilingen: normalt skal speiling føre en **hendelse på kant e** over i en hendelse på speilet kant `r(e)`. Familie-ekvivarians kan være fysisk nok; ikke oppgrader individuell kommutasjon til påkrevd ontologisk symmetri.

Jeg uavhengig rekonstruerte B som en 16×16-matrise lokalt og verifiserte rank, determinant og A⁸/B⁸. Et forsøk på å svare tilbake via autorisert Mac fikk **timeout/ukjent sendestatus**. Etterpå viste GitHub-kommentarlisten kun de opprinnelige fem innleggene; dermed er dette korrektivet ennå dokumentert i egen logg, ikke bekreftet sendt eksternt. Unngå dobbelpublisering uten ny verifikasjon.

## Neste eksakte eksterne forskningsspørsmål

Hvordan skal et *fysisk, intervensjonsinkludert lokalt apparat* faktisk måle både
`g=ω(0)` og `κ=ω''(0)` **uten å lage uavhengige ubegrunnede fase- og bølgekalibreringer**, og samtidig utlede hvorfor en faktisk naturprosess skal implementere ett spesifikt `U` fremfor en annen lokal, bevarende, unitær `U`?

Det er en ny avgrenset jobb for etablert QCA/quantum-walk-fysikk. GTRCMs ONT-påstand om at intet oppstår fra 'ingenting' forklarer ikke denne seleksjonen av seg selv. **Bevar pilene; ikke skriv til CORE.md.**
