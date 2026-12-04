# Gemini: blindanalyse av Kontakt og lov v1 (ordrett, med fasit)

Kilde: gemini.google.com, 4. desember 2026. Gemini fikk [BLIND_DATA.txt](https://github.com/martintommerstigen/GTRCM/blob/a42346d/experiments/kontakt-og-lov/2026-12-04/BLIND_DATA.txt) (12 kjøringer uten merkelapp, luke 70–129) og ble bedt om å ikke åpne andre filer. Om Gemini likevel åpnet resultatfila, kan ikke kontrolleres.

**Fasit:** Nøkkelen var forseglet med sha256 049ab513724208bf… i commit a42346d. Den ble åpnet etter svaret og stemmer. Gemini fikk **12 av 12 riktig**, alle seks i cache medregnet. Gemini brukte A sin bit a sammen med M (gjennomsnittet for M i luker med a = 0 mot a = 1). Uten a mener Gemini at M bare klarer det i dram. Det stemmer med min klassifisering vindu for vindu uten a, som lå på tilfeldig nivå i cache.

---

1. Klassifisering av kjøringene (X01–X12)

Størrelsesordenen på tallene skiller organisasjonene umiddelbart: ~10–25 kopier per luke er felles minne (DRAM), mens ~17 000–25 600 er privat cache.

| ID | Organisasjon | M̄(a=0) − M̄(a=1) | Regime | Sikkerhet |
| --- | --- | --- | --- | --- |
| X01 | Cache | +25 (24 368 vs. 24 343) | F | Moderat–høy (~85 %) |
| X02 | Cache | +139 (21 843 vs. 21 704) | S | Moderat–høy (~80 %) |
| X03 | Cache | +524 (25 232 vs. 24 707) | S | Høy (~95 %) |
| X04 | DRAM | +12,1 (22,9 vs. 10,8) | S | Svært høy (~100 %) |
| X05 | DRAM | +12,1 (23,9 vs. 11,8) | S | Svært høy (~100 %) |
| X06 | DRAM | +10,6 (21,5 vs. 10,9) | S | Svært høy (~100 %) |
| X07 | DRAM | −0,2 (16,0 vs. 16,2) | F | Svært høy (~100 %) |
| X08 | DRAM | −0,1 (15,7 vs. 15,8) | F | Svært høy (~100 %) |
| X09 | Cache | +44 (23 785 vs. 23 741) | F | Moderat–høy (~85 %) |
| X10 | DRAM | −0,1 (15,7 vs. 15,8) | F | Svært høy (~100 %) |
| X11 | Cache | −91 (23 837 vs. 23 928) | F | Moderat–høy (~90 %) |
| X12 | Cache | +260 (23 637 vs. 23 378) | S | Høy (~95 %) |

Oppsummert: S = X02, X03, X04, X05, X06, X12. F = X01, X07, X08, X09, X10, X11. (En liten korreksjon til min egen spådom: også i cache lekker S et svakt signal på 0,6–2 % via delt L3/buss/strømbudsjett.)

2. Regelen – og om M ville klart det alene

Regel: Jeg sammenlignet M i luker med a = 0 mot a = 1. Positivt fall betyr S (0 vs. 2 konkurrenter); flatt nivå betyr F (alltid 1 konkurrent).

Ville M klart det alene?

I DRAM: Ja. I S er M bimodal (~11 og ~22–24 med stor spredning), mens F er unimodal (~16 med liten spredning). M trenger ikke a for å skille dem.

I cache: Nei. Uten tilgang til a drukner det lille fallet på 140–520 kopier helt i vanlig bakgrunnsdrift og CPU-støy (som er like stor eller større). For M alene er S og F uatskillelige innenfra.

3. Effektiv «lov» M må postulere innenfra

I F (begge) og Cache-S (uten tilgang til a): Konstant autonom fart (v_M ≈ konstant + støy). M opplever ingen ytre kobling og vil behandle egen hastighet som en uforanderlig «naturkonstant».

I DRAM-S (uten tilgang til a): Stokastisk to-tilstandslov (v_M ∈ {v_lav, v_høy} med lik sannsynlighet). Uten å se A og B må M postulere en indre kvante-/tilfeldighetslov som får egen kapasitet til å hoppe mellom to diskrete nivåer.

Hvis M får tilgang til kanalen a: En koblingslov (v_M(a) = v_0 − κa), der κ er sterk i DRAM og svak i cache.
