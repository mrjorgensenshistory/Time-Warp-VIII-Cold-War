# QC record · Time Warp VIII: The Cold War — 12/24/2026 (evening build)

Standard: the VII QC (`Skills\time-warp\references\qc.md`), run headless at **1366×768** with Playwright/Chromium plus the static audit.
New tooling this build: `Skills\time-warp\scripts\sweep_1366.py` (serves the repo from disk, renders every slide in review mode,
measures box-vs-buttons, checks every photo loads, bad targets, beacons) and `walk_real.py` (real-mode good-path walk with the
tracker stubbed; reports the gates). Both now in the skill.

## Static
| Check | Result |
|---|---|
| `python build/build.py` | 0 errors; 5 routes, 199 slides (target reachability, ticks, cuts, photos on disk, voice lint) |
| `timewarp_audit.py` on each route page | 17/17 required items on all five |
| `node --check` on extracted scripts | OK on all five pages and the hub |
| `quote_check.py <route> research/<route>.md` | halvorsen 61/0 unmatched · rubin 27/0 · smith 17/0 · hickam 31/0 · kovic 40/0 |
| `merge_credits.py` | 151 JPEGs on disk, 137 referenced, 0 referenced-but-missing; 14 unreferenced spares (shared_* hub backgrounds, 8 alternates) logged |
| Content scan (slurs, loaded terms, "America first", banned voice words) | clean on all five routes |
| Meme pool | 9 families, 34 GIFs, all decode (Pillow); every CUTSCENES family has GIFs |
| MP3s | hub 12.3 MB, price 5.8 MB, titans 8.1 MB, unchanged from V |

## Headless sweep, 1366×768, every slide, review mode (`sweep_1366.py`)
| Route | Slides | Photos failing | Box under button | fitBox shrinks | Bad targets | Beacons |
|---|---|---|---|---|---|---|
| halvorsen | 39 | 0 | 0 | hg3, hg7 (to 17.5 px) | 0 | 0 |
| rubin | 39 | 0 | 0 | none | 0 | 0 |
| smith | 42 | 0 | 0 (mg9, mg10 were 18 px over; fact text trimmed) | mg2, mg3, mg4 | 0 | 0 |
| hickam | 39 | 0 | 0 (kg8 was 18 px over; fact text trimmed) | kg1, kg2, kg11 | 0 | 0 |
| kovic | 40 | 0 | 0 | vg9, vg12 | 0 | 0 |

A first sweep over `python -m http.server` showed phantom photo failures (ERR_CONNECTION_RESET under load, the same problem as VII);
the script now serves files from disk through a Playwright route, and the second sweep is clean.

## Real-mode walk (`walk_real.py`, hickam)
Clock-in as 99999 → intro buttons at 0.9 s → seven decision gates at 10.05–10.08 s → 25 slides to the review slide → one beacon,
`game: "Time Warp VIII Cold War", status: character_complete, score 100, restarts 0` → done flag set. No page errors.

## Hub
Title "Time Warp VIII: The Cold War" (a VIIII typo from the numeral substitution was caught here and fixed), 5 cards with the right
names, 42 timeline ticks drawn, year marks 1945–1966, background photo loads.

## Fixes made during QC
1. `build/assets/` was missing from the copied build folder (build.py crashed); copied from VII.
2. Hub `<title>` VIIII → VIII; build success message hardcoded "4 route pages" → uses the route count.
3. Kovic birth tick said Massapequa; he was born in Ladysmith, Wisconsin.
4. Three game-over facts trimmed (smith mg9, mg10; hickam kg8) to clear the Try Again button at 1366×768.
5. Halvorsen: nine photos the writer could not fetch under Wikimedia rate limiting were fetched in a second pass and swapped in,
   removing all the repeats; the card is now a real 1948 USAF photo of Halvorsen.

## Not tested
A student Chromebook; the three MP3s playing in the headless run (verified as files, played live in VII); the live tracker row (posted
at go-live, see below); IX.

## Go-live, 12/24 evening (Pacific)
- Repo `mrjorgensenshistory/Time-Warp-VIII-Cold-War` created public, Pages enabled (legacy build, main / root), build status `built`.
- Live HEAD check: index, five route pages, worksheet PDF, three MP3s, all 137 referenced photos, 6 shared backgrounds and 34 GIFs
  → 177 assets, all 200.
- One real run on the live Kovic page as 99999 "Test / Delete Me", Period 4: 25 slides to the review slide, one POST to the ACE Game
  Tracker, price.mp3 played (23.9 s in, then faded at review). The tracker script created `Tracker — Time Warp VIII Cold War (25-26)`
  in Drive (id `11QOQ_BAT64eVnkQLrizW5oM64I_WP945snBNbbF4FEQ`); the row reads Period 4 · 99999 · Test · Delete Me · Ron Kovic ·
  score 100 · 3:18. **Mike: delete the 99999 row before class.**
- Live URL: https://mrjorgensenshistory.github.io/Time-Warp-VIII-Cold-War/
