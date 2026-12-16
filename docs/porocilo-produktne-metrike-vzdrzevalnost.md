# Porocilo produktnih metrik notranje kakovosti kode

| Podatek | Vrednost |
| --- | --- |
| Projekt | DotaOps |
| Izbrana karakteristika | Vzdrzevalnost (maintainability) |
| Datum meritve | 15. 12. 2026 |
| Obseg | Java backend, `backend/src/main/java` |
| Orodje | CK 0.7.0 (mauricioaniche/ck) |
| Izvorna koda | 138 razredov, 1253 metod |
| Java okolje | JDK 21 |

## 1. GQM

### Cilj

> **Analizirati** vzdrzevalnost DotaOps Java backenda,
> **zaradi namena** iskanja zapletenih, tesno povezanih in slabo kohezivnih delov,
> **na razredu in metodi kot predmetu**,
> **iz perspektive razvojne ekipe, ki vzdrzuje in spreminja kodo**.

Izbrana karakteristika izhaja iz modela kakovosti Naloge 7, kjer je vzdrzevalnost navedena kot znacilnost srednje pomembnosti za ekipo. Model je to znacetnost sprva izlocil iz podrobnega ISO procesa, ker niso bile izbrane kot primarne uporabniske karakteristike.

### Vprasanja in metrike

| VP | Vprasanje | Metrike | Ali metrike odgovarjajo na vprasanje? | Ali je metriko mozno izmeriti? |
| --- | --- | --- | --- | --- |
| VP1 | Kateri razredi in metode so obsezni ali ciklomatsko zapleteni? | LOC razreda, LOC metode, CK CCN / WMC | Da. LOC kolicinsko meri obseg, CCN/WMC pa se stevilo neodvisnih poti. | Da, CK analizira AST izvirne kode in poroca LOC ter CCN/WMC. |
| VP2 | Ali so razredi prezamocno povezani z drugimi razredi in katere metode so povezane z vecjimi nizom razredov? | CBO, RFC | Da. CBO meri obseg odvisnih razredov, RFC pa obseg metod/odvisnih metod, ki jih razred lahko poklice. | Da, CK iz JDT povrazav zazna vrste, parametre, polja in klice metod. |
| VP3 | Ali razredi zdruzujejo sorodno odgovornost ali so razpreni po vec neodvisnih podskupinah? | LCOM (P-Q) in LCOM-5/LCOM normalized | Da. Obe meri se opirata na skupne polja, ki jih uporabljajo metode. | Da, CK izracuna oba prikaza iz AST razredov. |
| VP4 | Ali razredi uporabljajo globoko dedovanje, kar lahko zvisuje razumevanje in spremembe? | DIT | Da. DIT meri globino razredne hierarhije. | Da, CK sledi JDT superrazredom do java.lang.Object. |
| VP5 | Ali je razredna velikost in skupna zapletenost visoka tudi glede na celoten razred? | WMC | Da. WMC je vsota ciklomatskih vlozenosti metod razreda. | Da, CK razlikuje veje, nize, switch, catch in logicne operatorje. |

## 2. Primerjava z metrikami iz modela kakovosti

Model Naloge 7 je v tabeli vzdrzevalnosti navedel le kvalitativno oceno in omenjeno pokritost enotnih testov prek JaCoCo. Konkretnih programskih produktnih metrik za notranji kvalitetni vidik ni imel.

| Odlocitev | Metrike | Razlog |
| --- | --- | --- |
| Ohranjeno | Vzdrzevalnost kot karakteristika modela | Namen, predmet in perspektiva se direktno nadvezeta na model. |
| Dodano | LOC, CCN, WMC, CBO, RFC, LCOM, LCOM normalized, DIT | To so merljive metrike statične notranje kakovosti, ki nimajo posrednega testa ali brskalne uporabe kot predmet merjenja. |
| Izloceno iz GQM | M1-M8 iz modela za funkcionalnost, ucinkovitost in varnost | Te metrike ne odgovarjajo na vprasanja o velikosti, kompleksnosti, povezavah ali koheziji kode. Ostanejo ocene drugih karakteristik v modelu, niso pa del te metrike vzdrzevalnosti. |
| Omejitev | JaCoCo pokritost ni uporabljena kot glavna metrika | Pokritost meri testiranje izhodov, ne direktno notranje strukture ali vzdrzevalnosti; ostaja lahko dopolnilna metrika, ne pa v tem GQM izdelku. |

## 3. Uporabljeno orodje in izracun metrik

CK 0.7.0 je orodje za statično analizo Jave. Delo je izvedeno na izvornih datotekah `backend/src/main/java` pod JDK 21, brez testnih razredov. CK obrne JDT AST, zato razredi iz zunanjih knjiznic niso razredni elementi izmerjenega projekta.

- **LOC razreda** (`loc`): stevilo izvornih vrstic razreda, kot ga CK poroca iz AST datoteke.
- **LOC metode**: stevilo izvornih vrstic posamezne metode, pod metode pa CK uvrsca tudi konstruktorje.
- **CCN/ciklomatska kompleksnost metode**: CK 0.7.0 varianto izracuna WMC kot zacetno 1 na metodo plus pogojne tocke. Dodane so odvezi (`if`, zanke, `catch`, `switch case`, ternarni izraz), seveda pa se pricakujejo tudi logicne locevalke `&&` in `||` v pogojih. Ta varianta se imenuje WMC/metodna CCN.
- **WMC**: vsota CCN vseh metod razreda. CK vihera enoto na vsako metodo in doda vejicnost iz Pogojev v izvoru.
- **CBO**: stevilo razlicnih razredov, na katere se razred neposredno opira. CK steje povezave iz polj, parametrov, vracilnih tipov, dedovanja, implementacij, konstrukcij, klicev metod, izjem, anotacij in genericov; Java tipa/primitive niso povezave.
- **RFC**: obseg razlicnih metod in zunanjih klicev, ki jih razred lahko poklicati. CK sestavi mnozico kvalificiranih imen klicev metod (`MethodInvocation` in `SuperMethodInvocation`) in vrne velikost mnozice.
- **LCOM P-Q** (`lcom`): originalna varianta iz CKJM. Za vse pare metod preveri preseke njihovih mnozic dostopnih atributov: vsak prazen presek povecuje P, vsak neprazen pa zmanjsa Q; rezultat je `max(P-Q, 0)`.
- **LCOM normalized (LCOM-5/Henderson-Sellers)**: \(LCOM = (1/a)\sum_{i=1}^{a}(m-\mu(A_i))/m\), kjer je `a` stevilo atributov, `m` stevilo metod in `μ(Ai)` stevilo metod, ki dostopajo do atributa. Vrednost je na intervalu [0,1].
- **DIT**: CK nastavi osnovni razred na DIT=1 in povecuje globino za vsak neselectni ancestor razreda razen `java.lang.Object`.

## 4. Mejne vrednosti in razvrstitev tveganja

Vrednosti so prilagojene Java/S-OOP okolju in se obravnavajo kot projektni pragovi iz predavanj; niso standardi ISO 25010. Pri razredu se zahteva najmanjsa statistika, pri metodi pa mejne vrednosti veljajo za posamezno metodo.

| Metrika | Nizko tveganje | Srednje tveganje | Visoko tveganje |
| --- | ---: | ---: | ---: |
| LOC razreda | <=300 | 301-500 | >500 |
| LOC metode | <=50 | 51-100 | >100 |
| CCN metode | 1-10 | 11-20 | >20 |
| WMC razreda | 1-20 | 21-50 | >50 |
| CBO razreda | 1-5 | 6-10 | >10 |
| RFC razreda | 1-50 | 51-70 | >70 |
| LCOM normalized | <=0,25 | 0,26-0,50 | >0,50 |
| DIT razreda | 1-2 | 3-5 | >5 |

Mejne vrednosti CBO, RFC, WMC in LCOM niso univerzalne; za Javo so razredi z visoko CBO/RFC pogosto odvisni od DI, JPA ali Springovih serviserjev. Zato raven tveganja predstavlja diagnostično prioriteto, ne samodejno napako.

## 5. Tabela izmerjenih metrik

### Povzetek po razredih

| Metrika | N | Povprecje | Mediana | Nizko | Srednje | Visoko | Najvec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LOC razreda | 138 | 55,14 | 28 | 136 | 2 | 0 | 395 |
| WMC razreda | 138 | 16,85 | 9 | 103 | 23 | 12 | 162 |
| CBO razreda | 138 | 9,65 | 7,5 | 52 | 37 | 49 | 41 |
| RFC razreda | 138 | 20,57 | 10 | 117 | 14 | 7 | 123 |
| DIT razreda | 138 | 1,17 | 1 | 132 | 6 | 0 | 5 |
| LCOM normalized | 138 | 0,01 | 0 | 137 | 0 | 1 | 1 |

Opomba: razporeditev CBO uporablja nizko = 1-5, srednje = 6-10 in visoko >10. Pri CBO=0 razred ni uvrscen kot povezava, vendar je to nize tveganja.

### Razredi z visoko ravnijo tveganja

| Razred | LOC | WMC | CBO | RFC | DIT | LCOM normalized |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `TournamentService` | 333 | 162 | 29 | 122 | 1 | 0 |
| `TeamRosterService` | 395 | 118 | 41 | 123 | 1 | 0 |
| `OpenDotaClient` | 266 | 82 | 25 | 82 | 1 | 0 |
| `ProfileService` | 255 | 80 | 29 | 90 | 1 | 0 |
| `TournamentRegistrationService` | 224 | 74 | 25 | 73 | 1 | 0 |
| `SupabaseImageStorageService` | 210 | 65 | 16 | 69 | 1 | 0 |
| `MatchManagementService` | 201 | 63 | 20 | 61 | 1 | 0 |
| `TournamentBracketService` | 202 | 56 | 25 | 89 | 1 | 0 |

Tabela prikazuje razrede, ki presegajo vsaj eno visoko/medsrednje pronicnico. Zlasti `TeamRosterService` in `TournamentService` zdruzata visoko WMC, CBO in RFC.

### Metode z najvisjo ciklomatsko kompleksnostjo

| Razred/metoda | CCN | LOC | Nested |
| --- | ---: | ---: | ---: |
| `TournamentService.resolveUpdate` | 22 | 16 | 1 |
| `TournamentGroupService.groupConstraintException` | 21 | 34 | 1 |
| `TournamentService.updateTournament` | 20 | 24 | 1 |
| `TournamentService.validateDates` | 19 | 28 | 2 |
| `TournamentService.tournamentConstraintException` | 17 | 28 | 1 |
| `UpdateTournamentRequest` konstruktor | 16 | 32 | 0 |
| `TournamentService.validateSettings` | 14 | 29 | 1 |
| `MatchAdvancementService.advanceSlot` | 13 | 30 | 1 |
| `MatchManagementService.validateResult` | 13 | 30 | 1 |

Po CCN je 1240 metod nizkega, 11 srednjega in 2 visokega tveganja. Metodo LOC nima nobena metoda nad 100 vrstic; 1253 jih je v nizkem razredu.

## 6. Odgovori na GQM

### VP1: Obseg in ciklomatska zapletenost

Večina razredov je manjsa od 300 LOC (136 od 138), mediana je 28 LOC. Najvecji razred je `TeamRosterService` z 395 LOC. Pri metodah 1253/1253 metod ni vec kot 100 LOC. Visoko CCN imajo metode `resolveUpdate` (22) in `groupConstraintException` (21). Razprava pokazuje, da obsezni niso vecinoma posamezne metode, temvec razredi z vecimi zlozenimi nizi metod.

### VP2: Povezanost

CBO je glavni problem: 49 razredov je v visoki ravni tveganja, mediana je 7,5. Najvisji CBO ima `TeamRosterService` (41), nato `TournamentService`, `ProfileService` in `TournamentGroupService` (26-29). RFC je visoka pri 7 razredih, najvec pri `TeamRosterService` (123) in `TournamentService` (122). Visoki CBO in RFC nakazujeta tesne odvisnosti, ki bi povečale obseg regresijskega testiranja in tveganje sprememb.

### VP3: Kohezija

Rezultat LCOM normalized je na vecini razredov 0 ali zelo nizka; 137 od 138 razredov je nizkega tveganja. Samo `ValidationMessages` ima LCOM normalized 1. CK P-Q varianta poroca visoke vrednosti pri nekaterih razredih z vecimi atributi ali metodami (npr. `UpdateTournamentRequest` 916 in `AnalyticsRepository` 674), vendar je treba to interpretirati skupaj z normalizirano razlicico.

### VP4: Dedovanje

Večina razredov uporablja plitvo hierarhijo: 132 razredov je nizkega tveganja in najvisji DIT je 5. Dedovanje ni glavni tveganjski dejavnik v tem projektu.

### VP5: WMC

WMC je visoka pri 12 razredih in srednja pri 23 razredih. Najvecji WMC imata `TournamentService` (162) in `TeamRosterService` (118). Skupna zapletenost je koncentrirana v service sloju, zato je sprememba teh razredov bolj tvegana od povprecnega razreda.

## 7. Sklep

Interna vzdrzevalnost backenda ni izpovedno slaba na ravni velikosti metod ali DIT. Glavne ugotovljene tocke tveganja so visoka vezava razredov (CBO), visoko zastopanje klicev (RFC) in koncentrirana kompleksnost WMC/CCN v nekaj turnirsko-ekipnih service razredih.

Najprej naj se razdela `TournamentService` in `TeamRosterService`, nato pa se preveri CBO/RFC v servisih in analizirajo metode z CCN nad 20. Pri prihodnji meritvi se isti CK 0.7.0 znova izvede na istem obsegu in JDK21, razporeditev pa se primerja z isto tabelo pragov.
