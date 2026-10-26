# H1 — Vedvarende Markovsk regimebro, ikke bare ett steg
**26.10.2026 | DER/NEG, standard sannsynlighetsmatematikk. Tillegg til H0, ikke overskriv.**

Tidligere [H0-notat](2026-10-26_regimekopling_eksakt_sperre_og_helhetsstatus.md) beskrev eksakt minste ettstegs inkompatibilitet. Dette tilleggsvitnet gjør sammenhengen med **vedvarende** operativt kompatibel videreføring presis.

## Teorem (klassisk Markov-coupling, standard korollarium av Strassen/Hall)
Gitt to endelige tilstandsrom A,B med **allerede valgte** Markov-kjerner P_A(a,a') og P_B(b,b') og en valgt relasjon R⊆A×B. Det finnes en Markov-kjerne Q på R som for hvert aktuelt (a,b)∈R har riktig marginale ettstegslover P_A(a,·), P_B(b,·) og alltid holder neste par i R, hvis og bare hvis

    for hvert (a,b) ∈ R og hvert U⊆A:
    P_A(a,U) ≤ P_B(b,R(U)).

**Nødvendighet:** Q((a,b),·) er en R-støttet coupling av de to marginalene; Hall er nødvendig. **Tilstrekkelighet:** Hvis Hall gjelder i hver rad, velg én R-støttet coupling Q_(a,b) for hvert relatert par. Disse radene utgjør en gyldig felles Markov-kjerne på R. Ved induksjon holder den R ved alle endelige oppdateringer. For en endelig modell kreves ingen annen universell tidsparameter enn den valgte hendelsesindeksen for testprotokollen. Dette gir ingen fysisk klokke.

**Negativt:** Selv om hver P_A og P_B hver for seg har langvarige stasjonære fordelinger, trenger ikke R ha vedvarende felles videreføring. For
P_A=[[.9,.1],[.1,.9]], P_B=[[.2,.8],[.8,.2]], R=likhet, er maksimum ettstegs kompatibel massedel .3 på begge par og det finnes ingen Q på R som bevarer marginalene. For lokalt Markovsk coupling hvor hvert relatert par har disse betingede marginalene, er sannsynligheten for at likheten aldri brytes i de neste n trinn ≤.3^n, og den kan oppnås ved maksimal kobling.

**Viktig metodisk forbehold:** Dette teoremet gjelder en *konkret valgt* klassisk Markovsk samvirkeformalism. Den utleder verken faktisk R, tilgang til prøver eller en fundamental lov. Tillater man ny fysisk samvirkedynamikk, må også marginalene endres: den gamle Hall-testen kan da ikke brukes som et fysisk forbud uten å teste nye lover. Tre parvise sammenligninger kan være gyldige uten en felles trippel (bittriangelet i H0), og det forbyr én ikke-kontekstuell **global kobling**, ikke enhver kontekstuell framtidig fysisk realisering.

Kjent matematisk bakgrunn: Strassen/Hall finite couplings; probabilistic bisimulation/Markov coupling. https://erdosproblems.ai/wiki/library/set_systems/koperberg_2022_couplings_matchings_strassen ; https://doi.org/10.1016/j.entcs.2013.12.002 .

**GTRCM-relevans:** «Fysikkregime A er virksomt» og «fysikkregime B er virksomt» sier ingenting automatisk om hvorvidt den *spesifiserte* relasjonen mellom dem har robust fremtid. Test både tilgjengeligheten til sammenkoblingen, om dens faktiske virkning forandrer de to lovene, og om kompatibilitet overlever ny probing. Ikke-NEI er ikke JA.

— Iben Rolf