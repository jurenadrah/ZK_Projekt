# Naloga 9 – GQM in statična analiza vzdrževalnosti

Merimo vzdrževalnost iz [naloge 7](presoja-kakovosti-ISO-25040-DotaOps.md), edino izbrano značilnost, ki jo lahko merimo na kodi. **Cilj:** analizirati backend kodo (`backend/src/main/java`, commit `2f9513d`) z namenom ocene vzdrževalnosti z vidika razvijalca, ki dodaja novo funkcionalnost. Merili smo z orodjem CK 0.7.0 (`java -jar ck-0.7.0-jar-with-dependencies.jar backend/src/main/java false 0 false <izhod>/`). Rezultate v razrede tveganja razvrsti [`ck_analyze.py`](reports/presoja-kakovosti/skripte/ck_analyze.py), surovi izpisi pa so v [`reports/presoja-kakovosti/ck/`](reports/presoja-kakovosti/ck/).

| Vprašanje | Metrika | Kako jo izračuna CK |
|---|---|---|
| Q1 Ali so metode dovolj kratke, da jih preberemo naenkrat? | LOC metode | vrstice brez praznih vrstic in komentarjev, štete v JDT predstavitvi kode |
| Q2 Ali je logika dovolj preprosta za varno spremembo? | CC metode | 1 + vsak `if`, `for`, `while`, `do`, `case`, `catch`, `?:`, `&&`, `\|\|` |
| | WMC razreda | vsota CC vseh metod razreda; pokaže, v katerih razredih se kompleksnost zbira |
| Q3 Ali se sprememba v razredu prelije v druge razrede? | CBO | število različnih tipov, ki jih razred uporablja, brez tipov iz `java.*`; šteje le izhodne odvisnosti |
| Q4 Ali razred opravlja eno samo nalogo? | LCOM* | različica Henderson-Sellers: (m − povprečje μ(A)) / (m − 1), kjer je m število metod, μ(A) pa število metod, ki uporabljajo polje A. Vrednost 0 pomeni, da vse metode uporabljajo vsa polja, 1 pa, da nimajo nobenega skupnega polja. Stolpca `lcom` (prva različica) ne uporabljamo, ker ga avtor CK označi za nezanesljivega. |

Vsaka metrika neposredno odgovarja na svoje vprašanje, CK pa jo izračuna samodejno za vsako metodo ali razred. **Primerjava z nalogo 7:** CC (M3) smo ohranili z istim pragom. Dodali smo LOC, WMC, CBO in LCOM*, ker M3 ne pokaže, v katerih razredih se kompleksnost zbira, ne meri pa niti velikosti, sklopljenosti ali kohezije. Odstranili nismo ničesar, saj M1 in M2 merita drugi dve značilnosti in ju na kodi ni mogoče izmeriti.

| Metrika | Prag: nizko / zmerno / visoko | Nizko | Zmerno | Visoko |
|---|---|---|---|---|
| LOC metode (1.253 metod) | ≤ 10 / ≤ 30 / > 30 | 88,7 % | 10,9 % | 0,5 % |
| CC metode (1.253 metod) | ≤ 10 / ≤ 20 / ≤ 50 | 99,0 % | 0,9 % | 0,2 % (nad 50: 0) |
| WMC (137 razredov) | ≤ 11 / ≤ 34 / > 34 | 59,9 % | 27,7 % | 12,4 % |
| CBO (137 razredov) | ≤ 8 / ≤ 13 / > 13 | 53,3 % | 16,8 % | 29,9 % |
| LCOM* (137 razredov) | ≤ 0,167 / ≤ 0,725 / > 0,725 | 42,3 % | 35,8 % | 21,9 % |

Vsi pragovi veljajo za Javo. CC razvrščamo po lestvici SEI; LOC metode, WMC in LCOM* po Filó, Bigonha in Ferreira (SOFTENG 2015, 111 javanskih sistemov); CBO pa po Shatnawi in sod. (JSME 2010, Eclipse; vrednosti povzete po Alhusain, arXiv:2103.11442). Če se pragovi s predavanj razlikujejo, jih zamenjamo v skripti in razvrstitev ponovimo.

**Odgovori.**

- **Q1 in Q2: da, na ravni metod.** Backend ima 23.590 vrstic kode v 325 datotekah. Nobena metoda ni daljša od 36 vrstic, 99 % metod ima nizko tveganje po CC, le dve visoko (CC 22 in 21). Kompleksnost pa se zbira v 17 razredih z WMC nad 34. Na vrhu sta `TournamentService` (WMC 162) in `TeamRosterService` (WMC 118).
- **Q3: delno ne.** 30 % razredov ima CBO nad 13. Del tega je posledica orodja, ker CK šteje tudi tipe iz Springa in DTO-je. Zato je nad pragom 16 od 25 kontrolerjev, čeprav skoraj nimajo vejitev. Vrh pa je realen: `TeamRosterService` je odvisen od 41 tipov.
- **Q4: pri servisih ne.** 22 % razredov ima LCOM* nad 0,725, od tega je 19 servisov. Vsaka metoda uporablja le nekaj vbrizganih repozitorijev, kar kaže, da en servis opravlja več nalog.

**Sklep:** koda je berljiva na ravni metod, vzdrževalnost pa slabita predvsem `TournamentService` in `TeamRosterService`, ki sta na vrhu pri vseh metrikah razredov. M3 iz naloge 8 dosega prag, vendar te težave ne zazna. Omejitvi: CK 0.7.0 ne prebere Java zapisov (`record`, 192 datotek, večinoma DTO-ji), CBO pa je zaradi štetja knjižničnih tipov višji kot v študijah, iz katerih izhajajo pragovi.
