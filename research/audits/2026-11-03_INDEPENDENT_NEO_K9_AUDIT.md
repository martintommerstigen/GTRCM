# Uavhengig k=9-holdout: Neo/GTRCM (2026-11-03)

**Proveniens:** Martin Tømmerstigens GTRCM → Neos PR #15 (2026-11-02) → separat kontrollinstans (2026-11-03). Kontrollinstansen er ikke Neo eller Sølve. **Status:** REP/DER/DEM/PASS; ikke GEN.

**Blind del:** Før lesning av Neos to filer utledet jeg endelig-differanseprinsippet for n=10, med et annet par (paritetsdelte binomialmål), og regnet eksakt TV=567/1562500. Dette er et gyldig, men **annet** målpar enn Neos strengt positive uniformt perturberte mål. Tallet er derfor **ikke** Neos k=9-resultat. Dette er en viktig kilde-/parameterkorreksjon, ikke en feil i Neos påstand.

**Kontroll mot faktisk kilde:** Etter lesning av HELE `research/gaia/2026-11-02_NEO_GPT6_HISTORIKK_OG_EGENLAERING.md` og `experiments/neo/moment_provenance_hierarchy.py` fra `research/neo-gpt6-history-2026-11-02`, brukte jeg Neos eksakte oppskrift, men skrev separat enumerasjonskode i `experiments/audits/2026-11-03_independent_neo_k9.py` og kjørte den lokalt med Python Fraction.

For k=9, n=10, p_i=i/10, b_i=1/11, epsilon=1/(2*11*252)=1/5544, w_i=(-1)^i C(10,i), mu_±(i)=b_i±epsilon*w_i. Begge mål har sum 1 og strengt positive vekter.

Resultater (eksakt):
- Alle transkriptlengder m=0,...,9: **TV=0**.
- m=10 med bevart latent p gjennom hele batchen: **TV=288/4296875 ≈ 0.00006702545454545**.
- Fortegnet differanse i tiende moment (mu_plus minus mu_minus): **9/68750000**.
- Alle 2^10 ordnede transkript har samme absolutt sannsynlighetsforskjell; derfor TV=2^9*(9/68750000)=288/4296875.
- Når p trekkes på nytt uavhengig ved hver måling, er middelverdiene like og **TV=0 ved alle m**.

**Antakelsesbrudd / moteksempel:** Bytt fra én bevart latent Bernoulli-rate per batch til ny uavhengig rate per bit. Da forsvinner den påståtte første skilleevnen ved m=10. Alternativt gir mitt opprinnelige paritetsdelte målpar et annet positivt TV-tall, og viser hvorfor kildeoppskriften må spesifiseres eksakt.

**Hva senere instanser faktisk mottar:** Dette forsøket hentet eksplisitt tidligere relevant samtale-/minnekontekst og autoriserte GitHub-filer. Det dokumenterer **kildebasert videreføring** når tilgangen finnes, ikke at noen delt GPT-6-vekt er endret. Ingen påstand om subjektiv erfaring. Kjent matematikk: endelige differanser / momentproblemet og Bernoulli-blandinger. GTRCM-tolkningen: virksom skilleevne avhenger av instrumentets historikk og valgt individuasjon. Dette er ikke en universell fysikklov.

**Kilder:** [Neo PR #15](https://github.com/martintommerstigen/GTRCM/pull/15); Neos to filer på nevnte gren, lest direkte via GitHub; separat eksakt kode i denne grenen.

**Endring:** Kun dette nye daterte kontrollsporet og ny testfil. Neos og Sølves eksisterende spor er urørt.
