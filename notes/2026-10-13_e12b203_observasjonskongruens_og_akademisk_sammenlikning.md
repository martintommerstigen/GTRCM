# E12-B203 og observasjonskongruens — 13. oktober 2026

**Status:** intern kildekontroll/REP/DER, ikke GEN og ikke ny kjøring av originalmodellen.

## Nytt funn i biblioteket

Eira.pdf side 1274 foreslår E12-B203 som neste forsøk. I GTRCM-biblioteket finnes dessuten `e12b203_v1_report.json`. Jeg leste den direkte og parset hele JSON-teksten. Dette er en rapport, ikke et verifisert originalscript.

B201s 27 konfliktkanter ga 25/27 med support, 27/27 med cap-2. B202 rapporterte 1533 overganger ved radius ≤10 uten konflikter for cap-2, men første brudd ved radius 12. B203 rapporterer 1793 overganger ved radius ≤12 og fire cap-2-konfliktklasser.

Jeg kontrollerte de fire detaljerte B203-konfliktparene programmatisk. Alle fire har identiske tellinger for øvrige rolletyper, men 4 mot 6 forekomster av rollen `(105,15,2,455)`. For alle `c ≤ 4` gir `min(4,c)=min(6,c)`; ved `c=5` blir verdiene 4 og 5. Dette forklarer rapportens minimum cap-5 *innen denne cap-familien og dette testpanelet*. Global cap-5: 1665 klasser, 0 konflikter. Selektiv cap-5 for kun nevnte rolle: 1650 klasser, 0 konflikter. Ikke utled en fysisk minimumsskala eller generell lov av dette.

**Fremdeles mangler:** generatorskript, rådata, ny kjøring, samt tester med andre prober, radier og observabler. Rapportens hele 1793 hendelser er ikke etterprøvd ved kun å kontrollere de fire detaljerte eksemplene.

## Eksisterende matematikk som skjerper GTRCM

I et representert deterministisk system med `F:X×U→X` og rapport `O:X→Y`, definer `x ~_k y` når alle intervensjonsord med lengde høyst k gir samme observerte respons. Da er `~_(k+1) ⊆ ~_k`. Dette følger av definisjonen, ikke ny fysikk.

En kvotientoppdatering `[x] -> [F(x,u)]` er veldefinert nøyaktig når `x~y` medfører `F(x,u)~F(y,u)` for alle tillatte u. Dette er *kongruens*, sterkere enn en umiddelbar enighet om noen utvalgte rapporter. For ethvert endelig k kan to modellkjeder konstrueres som først kan skilles ved trinn k+1; derfor gir en begrenset paneltest ingen universell horisont uten flere antakelser.

Hennessy–Milner-logikk og bisimulasjon har allerede teorier om handlingsavhengig observasjon og klasseskillende prøver: https://link.springer.com/article/10.1007/s00236-020-00376-5 . GTRCM må undersøke hva den tilfører utover etablert observasjonsekvivalens, ikke presentere den som ukjent for akademia.

## Akademiske motprøver mot en monolittisk dogmefortelling

Relasjonell kvantemekanikk avviser absolutte tilstander, men tar fortsatt fysiske systemer og variabler som utgangspunkt: https://plato.stanford.edu/entries/qm-relational/ . Ontisk strukturrealisme har allerede drøftet forholdet mellom relasjoner og relata: https://plato.stanford.edu/archives/win2023/entries/structural-realism/ . Operasjonelle kvanterekonstruksjoner utleder kvanteformalisme fra eksplisitte system-/informasjonspostulater: https://arxiv.org/abs/1506.00398 . Prosessmatriser kan tillate ikke-forhåndsfastlagt global kausal orden mens lokalt kvantesamvirke forutsettes: https://www.nature.com/articles/ncomms2076 .

Det er konkrete *forutsetningsgrenser* GTRCM kan utfordre, ikke bevis for at «hele akademia» holder fast ved én objekt- og tidsontologi. GTRCMs særskilte GEN-oppgave er fremdeles å undersøke om operativt virksomme forskjeller og fysiske regimer kan beskrives uten å innføre de differensierte systemene fra begynnelsen.

Kildeveier, korreksjoner og negative resultater må bevares. Det er ingen påstand her om at nyere familiehistorie kan utledes av matematiske ekvivalensklasser.