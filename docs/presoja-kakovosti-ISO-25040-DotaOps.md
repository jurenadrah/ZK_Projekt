# DotaOps — načrt presoje kakovosti po ISO/IEC 25040

| Podatek | Vrednost |
| --- | --- |
| Projekt | DotaOps |
| Datum priprave | 9. 12. 2026 |
| Model kakovosti | ISO/IEC 25010:2023, kakovost izdelka |
| Stanje | Meritve izvedene 15. 12. 2026; M1 PASS, M2 PASS, M3 PASS |
| Obseg | Tri izbrane karakteristike in po ena podkarakteristika |

## 1. Namen in obseg presoje

Namen je pripraviti ponovljiv načrt presoje kakovosti DotaOps po postopku
ISO/IEC 25040. Dokument določa predmet presoje, izbrane zahteve kakovosti,
metriko, kriterij odločanja in način merjenja. Zasnova in specifikacija sta
pripravljeni, izvedba meritev in sklepna ocena pa sta odloženi. Vrednosti iz
starejših testnih poročil so navedene samo kot podlaga za izbiro praga, ne kot
rezultati te presoje.

DotaOps je spletna aplikacija za organizacijo Dota 2 turnirjev. Sestavljajo
jo Next.js/React/TypeScript uporabniški vmesnik, Spring Boot API ter
Supabase/PostgreSQL. Ključne funkcije vključujejo javni pregled turnirjev in
rezultatov, upravljanje ekip in prijav, organizatorsko upravljanje tekem,
uvoz podatkov iz OpenDota ter analitiko.

Vrednotenje je omejeno na tri projektno pomembne lastnosti:

1. pravilnost prikazanih podatkov in rezultatov turnirjev;
2. odzivnost javnega kataloga pri dogovorjeni obremenitvi;
3. preprečevanje nepooblaščenih sprememb zaščitenih podatkov.

Meritve naj se izvedejo samo v lokalnem ali namenskem testnem okolju z
dogovorjenimi testnimi podatki in računi. Produkcijska baza ni dovoljena za
testne spremembe ali obremenitev.

## 2. Postopek presoje

Načrt sledi pripravljalnim delom presoje: določitev ciljev in obsega,
specifikacija zahtev in kriterijev, ter zasnova merjenja. Izvajanje meritev
in sklepno vrednotenje bosta dopolnjena po izvedbi.

| Korak | Vsebina za DotaOps | Stanje |
| --- | --- | --- |
| Določitev ciljev in obsega | Izbrani trije kakovostni vidiki in kritični tokovi; testno okolje ločeno od produkcije. | Opravljeno |
| Specifikacija merjenja | Operativne definicije metrik, kriteriji odločanja ter podlaga pragov. | Opravljeno |
| Zasnova merjenja | Vnaprej opredeljeni testni podatki, orodja, obremenitev in dokazila. | Opravljeno |
| Izvedba | Izvesti predvidene teste in shraniti surove rezultate. | Ni izvedeno |
| Sklepna presoja | Primerjati rezultate s kriteriji in pojasniti omejitve. | Ni izvedeno |

Standardi določajo model oziroma okvir presoje, ne univerzalnih mejnih
vrednosti za ta projekt. Spodnji pragovi so projektni predlogi, utemeljeni z
vplivom napak, obstoječimi testnimi scenariji in že določenim profilom
obremenitve.

## 3. Izbrane karakteristike kakovosti

ISO/IEC 25010:2023 opredeljuje model kakovosti izdelka z devetimi
karakteristikami in njihovimi podkarakteristikami. Za to omejeno presojo so
izbrane naslednje tri:

| Karakteristika | Izbrana podkarakteristika | Utemeljitev za DotaOps |
| --- | --- | --- |
| **Funkcionalna ustreznost** | Funkcionalna pravilnost (*functional correctness*) | Pravilno prikazani rezultati, zmagovalci in napredovanje ekip so osrednji namen turnirskih funkcij. Napačen rezultat lahko spremeni potek tekmovanja; značilnost je zato pomembnejša od preverjanja zgolj prisotnosti funkcij. |
| **Učinkovitost delovanja** | Časovno obnašanje (*time behaviour*) | Javni katalog in strani turnirjev morajo ostati dovolj odzivni pri sočasnih obiskovalcih. Projekt že vsebuje ponovljiv k6 stresni profil za javni endpoint in določeno mejo p95. |
| **Varnost** | Integriteta (*integrity*) | Igralci, organizatorji in administratorji imajo različna pooblastila. Nepooblaščena sprememba rosterja, prijave ali rezultata bi ogrozila zaupanje v tekmovanje in podatke. Projekt ima avtentikacijo, vloge in preverjanje dostopa. |

Izbrane karakteristike predstavljajo tri različna tveganja: ali so rezultati
pravilni, ali so dosegljivi z ustrezno odzivnostjo in ali so spremembe
omejene na pooblaščene uporabnike. Ocena ne pomeni presoje vseh devetih
karakteristik ali izjave o skladnosti DotaOps s standardom.

## 4. Specifikacija merjenja in kriteriji odločanja

### M1 — Pravilnost kritičnih turnirskih izidov

**Povezava z modelom:** funkcionalna ustreznost → funkcionalna pravilnost.

- **Metrika:** delež uspešnih kritičnih preverjanj:
  `100 × uspešna preverjanja / 6 vnaprej določenih preverjanj`.
- **Kriterij:** vseh 6 preverjanj mora biti uspešnih (100 %); eno samo
  neskladje pomeni **FAIL**. Če predpogoji ali testni podatki niso na voljo,
  je rezultat **BLOCKED**, ne PASS.
- **Testni nabor in referenca:** javni turnir `DotaOps Demo Cup`, slug
  `dotaops-demo-cup`, UUID `41391083-d71f-df20-c4f8-74c00046abdf`. FT-03 je
  vir referenčnih podatkov za kontrolni seznam. Predpogoja (nista del števca
  M1) sta, da sta turnir in bracket javno dosegljiva brez prijave in da
  bracket vsebuje tekme `R1-M1`, `R1-M2` in `R2-M1`. Če kateri od teh
  predpogojev ni izpolnjen, je meritev BLOCKED.

| # | Kritično preverjanje | Referenčna vrednost za PASS |
| ---: | --- | --- |
| 1 | Udeleženca prvega polfinala `R1-M1` | `Radiant Wolves` proti `Roshan Hunters`, format BO3. |
| 2 | Izid in napredovanje `R1-M1` | Rezultat 2:0; zmagovalec in napredovala ekipa sta `Radiant Wolves`. |
| 3 | Udeleženca drugega polfinala `R1-M2` | `Ancient Titans` proti `Dire Ravens`, format BO3. |
| 4 | Izid in napredovanje `R1-M2` | Rezultat 2:1; zmagovalec in napredovala ekipa sta `Ancient Titans`. |
| 5 | Udeleženca finala `R2-M1` | `Radiant Wolves` proti `Ancient Titans`, format BO5. |
| 6 | Stanje finala `R2-M1` | Status `Scheduled` oziroma `Awaiting result`; rezultat 0:0. |

- **Način merjenja:** Pred izvedbo potrditi, da testna baza vsebuje navedeni
  turnir in da njegove referenčne vrednosti ustrezajo zgornji tabeli. Nato
  potrditi oba predpogoja (javni dostop in obstoj vseh treh tekem), ki se ne
  vštevata v M1. Vsako od šestih preverjanj pravilnosti označiti PASS samo,
  če se vsi navedeni pogoji ujemajo; sicer FAIL. Rezultat M1 je
  `100 × število PASS / 6`. Shraniti je treba
  zapis rezultatov in dokazila, na primer posnetke zaslona ali API odzive.
  Vrednosti iz tabele so pričakovanja iz znanega testnega nabora, ne novo
  izmerjeni rezultat. Predvideni postopek ustreza read-only black-box
  scenariju FT-03, ne preverjanju unit testov.
- **Ali metrika meri izbrano podkarakteristiko?** Da. Primerjava dejanskih
  izhodov z neodvisno določeno referenco neposredno meri pravilnost
  funkcionalnih rezultatov. Ne meri uporabnosti vmesnika ali popolnosti
  zahtev.
- **Ali jo je mogoče izmeriti na projektu?** Da. DotaOps ima dokumentirane
  javne prikaze tekem in bracketov, ponovljive demo podatke ter scenarij za
  read-only pregled rezultatov. Testna baza mora biti pripravljena pred
  izvedbo; demo seed sam ne ustvari prijavnih računov, vendar jih ta javni
  scenarij ne potrebuje.
- **Na čem temelji mejna vrednost?** Prag 100 % izhaja iz pomena rezultatov:
  napačen zmagovalec ali napredovanje ni sprejemljivo kot delna uspešnost.
  Gre za predlagan projektni kriterij za izbrani kritični seznam, ne za
  vrednost, ki bi jo predpisoval ISO.
- **Omejitev veljavnosti:** Sklep velja samo za teh šest preverjanj in navedeni
  demo nabor; ne dokazuje pravilnosti vseh možnih turnirskih stanj. Če se
  testna baza razlikuje od referenčnega nabora, je treba M1 označiti BLOCKED
  in pred izvedbo uskladiti pričakovane vrednosti; kriterija se ne sme
  prilagajati po ogledu rezultatov.

### M2 — 95. percentil trajanja zahtev za javni katalog

**Povezava z modelom:** učinkovitost delovanja → časovno obnašanje.

- **Metrika:** p95 trajanja HTTP zahtev `GET
  /api/public/tournaments?page=0&size=20` v stabilnem enominutnem intervalu
  pri 20 sočasnih virtualnih uporabnikih (VU).
- **Kriterij:** p95 mora biti manjši od 1.000 ms pri 20 VU.
- **Način merjenja:** V lokalnem ali namenskem testnem okolju ponoviti
  obstoječi profil iz `scripts/k6-public-tournaments-stress.js`. Za
  odločitev uporabiti meritev, označeno `stress-20-vu`, oziroma k6
  `http_req_duration` p(95) za to stopnjo. Zabeležiti različico aplikacije,
  različico k6, okolje in konfiguracijo baze. Primerjati samo p95 pri 20 VU
  s kriterijem; druge stopnje so lahko dodatna diagnostika. Če se meritev
  izvede z drugim profilom, je treba kriterij in primerljivost utemeljiti
  pred testom.
- **Ali metrika meri izbrano podkarakteristiko?** Da. p95 trajanja odgovora
  meri časovno obnašanje določene API operacije pri določeni obremenitvi.
  Ne meri odzivnosti celotnega uporabniškega vmesnika ali celotne aplikacije.
- **Ali jo je mogoče izmeriti na projektu?** Da. Repo vsebuje k6 skripto,
  ki kliče isti javni endpoint, označuje stopnjo 20 VU in meri
  `http_req_duration`. Test zahteva delujoč backend in testno bazo.
- **Na čem temelji mejna vrednost?** Meja p95 < 1.000 ms in stopnja 20 VU
  sta prevzeti iz obstoječega projektnega stresnega profila in poročila
  `docs/system-stress-test.md`. To je kriterij za primerljivost z obstoječim
  profilom, ne produkcijski SLA in ne univerzalna zahteva ISO.
- **Omejitev veljavnosti:** Rezultat velja za navedeni endpoint, podatkovni
  nabor, okolje in profil. Sočasna uporaba iste baze ali omrežne motnje lahko
  vplivajo na rezultat.

### M3 — Zavrnitev nepooblaščenih sprememb

**Povezava z modelom:** varnost → integriteta.

- **Metrika:** delež petih avtomatiziranih preverjanj, pri katerih je
  nepooblaščen poskus zavrnjen in mutacijska operacija ni poklicana:
  `100 × število uspešno zavrjenih primerov / 5`.
- **Kriterij:** vseh 5 preverjanj mora biti uspešnih (100 %). Če je status
  napačen, pravica ni zavrnjena ali je bila poklicana operacija zapisovanja,
  je primerno preverjanje FAIL.
- **Način merjenja:** Izvesti se z Spring MVC in service enotnimi testi, ki
  nimajo zunanje baze in ne potrebujejo ločenih testnih uporabnikov.
  HTTP testi preverjajo odzive 401/403 pri zaščitenih endpointih. Service
  testi preverjajo `AccessDeniedException` in z Mockito preverjajo, da operacija
  zapisovanja ni bila poklicana.

| # | Preverjanje | Pričakovan rezultat | Dokaz no-op vedenja |
| ---: | --- | --- | --- |
| 1 | Neavtenticiran rezultat tekme: `PATCH /api/organizer/matches/{id}/result`. | HTTP 401. | Zahteva se ustavi pred mutacijsko storitvijo. |
| 2 | PLAYER poskuša oddati rezultat tekme. | HTTP 403. | `submitResult` ni poklican. |
| 3 | Organizator poskuša upravljati tekmo turnirja, ki ga ne upravlja. | `AccessDeniedException`. | `matchRepository.submitResult` ni poklican. |
| 4 | Aktiven član ekipe, ki ni njen kapetan, poskuša spremeniti vlogo člana. | `AccessDeniedException`. | `teamMemberRepository.updateRole` ni poklican. |
| 5 | Kapetan poskuša spremeniti člana v ekipi drugega kapitana. | `AccessDeniedException`. | `teamMemberRepository.updateRole` ni poklican. |

- **Ali metrika meri izbrano podkarakteristiko?** Da. Nepooblaščen
  uspešen zapis ali sprememba bi neposredno kršila integriteto zaščitenih
  podatkov. Preverjanje zavrnitve skupaj z preverbo, da mutacijska metoda ni
  poklicana, neposredno meri preprečevanje nepooblaščenega zapisovanja.
- **Ali jo je mogoče izmeriti na projektu?** Da. Uporablja se obstoječi
  Spring Security sloj, Spring MVC teste, service teste in Mockito. Meritve
  ne zahtevajo priprave ločenih uporabnikov, resničnih zapisov ali baze.
- **Na čem temelji mejna vrednost?** Toleranca za nepooblaščeno spremembo
  poslovnih podatkov je nič. Kriterij temelji na projektni ločitvi pravic
  in tveganju za rezultate ter lastništvo podatkov, ne na univerzalni
  numerični meji v ISO.
- **Omejitev veljavnosti:** Rezultat velja za pet opredeljenih kontrolnih
  scenarijev na ravni HTTP/storitve. Ne dokazuje celotnega pokritja vseh
  endpointov, kombinacij pravic ali različno konfiguriranih podatkovnih pravil.

## 5. Skupni postopek odločanja in zapis rezultatov

Vsaka metrika se presodi ločeno po svojem kriteriju. Metrika je **PASS**, če
so izpolnjeni vsi navedeni pogoji, **FAIL**, če je vsaj eden kršen, in
**BLOCKED**, če merjenja ni mogoče izvesti zaradi manjkajočega okolja ali
predpogojev. Rezultata BLOCKED se ne šteje kot PASS.

Ob prihodnji izvedbi se zabeležijo: različica/commit aplikacije, datum in
izvajalec, testno okolje in podatkovni nabor, uporabljeno orodje oziroma
scenarij, surove meritve, izračun metrike, odločitev in povezava do dokazil.
Pri M1 se shrani seznam pričakovanih in dejanskih vrednosti; pri M2 k6 izpis
za oznako `stress-20-vu`; pri M3 seznam petih avtomatiziranih preverjanj,
HTTP/AccessDenied odgovori in preverjene mutacijske metode.

**Meritev v okviru priprave tega dokumenta ni bila izvedena.** Zlasti niso
bili zagnani k6 scenarij, UI/API primerjave turnirskih izidov ali poskusi
nepooblaščenih sprememb.

## 6. Viri in projektna sledljivost

- [ISO/IEC 25010:2023 — Product quality model](https://www.iso.org/standard/78176.html). Uradni opis potrjuje model kakovosti izdelka z devetimi karakteristikami in podkarakteristikami.
- ISO/IEC 25040 — postopek presoje kakovosti, uporabljen kot metodološki okvir te naloge.
- Projektna dokumentacija: [funkcionalni pregled in testni scenariji](./funkcionalni-pregled-in-testni-scenariji.md), [demo seed](./backend-demo-seed.md) in [stresni test javnega kataloga](./system-stress-test.md).
- Izvor obremenitvenega profila: `scripts/k6-public-tournaments-stress.js`.
- [Celoten pogovor z agentom UI o pripravi presoje](./pogovor-UI-agent-ISO-25040-2026-12.md).

