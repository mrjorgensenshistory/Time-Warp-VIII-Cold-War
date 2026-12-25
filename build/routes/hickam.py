# -*- coding: utf-8 -*-
# Route K — Homer "Sonny" Hickam Jr., Coalwood, West Virginia (a coal-camp kid whose Sputnik rockets got him out of the mine)
# Sources (see research/hickam.md): Hickam to CBS Radio, in Harwood, "Space Exploration, 50 Years Later," CBS News, Sept 26 2007 (the
# Sputnik lines); Bennun, Guardian Weekend 1999 ("unspoken thing," "slap in the face," "hire on with Dr von Braun"); Asia Times Jan 11 2017
# ("terrible in math," "taught myself calculus," "built on both their successes and failures," "Doing is the best way of learning!");
# ASME, "The Man Who Lived October Sky," Apr 11 2012 ("a need to learn things that seemed hidden from me," "supersonic within a half-second,"
# O'Dell's fuse line); Columbia Journal, "Remembering Rocket Boys" ("Oh, Miss Riley," Quentin "the perfect foil"); Hickam, Goodreads blog
# Feb 15 2019 ("built in the machine shops of Coalwood," "three generations," "not our motivating factor," "Miss Riley wanted us to try")
# and Jan 4 2017 ("My father began the automation"); Hickam essay, NPR Jan 6 2006 (grandfather's legs, father's eye, "if coal died");
# Virginia Tech Magazine Spring 1999 ("We won a medal at the National Science Fair"); The Business Standard Oct 20 2020 ("After my life in
# Coalwood," "a very tough engineering school"); e-WV entry 101; Clio 9419 and 58694 (Cape Coalwood); Wikipedia Coalwood / October Sky
# differences list (citing Hickam's own site); NASA History (Sputnik, Vanguard, Explorer, Space Act); Senate Historical Office (NDEA).
# <q>…</q> = his recorded spoken/interview words, verbatim from the cited outlet. <em>…</em> = his own written words (one short line from
# Rocket Boys, Delacorte 1998, in copyright: FAIR-USE FLAG, 9 words, k1). The fence, the machine shop, the slack dump, the fire, the
# strike, the stolen display and the last launch are confirmed as EVENTS by his site, e-WV, Clio and summaries of the memoir; the memoir's
# wording is not quoted, so those slides narrate in plain first person. MEMOIR version used for the fire (flare, no arrest); the film's
# detention/blackboard scene appears only in a game-over fact as "the film invented."
# Decisions (7): k3 Sputnik night (watch from the yard / "Eisenhower would never allow it" / radio only) · k5 the fence (keep building with
# five friends / obey Dad / build alone) · k9 the slack dump (take it on Dad's terms / keep launching in town / the football field at War) ·
# k12 the book (BOTH GOOD: teach myself the math AND work it with Quentin's "body of knowledge"; wrong = build by feel) · k14 the fire
# (BOTH GOOD: let Miss Riley speak for us AND go find what fell; wrong = stop launching for good) · k18 enter the fair (enter / private
# hobby / send Quentin alone) · k21 the stolen display (call home for new parts / explain to the judges / go home).
# <!-- VERIFY --> list (not fixed by a primary source, or sources conflict):
#   k3/kg2  the exact night of the pass (Oct 4 vs Oct 5, 1957) and that what Coalwood saw was the spent rocket body (standard Sputnik
#           history; not checked against NASA's Launius essay) — the slide says "a point of light," the fact says "most often"
#   k7      Mr. Bykovski: name and fate (sent underground for helping, later killed in the mine) rest on the memoir and summaries only;
#           whether the name is real or a composite is unconfirmed; the slide gives no date
#   k9      Dad's offer of the slack dump and the cement — Clio and e-WV; Clio's quoted line is second-hand and is NOT used in quotes
#   k13     1959 end of hoisting at Coalwood and the N&W pulling the tracks — Wikipedia Coalwood / Clio (secondary)
#   k15     the principal's calculus class after the fire; k16 the strike, the shutdown order and Mr. Caton's secret rocket — memoir
#           summaries only; the strike is undated in every source ("a strike during the rocket years")
#   k17     Freida Riley's birth year (1937) and Hodgkin's diagnosis "shortly before the 1960 fair" — Wikipedia mirror [1-SRC]
#   k19     county fair in Welch, state fair in Bluefield, judges "dismissive at first" — Guardian 1999 narration and e-WV
#   k20     Sonny in the Welch crowd on May 3, 1960 asking Kennedy about space — memoir summary only (WORDING UNVERIFIED; not quoted)
#   k21/k22 the theft at Indianapolis and the replacement parts on the morning train — memoir summaries only; the medals ("gold and
#           silver in propulsion") are Encyclopedia of Alabama; the Indianapolis venue/dates were not confirmed from Science Service records
#   k22     von Braun at the fair and the two missing each other — Wikipedia differences list citing Hickam's site
#   k23     the last Auk's altitude ("several miles": sources say four to six) and Dad pushing the button — memoir summaries
#   k26     Homer Sr.'s death (Sept 2, 1989, black lung) — Find a Grave index / Asia Times; Riley's death Aug 5, 1969 — Wikipedia mirror;
#           Columbia 1997 nozzle — VT Magazine 1999; WV Hall of Fame May 16, 2026 — Wikipedia citing WVVA
# Photo note: no public-domain photograph of Hickam, Coalwood in the 1950s, Big Creek High, Miss Riley or the boys exists. Coal-camp slides
# use Russell Lee's Aug 1946 Coal Mines Administration survey of McDowell County (NARA RG 245, 10–20 miles from Coalwood) and Marion Post
# Wolcott's Sept 1938 FSA photographs of Welch and Capels (McDowell County). card_hickam.jpg is Lee's "Children of miners on the fence,"
# Gilliam, Aug 13 1946 — a documented coal-camp scene, not a portrait. No period slurs appear in the quoted material.

ROUTE = dict(
    id="hickam", name="Homer Hickam", short="HICKAM", color="#E07A5F", music="price.mp3",
    role="Coalwood, West Virginia · the coal-camp kid who built rockets", years="1956–1960",
    portrait="card_hickam.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1956: Coalwood
add(id="k0", type="intro", year="COALWOOD, WEST VIRGINIA · 1956", title="HOMER HICKAM", photo="hickam_company_houses_capels_1938.jpg",
    lines=["I am Homer Hickam Jr. Everyone calls me Sonny. I am 13 years old. I live in Coalwood, a coal camp of about 2,000 people in a hollow in McDowell County, West Virginia.",
           "My father is superintendent of the Olga Coal Company mine. Every house in town belongs to the company, including ours. So do the store, the church and the doctor's office.",
           "<q>My father, grandfather, and great grandfather on both sides of the family were coal miners.</q> My grandfather lost both legs to a shuttle car in the mine. My father lost an eye to a snapped cable trying to reach trapped men.",
           "This year the company joins our mine underground to the Caretta mine next door. Coal is what Coalwood is for."],
    terms=[("COMPANY TOWN", "a town where one company owns the mine, the houses, the store and most of the jobs")],
    buttons=[dict(text="Begin", target="k1")])

add(id="k1", type="story", year="1956", title="THE COMPANY AND THE TOWN", photo="hickam_welch_shopping_1946.jpg",
    lines=["Saturdays we drive to Welch, the county seat, where the mining camps go to shop. Coalwood has the company store and nothing else. <em>The company and Coalwood were one and the same.</em>",
           "<q>It was kind of an unspoken thing: 'If you want to stay in this part of the country, you'll have to work in the mine.'</q>",
           "My father says it plainly: if coal died, the country died.",
           "My brother Jim plays football. I read books. <q>I was terrible in math at first.</q>"],
    terms=[("CAPTIVE MINE", "a mine owned by steel companies to feed their own mills; Olga sold its coal to the mills that owned it")],
    log="1956 — Coalwood: the company owns the house, the store and the job. Three generations of us went into the mine.",
    buttons=[dict(text="Continue", target="k2")])

add(id="k2", type="story", year="NOVEMBER 1956", title="TANKS IN BUDAPEST, DRILLS AT SCHOOL", photo="hickam_take_cover_drill_1962.jpg", tick="1956-hungary",
    lines=["November 1956. On the radio, Soviet tanks roll into Budapest and crush the Hungarian uprising. The same week British, French and Israeli forces are fighting Egypt over the Suez Canal.",
           "The Russians have had the atomic bomb since 1949. Schools across the country show the civil defense film <em>Duck and Cover</em> and practice getting under the desks.",
           "In Coalwood the danger we know is underground, not in the sky. Every family listens for bad news from the mine.",
           "I am 13. The Cold War is something on the radio."],
    terms=[("DUCK AND COVER", "the 1951 civil defense drill: drop under a desk and cover your head if the bomb flashes")],
    log="Nov 1956 — Hungary and Suez on the radio. Duck-and-cover in the schools. In Coalwood the danger is underground.",
    buttons=[dict(text="Continue", target="k3")])

# ---------------------------------------------------------------- October 1957: Sputnik
add(id="k3", type="decision", year="OCTOBER 4–5, 1957", title="SPUTNIK OVER COALWOOD", photo="hickam_sputnik_replica.jpg", tick="1957-sputnik",
    lines=["October 4, 1957. The Soviet Union has put a satellite into orbit: Sputnik, 184 pounds, a 23-inch ball with four antennas, beeping on the radio as it circles the Earth every 96 minutes.",
           "The newspaper prints the times it will pass over West Virginia. Dad says Eisenhower would never let anything Russian fly over Coalwood, and goes to the mine.",
           "Mom tells the neighbors. It is getting dark in the hollow."],
    terms=[("SPUTNIK", "the first artificial satellite, launched by the Soviet Union on October 4, 1957; it started the space race")],
    buttons=[dict(text="Go out in the yard with Mom and the neighbors and look for it.", target="k4", good=True,
                  log="Oct 1957 — I stood in the yard with the neighbors and watched Sputnik cross over Coalwood."),
             dict(text="Dad is right. Nothing Russian flies over Coalwood. Go to bed.", target="kg1"),
             dict(text="Stay by the radio for the beeps. From the bottom of a hollow you will see nothing.", target="kg2")])

add(id="kg1", type="gameover", cut="wopr", back="k3",
    lines=["I go to bed. Over the yard, a point of light crosses from one ridge to the other. Everybody in Coalwood sees it except me.",
           "Dad is at the mine. He does not see it either."],
    fact="What really happened: Sonny read the pass times in the paper, his mother told the neighbors, and a crowd gathered in the Hickam yard to watch. He said later: <q>I knew at that moment that somehow, some way, I wanted to be involved in this movement into space.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="kg2", type="gameover", cut="panic", back="k3",
    lines=["I sit by the radio. Beep. Beep. Out in the yard the neighbors are shouting that they can see it.",
           "A sound on the radio is not a light over the ridge."],
    fact="What really happened: he went outside and watched it cross the sky. What Americans saw that fall was most often the satellite's spent rocket body, far larger and brighter than the 23-inch sphere. Either way, he said, <q>I knew at that moment that somehow I wanted to be part of that great movement into space that Sputnik represented.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k4", type="story", year="OCTOBER 1957", title="A LIGHT OVER THE RIDGE", photo="hickam_neighbors_fence_capels_1938.jpg",
    lines=["It comes over the mountain, a point of light moving where the stars do not move. The yard goes quiet.",
           "<q>We were kids of the late 1950's. We were stuck in a coal camp and we were enthralled by the space race.</q>",
           "<q>If God himself had flown over Coalwood at that moment in his golden chariot I would not have been more impressed.</q>",
           "<q>And I knew at that moment that somehow I wanted to be part of that great movement into space that Sputnik represented.</q>"],
    log="Oct 1957 — A point of light over the ridge. I want to be part of that.",
    buttons=[dict(text="Continue", target="k5")])

add(id="k5", type="decision", year="OCTOBER 1957", title="THE FENCE", photo="hickam_children_fence_gilliam_1946.jpg", tick="1957-rocket", sfx="bank",
    lines=["My first rocket does not go up. It blows my mother's rose-garden fence apart.",
           "By morning the whole camp knows. The superintendent's boy blew up a fence. Men laugh about it at the mine.",
           "Dad tells me to stop. Mom tells me to keep going."],
    buttons=[dict(text="Keep going. Get five friends from school and build a better one.", target="k6", good=True,
                  log="Oct 1957 — The first rocket took out Mom's fence. Dad said stop. Mom said keep going. I kept going."),
             dict(text="Obey Dad. The superintendent's son does not blow up company property.", target="kg3"),
             dict(text="Build the next one alone and in secret, so nobody else gets in trouble.", target="kg4")])

add(id="kg3", type="gameover", cut="drill", back="k5",
    lines=["I put the powder away. The fence gets mended. The sky over Coalwood stays empty.",
           "I am back in line for the mine, where the superintendent's son belongs."],
    fact="What really happened: he kept building, with his mother's backing. <q>Eventually, I did it because I realized I had a need to learn things that seemed hidden from me.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="kg4", type="gameover", cut="fridge", back="k5",
    lines=["Alone, I build a bigger one and light it behind the house. It goes sideways.",
           "There is a new hole in a different fence, and nobody to help me figure out why."],
    fact="What really happened: he brought in five friends, Roy Lee Cooke, Sherman Siers, O'Dell Carroll, Billy Rose and Quentin Wilson. Quentin brought the method: <q>Quentin was the perfect foil as well as the ingredient needed to put some scientific rigor into our efforts.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k6", type="story", year="DECEMBER 6, 1957", title="THE BIG CREEK MISSILE AGENCY", photo="hickam_vanguard_explosion_1957.jpg",
    lines=["Six of us now: Roy Lee Cooke, Sherman Siers, O'Dell Carroll, Billy Rose, Quentin Wilson and me. We call ourselves the Big Creek Missile Agency, after Dr. Wernher von Braun's Army Ballistic Missile Agency in Huntsville, Alabama.",
           "We name our rockets Auk, after a bird that cannot fly. The first Auks live up to the name.",
           "December 6. On television the Navy's Vanguard rocket rises four feet off the pad at Cape Canaveral and explodes. The papers call it Flopnik. <q>SPUTNIK was a slap in the face for the country.</q>",
           "If I can learn to build a rocket that works, maybe I can <q>go hire on with Dr von Braun.</q>"],
    terms=[("VANGUARD", "the Navy's satellite rocket; its first launch blew up on live television on December 6, 1957")],
    log="Dec 1957 — Six of us: the Big Creek Missile Agency. Vanguard blows up on TV.",
    buttons=[dict(text="Continue", target="k7")])

add(id="k7", type="story", year="WINTER 1957–58", title="THE MACHINE SHOP", photo="hickam_miners_after_work_capels_1938.jpg",
    lines=["Our rockets need nozzles and casings we cannot make with hand tools. The company machine shop can make anything.",
           "A machinist named Mr. Bykovski does the work for us after hours. Our nozzles are <q>built in the machine shops of Coalwood, West Virginia.</q>",
           "When the company finds out, it sends Mr. Bykovski to work underground. Later he is killed in a mine accident.",
           "Coalwood does not stop for it."],
    terms=[("NOZZLE", "the shaped opening at the bottom of a rocket that turns burning gas into thrust")],
    log="Winter 1957–58 — Mr. Bykovski machines our nozzles. The company sends him underground for it.",
    buttons=[dict(text="Continue", target="k8")])

add(id="k8", type="story", year="JANUARY 31, 1958", title="EXPLORER", photo="hickam_explorer1_hoist_1958.jpg",
    lines=["January 31, 1958, late at night. Dr. von Braun's Army team puts Explorer 1 into orbit on a Jupiter-C from Cape Canaveral. The United States has a satellite.",
           "At one in the morning Pickering, Van Allen and von Braun hold a model of it over their heads for the cameras in Washington.",
           "In Coalwood our Auks go a few hundred feet, or sideways, or not at all. One comes down near the houses.",
           "<q>The Rocket Boys built on both their successes and failures, using the latter to learn what NOT to do.</q>"],
    terms=[("EXPLORER 1", "the first U.S. satellite, launched January 31, 1958, by von Braun's Army team")],
    log="Jan 31, 1958 — Explorer 1. Von Braun's team answers Sputnik. Our Auks still go sideways.",
    buttons=[dict(text="Continue", target="k9")])

# ---------------------------------------------------------------- 1958: Cape Coalwood
add(id="k9", type="decision", year="SPRING 1958", title="THE SLACK DUMP", photo="hickam_slag_heaps_capels_1938.jpg", tick="1958-cape",
    lines=["Our rockets are landing too close to people's houses. Dad offers a place: an abandoned slack dump down the hollow on company land, bulldozed flat, far from anyone. If we want to fire rockets, that is where.",
           "His terms: no more launches in town. The land is the company's. So is the cement he can let us have for a pad.",
           "It is a long walk, and a dead gray field of coal waste."],
    terms=[("SLACK", "the waste coal and rock dumped outside a mine")],
    buttons=[dict(text="Take the slack dump on Dad's terms. Build a pad and a blockhouse there.", target="k10", good=True,
                  log="1958 — We took the slack dump on Dad's terms and called it Cape Coalwood."),
             dict(text="Keep launching from the yard. The shop and the house are right here.", target="kg5"),
             dict(text="Launch from the Big Creek High football field in War. It is not company property.", target="kg6")])

add(id="kg5", type="gameover", cut="dust", back="k9",
    lines=["The next Auk goes up over the camp and comes down through somebody's roof. Nobody is hurt.",
           "The superintendent's son has just ended the Big Creek Missile Agency."],
    fact="What really happened: the boys took the slack dump, poured a concrete pad with cement the superintendent supplied, built a blockhouse and named it Cape Coalwood. Launching in town had to stop for the project to survive.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="kg6", type="gameover", cut="tackle", back="k9",
    lines=["We carry everything to the football field at War and set up on the fifty-yard line.",
           "The principal and the football coach meet us there. The season is on."],
    fact="What really happened: Cape Coalwood was a bulldozed slack dump in a narrow valley on company land, a long walk from town and from anyone's roof. The football field belonged to the school and to the team.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k10", type="story", year="1958", title="CAPE COALWOOD", photo="hickam_redstone_1958.jpg", sfx="bank",
    lines=["We call it Cape Coalwood. A concrete pad poured with the company's cement, a blockhouse, a launch rod. Mr. Caton and Mr. Ferro in the machine shop make our nozzles now.",
           "We try new fuels. The one that works we call zincoshine: zinc, sulfur and alcohol from a bootlegger up the hollow.",
           "<q>With our last designs, our rockets went supersonic within a half-second of ignition.</q> That is years off. This year an Auk that climbs straight is a victory.",
           "<q>Doing is the best way of learning!</q>"],
    terms=[("PROPELLANT", "the fuel a rocket burns to make thrust")],
    log="1958 — Cape Coalwood: a pad, a blockhouse and zincoshine. Auks that climb straight.",
    buttons=[dict(text="Continue", target="k11")])

add(id="k11", type="story", year="JULY 29, 1958", title="NASA, AND A LAW FOR SCHOOLS", photo="hickam_nasa_hq_1958.jpg", sfx="pen", tick="1958-nasa",
    lines=["July 29, 1958. President Eisenhower signs the National Aeronautics and Space Act. A civilian space agency, NASA, opens October 1 in an old house in Washington.",
           "September 2. The National Defense Education Act. Sputnik has scared Congress into paying for math, science and foreign-language teaching, and loans for college.",
           "Dr. von Braun's team will move from the Army to NASA. The men we named our agency after are becoming the space program.",
           "At Big Creek High a chemistry and physics teacher named Freida Riley has noticed what we are doing."],
    terms=[("NASA", "the civilian space agency created July 29, 1958, in answer to Sputnik"),
           ("NDEA", "the 1958 National Defense Education Act: federal money for science, math and language teaching, and student loans")],
    log="July 1958 — NASA is created. Sept — the NDEA pays for science in the schools.",
    buttons=[dict(text="Continue", target="k12")])

add(id="k12", type="decision", year="FALL 1958", title="THE BOOK", photo="hickam_sunday_school_welch_1946.jpg",
    lines=["Miss Riley puts a book in my hands: <em>Principles of Guided Missile Design</em>. It is full of calculus and trigonometry. Big Creek does not teach calculus.",
           "<q>Oh, Miss Riley. I had a huge crush on her.</q>",
           "<q>For instance, I was terrible in math at first.</q> Quentin is not. He keeps what he calls a body of knowledge, and he wants our rockets measured, not guessed."],
    terms=[("SCIENTIFIC METHOD", "test one change at a time, write down what happens, keep what works")],
    buttons=[dict(text="Teach myself the math at the kitchen table, one page of the book at a time.", target="k13", good=True,
                  log="Fall 1958 — Miss Riley's book. I started teaching myself the math at the kitchen table."),
             dict(text="Work it with Quentin. His body of knowledge is the only method we have.", target="k13", good=True,
                  log="Fall 1958 — Miss Riley's book. Quentin and I put numbers on every launch."),
             dict(text="Keep building by feel. The rockets fly or they do not; the math can wait.", target="kg7")])

add(id="kg7", type="gameover", cut="blank", back="k12",
    lines=["We keep guessing. The Auks keep going sideways, and nobody can say why this one and not that one.",
           "A pile of failures with no numbers on it is not a body of knowledge."],
    fact="What really happened: he worked through the book and Quentin kept the records. The 1960 National Science Fair project was titled <em>A Study of Amateur Rocketry Techniques</em>: measurements, not luck.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- 1959: the tipple, the fire, the strike
add(id="k13", type="story", year="1959", title="THE TIPPLE GOES QUIET", photo="hickam_coal_cars_welch_1946.jpg", sfx="wind",
    lines=["1959. Olga stops hoisting coal at Coalwood. The coal still comes out, but it rides underground to Caretta now, and the Norfolk & Western pulls up the tracks that served our town.",
           "Dad has been bringing in machines that do the work of men. <q>My father began the automation that ultimately would destroy the town he loved.</q>",
           "Men are laid off. The union and the company are at odds.",
           "I am doing calculus at the kitchen table."],
    terms=[("AUTOMATION", "machines replacing workers; in the mines it cut jobs even when coal output held")],
    log="1959 — The tipple goes quiet. The railroad pulls out. Dad's machines replace men.",
    buttons=[dict(text="Continue", target="k14")])

add(id="k14", type="decision", year="1959", title="THE FIRE ON DAVY MOUNTAIN", photo="hickam_welch_street_1946.jpg",
    lines=["A forest fire burns on Davy Mountain. State troopers come to Coalwood: an official says one of our rockets started it.",
           "If they are right, Cape Coalwood is finished, and the superintendent's son has cost the company. If they are wrong, somebody has to show it.",
           "Miss Riley says she will speak for us. Quentin says our rockets cannot reach three miles, and whatever fell on Davy Mountain, we can go find it."],
    buttons=[dict(text="Let Miss Riley speak for us. She knows what our rockets can and cannot do.", target="k15", good=True,
                  log="1959 — The Davy Mountain fire. Miss Riley stood up for us to the troopers."),
             dict(text="Go find what fell on Davy Mountain and prove what it was.", target="k15", good=True,
                  log="1959 — The Davy Mountain fire. Quentin and I went and found what really fell."),
             dict(text="Stop launching for good. It is the safe thing for Dad's job.", target="kg8")])

add(id="kg8", type="gameover", cut="paper", back="k14",
    lines=["We shut down Cape Coalwood. Nobody ever finds out what started the fire, so the story stays: the Rocket Boys burned Davy Mountain.",
           "The blockhouse rots. The book goes back to Miss Riley."],
    fact="What really happened: Miss Riley defended the boys, Quentin showed the object was an aeronautical flare dropped from an aircraft, and the police agreed the rockets could not fly three miles. The film <em>October Sky</em> invented the arrest and the blackboard scene.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k15", type="story", year="1959", title="THE FLARE", photo="hickam_miners_bus_welch_1938.jpg",
    lines=["What came down on Davy Mountain was an aeronautical flare, the kind dropped from an aircraft. Quentin shows it. Our rockets cannot fly three miles. We are cleared.",
           "Nobody arrests us. The troopers go back to Welch.",
           "After the fire the principal, Mr. Turner, agrees to start a calculus class at Big Creek.",
           "O'Dell has a saying: <q>A rocket won't fly unless somebody lights the fuse.</q>"],
    log="1959 — It was a flare, not an Auk. Cleared. Big Creek gets a calculus class.",
    buttons=[dict(text="Continue", target="k16")])

add(id="k16", type="story", year="1959", title="THE STRIKE", photo="hickam_miner_waiting_capels_1938.jpg",
    lines=["A strike shuts the mine. Nobody is paid. The town takes sides.",
           "A new boss over Dad orders the Big Creek Missile Agency shut down: no company shop, no company land, no company cement. Dad does what he is told.",
           "Mom works on Dad. I wait. In the shop, Mr. Caton builds our next rocket on his own time without telling anyone.",
           "Dad negotiates. The launches go on. When the strike ends, some of the laid-off men come back."],
    terms=[("STRIKE", "workers stopping work together to force the company to bargain")],
    log="1959 — A strike. The new boss shuts us down; Mom works on Dad; Mr. Caton builds a rocket in secret.",
    buttons=[dict(text="Continue", target="k17")])

add(id="k17", type="story", year="WINTER 1959–60", title="MISS RILEY IS SICK", photo="hickam_company_street_welch_1946.jpg",
    lines=["Miss Riley has been losing weight. The doctors say Hodgkin's disease. She is in her early twenties.",
           "She keeps teaching. She wants the Big Creek Missile Agency to enter the McDowell County science fair in Welch.",
           "<q>Also, the science fairs were not our motivating factor.</q> We build rockets because we want them to fly. But <q>our teacher Miss Riley wanted us to try.</q>"],
    log="Winter 1959–60 — Miss Riley has Hodgkin's disease. She wants us in the county science fair.",
    buttons=[dict(text="Continue", target="k18")])

# ---------------------------------------------------------------- 1960: the fairs
add(id="k18", type="decision", year="WINTER 1960", title="ENTER THE FAIR?", photo="hickam_miners_children_welch_1946.jpg",
    lines=["The county fair wants a display: boards, charts, hardware, a title. Ours would be <em>A Study of Amateur Rocketry Techniques</em>: three years of Auks, nozzles, fuels and numbers.",
           "The judges in Welch have never seen a rocket. Some of the boys would rather spend the time on the next Auk.",
           "Miss Riley is waiting for an answer."],
    buttons=[dict(text="Enter. Put three years of Auks on a board for the judges in Welch.", target="k19", good=True,
                  log="Winter 1960 — We entered the county science fair because Miss Riley wanted us to try."),
             dict(text="Keep the rockets a private hobby. The fair is a distraction from the next Auk.", target="kg9"),
             dict(text="Send Quentin alone. He keeps the body of knowledge; the rest of us keep building.", target="kg10")])

add(id="kg9", type="gameover", cut="clock", back="k18",
    lines=["We skip the fair. The next Auk flies fine. Nobody outside Coalwood ever hears of it.",
           "Miss Riley does not ask again."],
    fact="What really happened: they entered because <q>our teacher Miss Riley wanted us to try.</q> The project won the county fair, the state fair, and gold and silver medals in propulsion at the National Science Fair. The scholarships and engineering careers that followed ran through that fair.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="kg10", type="gameover", cut="broke", back="k18",
    lines=["Quentin sets up alone in Welch with a notebook and no hardware. The judges ask who built the rockets.",
           "He points at an empty chair."],
    fact="What really happened: the Big Creek Missile Agency entered as a group, and Sonny carried the display through the county, state and national fairs. Quentin's method and the machinists' hardware went to Welch together.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k19", type="story", year="SPRING 1960", title="WELCH, THEN BLUEFIELD", photo="hickam_bus_station_welch_1946.jpg", sfx="camera",
    lines=["The county fair in Welch. The judges are dismissive at first; then they read the numbers. First place.",
           "The state fair in Bluefield. First again. We qualify for the National Science Fair in Indianapolis in May.",
           "I will need a suit for Indianapolis.",
           "Three years ago this town laughed about a fence."],
    log="Spring 1960 — First at Welch, first at Bluefield. Indianapolis in May.",
    buttons=[dict(text="Continue", target="k20")])

add(id="k20", type="story", year="MAY 1–3, 1960", title="A SPY PLANE, AND A SENATOR IN WELCH", photo="hickam_miners_road_welch_1938.jpg", tick="1960-u2",
    lines=["May 1, 1960. An American U-2 spy plane is shot down over the Soviet Union. The pilot, Francis Gary Powers, is alive and in Russian hands. Eisenhower's summit with Khrushchev collapses.",
           "May 3. Senator John F. Kennedy, running in the West Virginia primary, speaks at the courthouse in Welch about coal and the men out of work. McDowell County's poverty is national news.",
           "I am in the crowd in my new suit. Later I will write that I asked him about going into space.",
           "He will win the primary on May 10."],
    terms=[("U-2", "the high-altitude American spy plane shot down over the USSR on May 1, 1960")],
    log="May 1960 — A U-2 shot down over Russia. Kennedy in Welch talking about coal.",
    buttons=[dict(text="Continue", target="k21")])

add(id="k21", type="decision", year="MAY 1960 · INDIANAPOLIS", title="THE NIGHT BEFORE JUDGING", photo="hickam_explorer1_satellite_1958.jpg",
    lines=["Indianapolis. The National Science Fair. Hundreds of displays from every state. Ours: <em>A Study of Amateur Rocketry Techniques</em>.",
           "The morning of judging I come to the hall and our table has been stripped. The nozzles and casings, the hardware three years of machinists made, are gone. Stolen in the night.",
           "The judges come at nine. Coalwood is 400 miles away."],
    buttons=[dict(text="Call home. Ask Mom to get the machine shop to make new parts and put them on the morning train.", target="k22", good=True,
                  log="May 1960 — Our hardware was stolen in Indianapolis. I called home. The machinists made new parts overnight."),
             dict(text="Show the charts and explain the missing hardware to the judges.", target="kg11"),
             dict(text="Pack up and go home. Without the hardware there is nothing to judge.", target="kg12")])

add(id="kg11", type="gameover", cut="gavel", back="k21",
    lines=["I stand beside a board full of numbers and an empty table and explain. The judge writes something and moves on.",
           "The medal goes to a display that still has its hardware."],
    fact="What really happened: he called home. His mother got the Coalwood machinists to make replacement nozzles and casings overnight, and they came by train the next morning. The medals were won on the replacement hardware.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="kg12", type="gameover", cut="brass", back="k21",
    lines=["I pack the boards and catch the train. Somewhere it passes a train carrying nothing from Coalwood, because I never asked.",
           "The table in Indianapolis stays empty."],
    fact="What really happened: he stayed and called home. The men of the Coalwood machine shop made a new set of parts overnight and put them on the morning train. <q>We won a medal at the National Science Fair.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="k22", type="story", year="MAY 1960", title="GOLD AND SILVER", photo="hickam_von_braun_1960.jpg", sfx="camera", tick="1960-fair",
    lines=["Mom calls the machine shop. The men of Coalwood make a new set of nozzles and casings overnight and put them on the morning train. The hardware is on the table when the judges arrive.",
           "<em>A Study of Amateur Rocketry Techniques</em> wins gold and silver medals in propulsion at the 1960 National Science Fair.",
           "Dr. von Braun is at the fair. Each of us is looking for the other. We miss.",
           "<q>We won a medal at the National Science Fair.</q>"],
    log="May 1960 — Gold and silver medals in propulsion. Von Braun was there; we never met.",
    buttons=[dict(text="Continue", target="k23")])

add(id="k23", type="story", year="JUNE 1960", title="THE LAST AUK", photo="hickam_blockhouse_1958.jpg", sfx="bank",
    lines=["June 1960. Graduation at Big Creek High, and one more launch at Cape Coalwood: the last Auk.",
           "Dad has never come to a launch. I ask him to push the button. He does.",
           "The Auk climbs and keeps climbing. It comes down several miles away.",
           "<q>By the time we launched our last rockets, I had taught myself calculus.</q>"],
    log="June 1960 — The last Auk. Dad pushed the button. Several miles.",
    buttons=[dict(text="Continue", target="k24")])

add(id="k24", type="story", year="SUMMER 1960", title="OUT OF THE HOLLOW", photo="hickam_miner_children_capels_1938.jpg",
    lines=["Three generations of my family went into the mine. I am going across the state line to Virginia Polytechnic Institute in Blacksburg to study engineering.",
           "<q>After my life in Coalwood, I needed to find my way in the world.</q> <q>My parents and teachers had provided me with a great basic education but now it was time for me to stand on my own.</q>",
           "<q>I went to a very tough engineering school known as Virginia Tech that was also a military college.</q>",
           "Coalwood goes on without its railroad. The mine has fewer men every year."],
    terms=[("VIRGINIA TECH", "Virginia Polytechnic Institute, Blacksburg; Hickam entered its Corps of Cadets in 1960")],
    log="Summer 1960 — Out of the hollow: Virginia Tech, engineering.",
    buttons=[dict(text="Continue", target="k25")])

add(id="k25", type="review", title="MY CHRONICLE", photo="hickam_explorer1_launch_1958.jpg",
    buttons=[dict(text="What really happened →", target="k26")])

add(id="k26", type="end", title="WHAT REALLY HAPPENED", photo="hickam_nbs_marshall_1993.jpg",
    lines=["Your route ends here: 1960.",
           "Homer Hickam graduated from Virginia Tech in industrial engineering in 1964, served as an Army officer in Vietnam in 1967–68 and earned the Bronze Star, and from 1981 to 1998 was an aerospace engineer at NASA's Marshall Space Flight Center in Huntsville, training Spacelab and Space Shuttle crews and diving in the Neutral Buoyancy Simulator with the Hubble repair astronauts. In 1997 a piece of one of his Auk nozzles flew in orbit aboard Columbia.",
           "His memoir <em>Rocket Boys</em> (1998) was a New York Times Notable Book; the film <em>October Sky</em> opened February 19, 1999, his 56th birthday. Freida Riley died of Hodgkin's disease in 1969 at 32. Homer Hickam Sr. retired as Olga's superintendent and died of black lung in 1989. The Coalwood mine closed in 1986.",
           "On May 16, 2026, the Rocket Boys were inducted into the West Virginia Hall of Fame. Hickam lives in Huntsville, Alabama."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
