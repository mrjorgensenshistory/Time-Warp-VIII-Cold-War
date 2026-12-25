# Time Warp VIII: The Cold War (1945–1965) — route-writer brief (2026-12-24)

You are writing ONE route of a five-route history game for 11th-grade US History at ACE (write "ACE"). Never fetch athletic.net.
The student IS the real person, in strict first person, present tense. Wrong choice = GAME OVER with a meme, and the life
restarts from slide 0. Finishing a route posts a completion row to a tracker. The graded work is a paper worksheet.
Theme from Mike: WarGames (1983) is the game-over spine (cut keys `wopr`/`panic` → WOPR GIFs), real Duck and Cover (1951) clips for drills (`drill`), Indiana Jones Crystal Skull Doom Town / fridge (`fridge`). Use each of those three at least once in your route. Game-over `fact` lines may reference WarGames' line "the only winning move is not to play" only in a game-over, never in a story slide.

## Mike's three rules (every slide, no exceptions)
1. DECISIONS. Exactly 7 `decision` slides per route, about one every 2–3 slides, real forks the person really faced. Each decision has
   2–3 buttons. At least one button is `good=True` (what really happened). 1–2 forks per route may be "both good" (two things that both
   really happened or were both defensible) — name them in your header comment. Every wrong button targets a `gameover` slide.
2. PICTURES. A real period photograph (`photo=`) on EVERY slide including intro, review, end (game-overs inherit the decision's photo;
   you may still give them one). Public domain only (LoC, NARA/NHHC, DoD, Commons PD). Download them yourself into `images/` as
   `<routeid>_<slug>.jpg`, max width 1600 px, JPEG quality ~82 (use Pillow). Also make `images/card_<routeid>.jpg`, a 700×700 square
   crop of the person (or a documented scene from their life if no PD portrait exists; say so). Log EVERY file in
   `images/CREDITS_<routeid>.md`: file, what it shows, source, catalog ID, URL, rights.
3. ALL TRUE. Real documented events only. Dialogue only from the person's recorded words: wrap verbatim recorded speech in `<q>…</q>`
   and their own written/memoir words in `<em>…</em>`. Never put invented words in quotes. Anything not confirmed against a primary
   source gets `<!-- VERIFY -->` in the route file header list AND the slide's `lines` stay factual-hedged ("the record says…").
   Do not re-argue the atomic-bomb decision (a separate Weigh the Evidence does that); do not re-litigate "what Washington knew" about
   Pearl Harbor (a separate History Mystery does that). Keep it personal.

4. (Cold War only) Kovic's route is a POSTWAR-AMERICA route: GI Bill house, mother at home, Little League, television, duck and cover, Sputnik from Long Island, the recruiters, John Wayne, enlistment Sept 1964, Parris Island, volunteering for Vietnam; it STOPS at embarkation Dec 1965. No Vietnam combat. His memoir is in copyright: quote it sparingly (fair-use flag in header) and prefer interviews.
5. Rubin: Mauthausen is stated plainly in the intro (2 lines), the camp's antisemitic sergeant is named only as the memo names him; no slurs printed.

## Your source
The research memo for your figure is in `research/<figure>.md`. Read it fully and read `THEME_*.md` in the repo root. Use them. You may fetch more from the same sources if you need a photo or a line.

## Route file: `build/routes/<routeid>.py` — copy the exact shape of `build/ROUTE_EXAMPLE.py` (Time Warp VI's Henderson route)
```python
ROUTE = dict(id="<routeid>", name="<Full Name>", short="<SURNAME>", color="<from engine.ROUTE_COLORS>", music="<titans.mp3|price.mp3>",
             role="<where · one-line hook>", years="<start>–<end>", portrait="card_<routeid>.jpg")
S=[]; add=lambda **k: S.append(k)   # then add(...) per slide; SLIDES = S at the end
```
Slide keys: `id` (prefix with the route letter: halvorsen h0,h1…, game-overs hg1…; rubin r…/rg…; smith m…/mg…; hickam k…/kg…; kovic v…/vg…),
`type` (intro|story|decision|gameover|review|end), `year` (kicker text, e.g. "DECEMBER 7, 1941 · 7:55 A.M."), `title`, `photo`,
`lines` (3–5 short lines; strict first person present; no analogies; these words are banned: imagine, it's like, just like,
similar to, the lesson is, as you can see, historians believe), `terms` (≤2 `("TERM","plain definition")`), `tick` (a TIMELINE id
below), `sfx` (one of wind|bank|camera|pen|whistle, use sparingly), `log` (the chronicle line the slide adds), `buttons`
(`dict(text=,target=,good=True,log=)`; game-over buttons are `dict(text="Try Again (Back to Start)", target="BACK")`),
game-over only: `cut` (one of brass|panic|paper|gavel|clock|blank|tackle|broke|dust), `back` (the decision id), `fact`
("What really happened: …" one or two sentences, factual).

Shape: ~27–29 non-gameover slides: intro → stories/decisions → `review` slide (id ends the chronicle; `buttons=[dict(text="What really
happened →", target="<end id>")]`) → `end` slide. The END slide's FIRST line must be exactly of the form
"Your route ends here: <YEAR>." then 2–3 lines of later biography, then `buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")]`.
Route-end years: Halvorsen 1949 (blockade lifted; the 1998 Congressional Gold Medal etc. in the end slide), Rubin 1953 (Little Switch; the 2005 Medal of Honor in the end slide), Smith 1954 (censure; 1964 presidential run in the end slide), Hickam 1960 (National Science Fair; NASA career in the end slide), Kovic 1965 (ships out Dec 1965; the END slide carries wounds, the VA, the turn against the war, the book and film in 3 factual lines, and says the Vietnam Time Warp continues his story). Every route must `tick` the shared `all` crossings that fall inside its own years (read engine.TIMELINE) and all of its own route-owned ticks.

TIMELINE ids: see `TIMELINE` in build/engine.py (read it; use only ids that exist there).

Test content anchors (where your route touches one, match it): containment; Truman Doctrine (Greece, Turkey); Marshall Plan; Berlin Airlift = flying supplies over the blockade; NATO peacetime alliance; Korea June 25, 1950, UN police action, China enters Nov 1950, MacArthur fired Apr 1951 for public disagreement, armistice July 27, 1953 at the 38th parallel; McCarthyism = accusations without evidence, Army–McCarthy hearings on TV 1954, censure Dec 1954; Rosenbergs 1953; Sputnik Oct 4, 1957 → NASA 1958, NDEA; GI Bill, Levittown, baby boom, Interstate Highway Act 1956; duck and cover; domino theory (Eisenhower, Apr 1954).

Tone: facts, no editorial, no slurs (period slurs in quotes get cut with "..." and a header note). Deaths and burns stated plainly.
Comedy lives only in game-overs (the meme does it; the game-over lines stay dry).

## Difficulty (Mike, 12/24: the VII routes "feel tons easier" than his PowerPoints)
Wrong buttons must be PLAUSIBLE: a thing a sensible person in that spot might really do (a documented alternative, what a comrade did,
what the rules said to do), not the obviously cowardly or passive option. Never make the right answer the only brave-sounding button.
Put at least two decisions per route where the historically right choice reads as the cautious or unglamorous one. Button order is
shuffled by the engine; keep button lengths similar so length is not a tell.

## Check your work
`python build/build.py --only <routeid>` must print 0 errors for your route (targets, reachability, ticks, cuts, photos exist, voice
lint). It writes `<routeid>.html` and `content/<routeid>_route.md`; leave both. Do not edit engine.py or build.py. Do not touch other
routes' files. Do not write images/CREDITS.md (the integrator merges the per-route files).

## Report back (end of your reply)
Decision list (7) with the both-good forks named; game-over count; slide count; the VERIFY list; the photo count and any photo you
could not find PD (and what you used instead); any quote you used that is WORDING UNVERIFIED.
