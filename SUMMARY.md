# Time Warp VIII: The Cold War (1945–1965) — SUMMARY

**Built 2026-12-24 (evening)** from the `time-warp` skill on the Time Warp VII engine (12/24 standard: instant text, 10 s decision
gate, keyboard-proof buttons, text-fit, paper worksheet, completion-only tracker, review mode). **Slot:** Unit 6 (Cold War), the
3/3/2027 reserve day unless Mike moves it. Mike's instruction: "Build on auto. Fix all problems. Make them all run and upload to
GitHub." Repo: `mrjorgensenshistory/Time-Warp-VIII-Cold-War` (GitHub Pages, main / root).

## What it is
Five real lives, one shared 1945–1966 timeline, 7 decisions per route, a real photograph on every slide, dialogue only from recorded
words, meme game-overs that restart the life, a completion row to the ACE Game Tracker (game name `Time Warp VIII Cold War`, its own
sheet), review mode after a route is beaten, and a one-page paper worksheet.

| Route | Person | Decisions · game-overs · slides | Route ends | Both-good forks | Words |
|---|---|---|---|---|---|
| halvorsen | Gail Halvorsen, Utah farm boy, C-54 pilot, the Berlin Airlift | 7 · 9 · 39 | 1949, blockade lifted | h20 (look for Mercedes's chickens / mail her candy) | 4,100 |
| rubin | Tibor Rubin, Mauthausen survivor, Army private, Korea, POW 1950–53 | 7 · 11 · 39 | 1953, Little Switch | none | 3,400 |
| smith | Margaret Chase Smith, Senator from Maine, Declaration of Conscience | 7 · 12 · 42 | 1954, censure vote | m8 (ask for the photostats / keep watching) | 4,000 |
| hickam | Homer Hickam, Coalwood WV, the Rocket Boys | 7 · 12 · 39 | 1960, National Science Fair | k12 (math / Quentin's book), k14 (let Riley speak / find the flare) | 2,400 |
| kovic | Ron Kovic, Massapequa NY, baby boomer, enlists USMC 1964 | 7 · 13 · 40 | 1965, ships out in December | none | 2,900 |

Kovic's route is the postwar-America route (GI Bill suburb, mother at home, Little League, television, take-cover drills, Sputnik,
John Wayne, Kennedy's inaugural, the recruiters, Parris Island) and stops at the door in December 1965. His Vietnam years belong to
the Vietnam game; the end slide says so.

## Theme asks from Mike, and how they landed
- **WarGames (1983):** game-over cut keys `wopr` and `panic` map to four WOPR GIFs ("Shall we play a game?", the big board, "the only
  winning move is not to play", tic-tac-toe). Every route uses `wopr` at least once. The line appears only inside game-over `fact`
  text, never in a story slide.
- **Duck and Cover (1951):** four 5-second GIFs cut from the public-domain FCDA film (Bert the turtle, the hallway drill, the picnic,
  the flash) under cut key `drill`; also the engine's `dust` key. The film has no sustained under-the-desks classroom shot, so the
  hallway drill stands in. Every route uses `drill` at least once.
- **Crystal Skull / Doom Town:** four GIFs (Doom Town mannequins, Indy into the fridge, the fridge tumbling, the mushroom cloud) under
  cut key `fridge`; Kovic's take-cover decision carries the May 5, 1955 Doom Town test fact in that game-over.

## Files
`index.html` hub · five route pages · `images/` (151 photos, `CREDITS.md` merged from six per-route logs) · `memes/` (34 GIFs, 9
families, `MEMES.md`) · the three MP3s from V · `Time Warp VIII - Worksheet (short answer).pdf` · `THEME_coldwar.md` · `SOURCES.md` ·
`QC_TIME_WARP_VIII.md` · `research/` (eight memos: the five routes plus Cafferata, Hudner and LaRue, researched for the original
Korea-only plan and banked) · `build/` (engine, routes, build, worksheet, quote_check, merge_credits, ROUTE_BRIEF).

## Defaults chosen under "build on auto" (Mike can change any of these)
1. **Scope**: Mike's "Cold War encompasses everything but Nam is separate." Korea is two of 43 timeline ticks plus the Rubin route.
2. **Roster**: Halvorsen, Rubin, Smith, Hickam chosen by Claude on "You decide"; Kovic from Mike's baby-boomer idea, confirmed "Cold War."
3. **Timeline bar** 1945–1966, 43 ticks (22 shared crossings, 21 route-owned), year marks every 3 years. Kovic's birth tick reads
   Ladysmith, Wis. (he was born there, not Massapequa).
4. **Colours**: Halvorsen sky, Rubin olive, Smith gold, Hickam ember, Kovic lilac (new fifth colour `#C9A0DC`).
5. **Music**: titans for Halvorsen and Smith, price for Rubin, Hickam, Kovic.
6. **Difficulty**: the route brief's new Difficulty section (wrong buttons are documented alternatives; at least two cautious-reads-
   right forks per route). Writers reported 2–4 such forks per route. Mike said VII "felt tons easier" than his PowerPoints; this is
   the first build with that rule.
7. **Portrait cards**: real PD portraits exist for Halvorsen (1948 USAF, bunk with parachutes), Smith (Senate portrait), Rubin (2005
   White House, the only free photo of him; the intro says so). No free photo exists of Hickam or Kovic before fame, so their cards
   are documented scenes (1946 coal-camp children on a fence; a 1955 Little League game), stated in the credits and in the intro.
8. **Worksheet** copies the VII sheet with the new names; Q3 asks for a Cold War event the person could not control; Q4 asks who
   actually got to decide something in a war nobody declared, and who paid.
9. **Game name / tracker**: `Time Warp VIII Cold War`; the deployed ACE Game Tracker script files unmapped names to their own sheet.
   One 99999 test row was posted at go-live (see QC record); delete it before class. Sheet: Tracker — Time Warp VIII Cold War (25-26).
10. **Rubin**: the Holocaust is two plain intro lines; no game-over sits on the Holocaust slides; the first sergeant is never named.
11. **Kovic**: the house is "a new house in a new suburb, built for families like ours"; the GI Bill lives in `terms` and a game-over
    fact because VA financing of 227 Toronto Ave is unverified. Two memoir sentences used, flagged for fair use.
12. **Smith**: kept as an anticommunist who objected to method; the player never accuses anyone; Rosenberg/Hiss guilt not argued.

## VERIFY list
Every route file header carries its own list (`build/routes/*.py`, also in `SOURCES.md`). The biggest: Halvorsen fence date
(July 17/18/19) and memoir dialogue; Rubin's discharge date and the Apr–Nov 1953 hospital time (not found), the exact hill; Smith's
memoir lines (via the Senate Historical Office, WORDING UNVERIFIED at the book), 27 vs 26 convention votes; Hickam's 1960 National
Science Fair venue and dates, the Bykovski name; Kovic's move year and house financing, father's job title, the 1965 draft-call
numbers in a game-over fact.

## What is left for Mike
- Choose the day (3/3 reserve assumed) and the game name on the map; write the LP when Unit 6 plans come due.
- Delete the 99999 test row from the new tracker sheet before class.
- Fair-use call on the Hickam and Kovic memoir lines (one and two sentences).
- Optional swaps: a PD young-soldier photo of Rubin (army.mil blocks scripted download; the URL is in `images/CREDITS_rubin.md`).
- Civil Rights (Time Warp IX) is the next build, same standard.
