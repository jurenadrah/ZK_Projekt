# M1 – sledljivost primerov uporabe (16. 12. 2026)

Vir: `docs/reports/DotaOps_UseCase.png` (23 primerov uporabe). Primer je izvedljiv, če ga lahko vsak akter, ki je z njim povezan v diagramu, izvede od začetka do konca: obstaja stran v frontendu, ta kliče endpoint v backendu, endpoint pa izvede dejanje.

| # | Primer uporabe | Akterji | Pot v sistemu | Izvedljiv |
|---|---|---|---|---|
| 1 | Prijava v sistem | organizator, kapetan | `/login` (Supabase Auth, Steam) | da |
| 2 | Ustvari turnir | organizator | `/organizator` → `POST /api/organizer/tournaments` | da |
| 3 | Uredi turnir | organizator | `/organizator` → `PATCH /api/organizer/tournaments/{id}` | da |
| 4 | Objavi turnir | organizator | `POST …/{id}/publish` (Playwright FT-02) | da |
| 5 | Pregled prijav ekip | organizator | `GET /api/organizer/tournaments/{id}/registrations` | da |
| 6 | Potrdi ali zavrni prijavo | organizator | `POST …/registrations/{id}/approve\|reject` (Playwright FT-02) | da |
| 7 | Ustvari pare / bracket | organizator | `POST …/bracket/generate` | da |
| 8 | Določi razpored tekem | organizator | `PATCH /api/organizer/matches/{id}/schedule` | da |
| 9 | Vnese rezultat tekme | organizator | `PATCH /api/organizer/matches/{id}/result` | da |
| 10 | Vnese match_id | organizator | `POST /api/match-imports` (Playwright FT-03) | da |
| 11 | Registrira ekipo | kapetan | `/ekipe` → `POST /api/teams` (Playwright FT-01) | da |
| 12 | Prijavi ekipo na turnir | kapetan | `POST /api/tournaments/{id}/registrations` (Playwright FT-02) | da |
| 13 | Pregleda javni seznam turnirjev | kapetan, obiskovalec | `/turnirji` (javno) | da |
| 14 | Pregleda rezultate | kapetan, obiskovalec | `/turnirji/[slug]` → `GET /api/public/tournaments/{id}/matches` | da |
| 15 | Pregleda bracket / lestvico | kapetan, obiskovalec | `/turnirji/[slug]` (Playwright FT-03) | da |
| 16 | Pregleda razpored tekem | kapetan, obiskovalec | `/turnirji/[slug]`, komponenta `match-schedule` | da |
| 17 | Pregleda statistiko | kapetan, obiskovalec | `/analitika` (prijavljeni), analitika turnirja na `/turnirji/[slug]` (javno) | da |
| 18 | Pregleda profil ekipe | kapetan, obiskovalec | samo lastna ekipa na `/ekipe` (zahteva prijavo); javne strani ekipe ni | **ne** |
| 19 | Pregleda profil igralca | kapetan, obiskovalec | samo soigralci v upravljanju ekipe; javne strani igralca ni | **ne** |
| 20 | Pošlje obvestilo | Discord / e-pošta | `DiscordNotificationDeliveryProvider` in `EmailNotificationDeliveryProvider` sta prazna („Placeholder“); in-app obvestila nimajo UI | **ne** |
| 21 | Uvozi podatke o tekmi | OpenDota API | `OpenDotaClient`, `MatchImportService` | da |
| 22 | Obdela podatke tekme | sistem | normalizacija po uvozu | da |
| 23 | Izračuna analitiko | sistem | materializirani pogledi + `POST /api/admin/analytics/refresh` | da |

Rezultat: 20 / 23 = 87,0 %.
