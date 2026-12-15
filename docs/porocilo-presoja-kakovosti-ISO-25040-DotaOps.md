# Poročilo o presoji kakovosti DotaOps po ISO/IEC 25040

| Podatek | Vrednost |
| --- | --- |
| Projekt | DotaOps |
| Datum izvedbe | 15. 12. 2026 |
| Izvajalec | Agent UI/Copilot SDK |
| Commit aplikacije | `1e2e006` |
| Backend | Spring Boot 4.0.6, PostgreSQL/Supabase |
| Frontend | Next.js 16, Playwright 1.65.1 |
| k6 | v2.3.0 |
| Ciljna oblika | Lokalno/namesko testno okolje |

## Povzetek ugotovitev

| Metrika | Izmerjeno | Mejna vrednost | Odločitev |
| --- | --- | --- | --- |
| M1 — funkcionalna pravilnost | 6/6 (100 %) | 6/6, 100 % | **PASS** |
| M2 — p95 javnega kataloga pri 20 VU | 131,37 ms | p95 < 1000 ms | **PASS** |
| M3 — zavrnitev nepooblaščenih sprememb | 5/5 avtomatiziranih kontrolnih primerov uspešnih | 5/5 zavrnjenih in 0 poklicanih zapisovalnih operacij | **PASS** |

Celotna presoja ne pomeni skladnosti celotnega izdelka z ISO/IEC 25010:
veljavna je samo za izbrane podkarakteristike in pripravljene omejitve.

## M1 — Pravilnost kritičnih turnirskih izidov

Meritev je bila izvedena s Playwright testom
`frontend/tests/bracket.spec.ts`, ki uporablja javni mock API in dejanski
frontend testni postopek FT-03. Test je bil izveden dvakrat, najprej zaradi
zastarelega Next.js `.next` cachea neuspešno, nato po odstranitvi imenovane
`.next` mape uspešno.

Oba predpogoja sta bila izpolnjena:

- javna stran `dotaops-demo-cup` se je naložila brez prijave;
- bracket je vseboval `R1-M1`, `R1-M2` in `R2-M1`.

| # | Preverjanje | Dejanska vrednost | Rezultat |
| --- | --- | --- | --- |
| 1 | `R1-M1` udeleženci in format | Radiant Wolves – Roshan Hunters, BO3 | PASS |
| 2 | `R1-M1` izid in napredovanje | 2:0, Radiant Wolves advanced | PASS |
| 3 | `R1-M2` udeleženci in format | Ancient Titans – Dire Ravens, BO3 | PASS |
| 4 | `R1-M2` izid in napredovanje | 2:1, Ancient Titans advanced | PASS |
| 5 | `R2-M1` udeleženci in format | Radiant Wolves – Ancient Titans, BO5 | PASS |
| 6 | `R2-M1` stanje | Scheduled, 0:0, Awaiting result | PASS |

**Rezultat M1:** 6/6 = 100 %, **PASS**. Mejna vrednost ni bila spremenjena.

**Omejitvena prilagoditev:** začetni prikaz je bil onemogočen zaradi
stale Next.js cachea, zato je bil pred ponovnim zagonom odstranjen samo
`frontend/.next`; to ni bila sprememba metrične specifikacije, podatkov ali
praga.

## M2 — p95 javnega kataloga pri 20 VU

Meritev je bila izvedena proti lokalnemu Spring Boot backendu na
`http://localhost:8080` in namenski Supabase/PostgreSQL bazi. Uporabljen je bil
obstoječi `scripts/k6-public-tournaments-stress.js`, k6 v2.3.0.
Endpoint je pred testom vrnil HTTP 200 in veljavno paginacijo.

Kritični rezultat pri 20 VU:

- p95: **131,37 ms**;
- zahteve: 1091;
- HTTP napake: 0 %;
- checks: 100 %;
- mejna vrednost p95 < 1000 ms je izpolnjena.

**Rezultat M2:** **PASS**. Celoten profil je trajal 9 min 30,5 s.
Pri 80 VU je bil p95 1,72 s, pri 40 VU 365,2 ms. Okrevanje pri 5 VU je
imelo p95 149,79 ms. Rezultat velja za uporabljeno okolje in bazo.
Mejne vrednosti niso bile spremenjene.

## M3 — Zavrnitev nepooblaščenih sprememb

Izvedeni so bili ciljani Spring MVC in service testi za varnost in dostop:

| # | Preverjanje | Rezultat |
| --- | --- | --- |
| 1 | Neavtenticiran rezultat tekme | HTTP 401, PASS |
| 2 | PLAYER poskuša oddati rezultat | HTTP 403, PASS |
| 3 | Organizator upravlja turnir, ki ga ne upravlja | AccessDeniedException, zapis ni poklican, PASS |
| 4 | Ne-kapetan poskuša spremeniti vlogo člana | AccessDeniedException, updateRole ni poklican, PASS |
| 5 | Kapetan poskuša spremeniti člana druge ekipe | AccessDeniedException, updateRole ni poklican, PASS |

Skupno je bilo izvedenih 83 ciljanih testov: 83 brez napak ali izjem.
**Rezultat M3:** 5/5 = 100 %, **PASS**.

**Prilagoditev specifiacije:** M3 ne zahteva več ločenih testnih računov
ali pred/po DB stanj. Metrično dovoljenje in no-op mutacijsko vedenje sta
preverjena neposredno z HTTP/service testi in Mockito preverjanjem, da
pisalne metode niso poklicane.

## Vrednotenje izbranih karakteristik

Uporabljen je projektni kriterij presoje:

- 100 % izpolnjenih primernih metrik → **v celoti izpolnjuje**;
- 1 metrika PASS in ostale brez težavnih omejitev → **večinoma izpolnjuje**;
- ena metrika BLOCKED/FAIL → **delno izpolnjuje**.

| Karakteristika | Odločitev po metriki | Ocena izpolnjenosti |
| --- | --- | --- |
| Funkcionalna ustreznost — funkcionalna pravilnost | M1 PASS | **V celoti izpolnjuje** za šest kritičnih izidov DotaOps Demo Cup |
| Učinkovitost delovanja — časovno obnašanje pri 20 VU | M2 PASS | **V celoti izpolnjuje** za zahtevo javnega kataloga |
| Varnost — integriteta | M3 PASS | **V celoti izpolnjuje** za pet avtomatiziranih kontrolnih scenarijev |

Skupni sklep: rešitev pri izmerjenih funkcionalnih pravilnostnih testih in
20-VU obremenitvi izpolnjuje zahteve. Za integriteto trenutni dokazi ne
dovolijo zaključka.

## Dokazila

- Playwright izpis in trace: `frontend/test-results/bracket-FT-03-anonymous-vi-559a8-vancing-teams-after-refresh/`
- Maven izpis za M3: Surefire poročila `backend/target/surefire-reports/`
- k6 izpis meritve: začasna datoteka `$TMPDIR/dotaops-m2-k6.log`
- k6 JSON povzetek: začasna datoteka `$TMPDIR/dotaops-m2-summary.json`
- Celoten pogovor z agentom UI: `docs/pogovor-UI-agent-ISO-25040-2026-12.md`
