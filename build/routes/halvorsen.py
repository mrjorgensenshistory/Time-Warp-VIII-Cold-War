# -*- coding: utf-8 -*-
# Route — Gail S. Halvorsen, Garland, Utah (farm boy · 1st Lt., USAF C-54 pilot · the Berlin Airlift, 1948–49)
# Sources (all via research/halvorsen.md): CNN "Cold War" interview, Dec 18, 1995, National Security Archive transcript pp. 1–5
# (READ AT ORIGINAL; every <q>…</q> below is his recorded speech from that transcript unless noted); HistoryNet Q&A, 2009 (the
# fence, the first drop, the colonel, Tunner's "Keep doing it!"); his written account on the Gail S. Halvorsen Aviation Education
# Foundation site as reproduced by the American Legion (Feb 23, 2022) and NBC News (Feb 18, 2022) — the gum-and-wrapper lines, in <em>;
# Feb 2007 Air Force interview via American Forces Press Service / DVIDS (May 14, 2008); BFBS Forces News 1998 interview; army.mil
# June 14, 2019 and Nov 28, 2016; Air & Space Forces Magazine, March 2013 (Sowa, Elkins, the Mercedes letter, Tempelhof 1970–74);
# US Army Garrison Wiesbaden "Berlin Airlift 75" fact sheet (2024); State Dept Office of the Historian, Milestones: Berlin Airlift;
# Smithsonian NASM, "Supplying a City by Air"; UPI, Frankfurt, May 12, 1949; NATO declassified; Salt Lake Tribune / Deseret News /
# AP obituaries, Feb 17–22, 2022.
# Memoir (The Berlin Candy Bomber, 1990) lines reached the memo only through newspapers: WORDING UNVERIFIED, so they are narrated
# here without quotation marks ("Too soon it was a tiny speck", "Wish they wouldn't wave like that", the Haun "Halverson, what in the
# world…" version, "Almost everyone who had caught a parachute wanted us to come to dinner", "I was very late"). The Haun scene uses
# the HistoryNet 2009 wording, which the memo lists as read at the page.
#
# DECISIONS (7): h7 Brookley Field: volunteer for Berlin | h10 the day off: sleep or hitch to Berlin with the camera | h12 the fence:
# the jeep or the two sticks of gum | h14 the next day: wiggle the wings and drop | h16 Black Friday, Aug 13: Tunner's one-approach
# rule | h20 Mercedes Simon's letter | h22 January 1949: rotate home.  BOTH-GOOD fork: h20 (look for her house from the approach →
# h20b, or write to her; both are in the record, he looked, could not find it, and mailed candy and a letter on Nov 4, 1948).
# Cautious-right forks (per the Difficulty rule): h16 (fly the one approach, miss, go home with the load), h20 (mail the candy),
# h22 (go home on schedule). Wrong buttons → game-overs hg1–hg9. Cut keys used: clock, blank, drill, broke, brass, paper, wopr,
# fridge, panic.
#
# <!-- VERIFY --> list (slides hedge these; see research/halvorsen.md):
#  - birthplace: Salt Lake City (Wikipedia, Tribune, AP) vs Garland (Deseret); slide says born in Salt Lake City, raised at Garland
#  - date of the fence meeting: July 17, 18 or 19, 1948 by source; slides say "mid-July 1948"
#  - first Berlin flight July 12, 1948 and last Jan 3, 1949: GOE lithograph / Tribune only; slide says "July 12" with the memo's caveat
#  - TSgt Herschel Elkins at the flare chute: Air & Space Forces 2013 only; slides say "the crew chief" (HistoryNet)
#  - "Boxcars full of candy!" and the 3,000-lb rail car: AFPS/DVIDS 2008 only
#  - Little Vittles tonnage: 18–23 tons by source; slides say "more than 20 tons on roughly 250,000 parachutes"
#  - Easter Parade figures: 12,941 tons / 1,383 flights (NASM, Wikipedia) used; UPI says 12,940; the Army fact sheet 1,398 flights
#  - airlift deaths: 86 (Army fact sheet / Harrington) used on h26; other sources 57–101
#  - Cheney Award: award year 1948, presented 1949 by Gen. Vandenberg (GOE / Wikipedia); slide h23 says "for 1948"
#  - Congressional Gold Medal 2014 was the Civil Air Patrol WWII members' medal; the end slide says so
#  - death: Wednesday Feb 16, 2022 (foundation, AP); several outlets print Feb 17
#  - the Soviet Yak passes in the corridor are his own account (CNN p.3); no second source in the memo
# WORDING UNVERIFIED quotes NOT used as quotes: "Too soon it was a tiny speck", "I just had to learn to fly!", "Wish they wouldn't wave
# like that", "What I could do with thirty full sticks of gum!", "Halverson, what in the world have you been doing?", "I happily approved
# all such programs" (Tunner), "Kids who got half a stick looked like they just got a thousand bucks", "The whole world said that it was
# not possible…". Children's words at the fence are given only as his own rendering of them (CNN 1995 p.2).

ROUTE = dict(
    id="halvorsen", name="Gail Halvorsen", short="HALVORSEN", color="#6FA3D8", music="titans.mp3",
    role="Utah farm boy · C-54 pilot, the Berlin Airlift", years="1945–1949",
    portrait="card_halvorsen.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- Utah, the war
add(id="h0", type="intro", year="GARLAND, UTAH · 1945", title="GAIL HALVORSEN", photo="halvorsen_utah_barley_1940.jpg",
    lines=["I am Gail Halvorsen. I am 24 years old, a first lieutenant in the Army Air Forces, and I fly transports. I was born in Salt Lake City in 1920 and raised on small farms in Rigby, Idaho, and Garland, Utah, in the Bear River valley.",
           "I grew up in the Depression, thinning sugar beets. <q>I was a farm boy and my face down in the dirt all that time seeing the airplanes in blue - I wanted to be up there with them.</q>",
           "In the summer of 1939 a neighbor's biplane came low over our fields. I watched it until it was a speck. After that there was only one thing I wanted to do.",
           "I will fly for the rest of my life. The part of it that matters most takes eight months."],
    terms=[("THE GREAT DEPRESSION", "the 1930s collapse of the economy; a quarter of workers had no job")],
    buttons=[dict(text="Begin", target="h1")])

add(id="h1", type="story", year="1941 → JUNE 1944", title="WINGS", photo="halvorsen_cpt_students_1941.jpg",
    lines=["September 1941. I win a scholarship in a flying competition and earn my private pilot's license through the Civilian Pilot Training Program at the Brigham City airport. I join the Civil Air Patrol the same year.",
           "May 1942, five months after Pearl Harbor, I am sworn into the Army Air Corps. Called to active duty in 1943, I am sent to learn to fly with the British.",
           "<q>I learned to fly with the Royal Airforce, number three British flying training school, which were aimed at fighter aircraft application. But when I went back to the United States Airforce, they needed transport pilots. I said, 'Hey, I'll fly whatever you tell me.'</q>",
           "June 17, 1944. Miami, Oklahoma. I pin on both sets of wings, American and British. Eleven days after D-Day, I am a transport pilot."],
    terms=[("CIVILIAN PILOT TRAINING PROGRAM", "a 1939–44 federal program that taught college-age civilians to fly before the war needed them")],
    log="1941–44 — License at Brigham City, sworn in May 1942, wings June 17, 1944. A transport pilot.",
    buttons=[dict(text="Continue", target="h2")])

add(id="h2", type="story", year="AUGUST–SEPTEMBER 1945", title="TWO POWERS LEFT STANDING", photo="halvorsen_potsdam_big_three_1945.jpg", tick="1945-superpowers",
    lines=["I fly the South Atlantic ferry route: Natal in Brazil, Ascension Island, Africa. C-47s first, then the four-engine C-54. <q>My aeroplane I liked best was the C54 we used during the Berlin airlift.</q> <q>That was the Cadillac of transport operation.</q>",
           "In 1945 my friend Conrad Steffen, whom I taught to fly, is killed over Germany. I carry that.",
           "May 8, Germany surrenders. In July, at Potsdam outside Berlin, Truman, Churchill and Stalin divide Germany into four occupation zones. August 6 and 9, atomic bombs on Hiroshima and Nagasaki. September 2, Japan signs on the deck of the battleship Missouri.",
           "The war is over. Britain is broke, France and Germany are rubble, and two countries come out of it with the power to shape what comes next: the United States and the Soviet Union. They were allies in April. They are not friends in September."],
    terms=[("SUPERPOWER", "a country with the military and economic strength to act anywhere in the world")],
    log="Aug–Sept 1945 — The war ends. Two superpowers remain. Conrad Steffen is dead over Germany.",
    buttons=[dict(text="Continue", target="h3")])

add(id="h3", type="story", year="BROOKLEY FIELD, MOBILE, ALABAMA · MARCH 5, 1946", title="AN IRON CURTAIN", photo="halvorsen_truman_churchill_train_1946.jpg", tick="1946-iron",
    lines=["I am posted to Foreign Transport Operations at West Palm Beach, then to Brookley Field at Mobile, Alabama, flying C-54s on the Caribbean and South American runs.",
           "March 5, 1946. In Fulton, Missouri, with President Truman on the platform, Winston Churchill says an iron curtain has descended across Europe, from the Baltic to the Adriatic. Behind it, the Soviet Union runs Poland, Hungary, Romania, Bulgaria and the eastern third of Germany.",
           "Germany is split into four occupation zones: American, British, French, Soviet. Berlin, the old capital, sits more than 100 miles inside the Soviet zone, and it is split into four sectors too.",
           "I read about it between flights. I do not expect to see Germany again."],
    terms=[("IRON CURTAIN", "Churchill's name for the line dividing Soviet-controlled Eastern Europe from the West")],
    log="Mar 5, 1946 — Churchill's iron curtain speech. I fly C-54s out of Mobile.",
    buttons=[dict(text="Continue", target="h4")])

add(id="h4", type="story", year="MARCH 12, 1947", title="THE TRUMAN DOCTRINE", photo="halvorsen_truman_doctrine_1947.jpg", tick="1947-truman",
    lines=["March 12, 1947. President Truman stands before a joint session of Congress and asks for $400 million to help Greece, where communist guerrillas are fighting the government, and Turkey, which the Soviets are pressing for control of the straits.",
           "He says it must be the policy of the United States to support free peoples resisting takeover by armed minorities or outside pressure. The newspapers call it the Truman Doctrine.",
           "The idea behind it has a name in Washington now: containment. Do not try to roll the Soviets back. Stop them from spreading any farther.",
           "At Brookley Field we haul cargo and count the days to leave. Greece and Turkey are a long way from Mobile."],
    terms=[("TRUMAN DOCTRINE", "March 1947: U.S. aid to Greece and Turkey to stop communist takeovers"), ("CONTAINMENT", "the U.S. policy of stopping communism from spreading beyond where it already was")],
    log="Mar 12, 1947 — The Truman Doctrine. Aid to Greece and Turkey. Containment.",
    buttons=[dict(text="Continue", target="h5")])

add(id="h5", type="story", year="JUNE 5, 1947 → SEPTEMBER 1947", title="THE MARSHALL PLAN", photo="halvorsen_marshall_harvard_1947.jpg", tick="1947-marshall",
    lines=["June 5, 1947. At Harvard's commencement, Secretary of State George C. Marshall proposes that the United States pay to rebuild the economies of Europe, so that hunger and chaos do not hand the continent to the communists.",
           "Congress will call it the European Recovery Program. Everyone else calls it the Marshall Plan. The Soviets refuse it and forbid the countries they control to take it.",
           "On September 18, 1947, the Army Air Forces become a separate service, the United States Air Force. I am offered the choice to stay in. I stay.",
           "In the western zones of Germany the Americans and British have merged their zones into one. The Soviets call every step of this a plot against them."],
    terms=[("MARSHALL PLAN", "1947–51: U.S. money that rebuilt the economies of Western Europe")],
    log="June 1947 — The Marshall Plan. Sept 1947 — The Air Force is its own service. I stay in.",
    buttons=[dict(text="Continue", target="h6")])

# ---------------------------------------------------------------- June 1948: the blockade
add(id="h6", type="story", year="BERLIN · JUNE 24, 1948", title="THE BLOCKADE", photo="halvorsen_tempelhof_c47_terminal_1948.jpg", tick="1948-blockade",
    lines=["June 1948. The Western powers introduce a new currency, the Deutsche Mark, in their zones and in their sectors of Berlin. The Soviets answer with their own mark, and then with something else.",
           "June 24, 1948. Soviet forces cut every road, railway and canal from the western zones into West Berlin. No food, no coal, no medicine by land for 2.2 million people. Stalin is betting the West will leave.",
           "The Western right to drive or rail into Berlin was never written down. The one thing that was, in November 1945, is three air corridors, each twenty miles wide, from the western zones to the city.",
           "General Lucius Clay, the American commander in Germany, wants to force the road with an armed convoy. Washington says no. Instead, on June 26, the first C-47s fly flour into Tempelhof. The Americans call it Operation Vittles."],
    terms=[("BLOCKADE", "cutting off all land routes into West Berlin to starve it into Soviet hands"), ("AIR CORRIDOR", "one of three 20-mile-wide flight lanes the Soviets had agreed to in writing in 1945")],
    log="June 24, 1948 — Stalin blocks the roads to West Berlin. June 26 — The first planes fly in.",
    buttons=[dict(text="Continue", target="h7")])

add(id="h7", type="decision", year="BROOKLEY FIELD, MOBILE · LATE JUNE 1948", title="WHO WANTS TO GO?", photo="halvorsen_c54_skymaster_1948.jpg",
    lines=["Our squadron commander, Colonel Cassidy, calls us together. <q>Colonel Cassidy says, 'Hey, they're giving us trouble in Berlin, and they're going to cut of access and got to get some aeroplanes ready. Who wants to go?'</q>",
           "C-54 crews are needed in Germany now. The list already has a name on it: Captain Peter Sowa, married, two small children. I am single. My girl, Alta Jolley, is back in Utah and not writing as often as I would like.",
           "<q>Well I thought it would be two or three weeks at the most. I thought, our rotas are for twenty-eight days, so it couldn't be longer than twenty-eight days this thing would last.</q>",
           "Three years ago Germans killed my friend over their country. Now they want me to feed Germans."],
    buttons=[dict(text="Volunteer. Take Captain Sowa's place on the list.", target="h8", good=True,
                  log="June 1948 — I volunteered for Berlin and took Captain Sowa's place."),
             dict(text="Stay on the Caribbean run. Sowa's name is already on the orders.", target="hg1"),
             dict(text="Wait. If the Air Force needs me in Germany, it will cut the orders itself.", target="hg2")])

add(id="hg1", type="gameover", cut="clock", back="h7", photo="halvorsen_c54_skymaster_1948.jpg",
    lines=["I keep the Mobile run. Captain Sowa packs for Germany and says goodbye to two children.",
           "The airlift flies 278,000 missions. None of them is mine."],
    fact="What really happened: <q>So I volunteered to fly the airlift.</q> He took the place of Capt. Peter Sowa, a married father of two, and had less than a day to pack. His orders are dated July 10, 1948.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="hg2", type="gameover", cut="blank", back="h7", photo="halvorsen_c54_skymaster_1948.jpg",
    lines=["I wait for orders with my name on them. The Air Force fills the crews from the men who raised their hands.",
           "Mobile is warm in July. The news from Berlin is on the radio every night."],
    fact="What really happened: Halvorsen did not wait. He raised his hand the day Colonel Cassidy asked, and the volunteers were in Germany within two weeks.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- July 1948: Rhein-Main and Tempelhof
add(id="h8", type="story", year="RHEIN-MAIN → TEMPELHOF · JULY 12, 1948", title="TWENTY THOUSAND POUNDS OF FLOUR", photo="halvorsen_gatow_flour_children_1948.jpg", tick="1948-halvorsen", sfx="whistle",
    lines=["Rhein-Main air base, outside Frankfurt. Within a day of landing I am flying to Berlin. The record puts my first run on July 12, 1948: a C-54 with about 20,000 pounds of flour, ten tons, down the southern corridor to Tempelhof.",
           "I know what I think of Germans. <q>Who are these supermen? How they're going to come on board and unload that flour and steer us down and what are they going to be really like? So my feelings weren't too good towards the Germans - from day one.</q>",
           "Then the unloading crew climbs in. <q>Before they unload they came up to us, and would, almost tears in their eyes and looked at us like we're angels from heaven, put out their hand, and we didn't understand a word of the language but we understand the feeling.</q>",
           "<q>One that turned me around completely after just about two trips into Berlin.</q> <q>The people are people; it's the system that gets us fouled up.</q>"],
    terms=[("BERLIN AIRLIFT", "June 1948–Sept 1949: flying food, coal and supplies into West Berlin over the Soviet blockade")],
    log="July 12, 1948 — My first run into Tempelhof: ten tons of flour. The unloaders shook my hand.",
    buttons=[dict(text="Continue", target="h9")])

add(id="h9", type="story", year="TEMPELHOF · JULY 1948", title="THE APPROACH", photo="halvorsen_tempelhof_aerial_1948.jpg",
    lines=["Berlin needs 4,500 tons a day to live. A C-54 carries ten. <q>We just didn't have enough aircraft</q>, so <q>we were flying three round trips a day when it started</q>, with six or seven hours off between.",
           "<q>Hitler built the runway too short for us, and we had to come right over these old bombed-out buildings, come down very quickly and get on the ground. And with the load we had it was a real challenge. And of course in weather it was a special challenge.</q>",
           "Coal is two-thirds of everything we carry. <q>The coal dust would seep in on the floors and control cables, make it difficult to control the aeroplane. And the same with flour dust. So we flew with our escape hatches out in the back, suck out the dust.</q>",
           "Soviet fighters fly the corridors too. <q>You'd come up and have a Yak'd come head on with you, right nose to nose and the last minute would peel off.</q> <q>But they didn't shoot.</q>"],
    terms=[("TEMPELHOF", "the West Berlin airport in the American sector; the approach came in low over apartment blocks")],
    log="July 1948 — Three round trips a day. Coal dust in the cables. Yaks in the corridor.",
    buttons=[dict(text="Continue", target="h10")])

add(id="h10", type="decision", year="RHEIN-MAIN · MID-JULY 1948 · NOON", title="SIX HOURS OFF", photo="halvorsen_rheinmain_c47s_loading_1948.jpg",
    lines=["Three runs are done. I have six hours before the next one. Every other pilot in the barracks is asleep.",
           "I brought an 8-millimeter movie camera from the States. I have never seen Berlin from the ground: the Brandenburg Gate, the Reichstag, the bunker where Hitler died. A friend's plane is loading for Tempelhof right now, and a jeep can be had at base operations on the other end.",
           "Sleep is what the flight surgeon would order. Twenty-eight days is what I expect to be here."],
    buttons=[dict(text="Sleep the six hours. The next run is at dark, over bombed-out buildings.", target="hg3"),
             dict(text="Take the camera. Ride along to Berlin and film the approach from the ground.", target="h11", good=True,
                  log="Mid-July 1948 — I gave up my six hours of sleep and rode to Berlin with a movie camera.")])

add(id="hg3", type="gameover", cut="drill", back="h10", photo="halvorsen_rheinmain_c47s_loading_1948.jpg",
    lines=["I sleep. It is the sensible thing. The movie camera stays in my bag for twenty-eight days.",
           "At the Tempelhof fence that afternoon, about thirty children watch the planes come in. Nobody stops to talk to them."],
    fact="What really happened: <q>Instead of going to bed for the six hours I had, I just jumped on my friend's aeroplane at noon one day, headed back to Berlin, started shooting movies at the fence at Tempelhof.</q> Years later he said: <q>Little decisions put your foot on the path to wherever you are going to end up.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- the fence
add(id="h11", type="story", year="TEMPELHOF · THE SAME AFTERNOON", title="THE FENCE", photo="halvorsen_tempelhof_crowd_watches_1948.jpg",
    lines=["I stand at the barbed wire at the end of the runway, filming the C-54s dropping in over the apartment blocks. <q>Kids came up on the other side of the barbed wire, look at me in the uniform, the building behind them, runway right behind us.</q>",
           "About thirty of them, eight to fourteen years old. Some speak English from school. <q>'How many sacks of flour have you got?', you know, 'How's it going to be tomorrow? More aeroplanes?'</q>",
           "Then they tell me what they want, the way I remember it: <q>Some day we'll have enough to eat. Just give us a little. Just don't give up on us when the weather gets bad. But we can get along without enough to eat. Some day we'll have enough. But if we lose our freedom we may never get it back.</q>",
           "<q>These kids were eight to fourteen years old and blew my mind with their maturity, understanding of what was important. They'd seen enough of Hitler; they saw what Stalin was doing across the border.</q>"],
    log="Mid-July 1948 — Thirty children at the Tempelhof fence. They asked about flour, and about freedom.",
    buttons=[dict(text="Continue", target="h12")])

add(id="h12", type="decision", year="THE FENCE · AN HOUR LATER", title="TWO STICKS OF GUM", photo="halvorsen_berlin_children_airlift_game_1948.jpg",
    lines=["I have talked to them for an hour. My jeep is waiting two miles away at base operations, and I have the Brandenburg Gate, the Reichstag and the bunker to film before my next run.",
           "<q>'Holy Cow, kids, I gotta get out of here. I got a jeep waiting, I want to get to Brandenburg Gate, the Reichstag and Hitler's bunker and sorry, but I got to run.' I started to run, and I got just about five steps and a little voice said, 'Hey these kids are really different. How come?'</q>",
           "<q>These kids, thirty of them, hadn't had gum and candy for months. And yet one of them wouldn't lower themself, not one would lower themselves and become a beggar, hold out their hand and say, 'Hey,' you know, 'give me, give me some, something so extravagant as gum and candy.'</q>",
           "<q>So I reached in my pocket instinctively, I had two sticks of gum.</q> Two sticks. Thirty children."],
    buttons=[dict(text="Keep running. The driver has waited an hour, and two sticks of gum for thirty kids is an insult.", target="hg4"),
             dict(text="Go back to the wire. Break the two sticks in half and hand them through.", target="h13", good=True,
                  log="Mid-July 1948 — I went back to the fence with two sticks of gum.")])

add(id="hg4", type="gameover", cut="broke", back="h12", photo="halvorsen_berlin_children_airlift_game_1948.jpg",
    lines=["I run for the jeep. I film the Brandenburg Gate, the Reichstag and the bunker. It is good footage.",
           "The two sticks of gum go stale in my pocket. Nobody in Berlin ever learns my name."],
    fact="What really happened: he went back. <em>All I had was two sticks of gum. I broke them in two and passed them through the barbed wire.</em> He said for the rest of his life that everything after came from those two sticks: <q>Those two sticks of gum changed my life.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h13", type="story", year="THE FENCE · MID-JULY 1948", title="THE WRAPPER", photo="halvorsen_with_berlin_children_1948.jpg", tick="1948-candy",
    lines=["<em>All I had was two sticks of gum. I broke them in two and passed them through the barbed wire.</em> Four half-sticks of Wrigley's Doublemint. Thirty children. No one grabs.",
           "<em>The result was unbelievable. Those with the gum tore off strips of the wrapper and gave them to the others.</em> <em>Those with the strips put them to their noses and smelled the tiny fragrance.</em> <em>The expression of pleasure was unmeasurable.</em>",
           "Standing there I hear myself make a promise I have no authority to keep. <em>I was so moved by what I saw and their incredible restraint that I promised them I would drop enough gum for each of them the next day as I came over their heads to land. They would know my plane because I would wiggle the wings as I came over the airport.</em>",
           "I run for the jeep. The driver is still there. I am very late, and I have just promised to drop things out of a United States Air Force aircraft on final approach."],
    log="Mid-July 1948 — Two sticks of gum in four pieces. I promised to drop more tomorrow and wiggle my wings.",
    buttons=[dict(text="Continue", target="h14")])

add(id="h14", type="decision", year="OVER TEMPELHOF · THE NEXT DAY", title="WIGGLE THE WINGS", photo="halvorsen_rigging_candy_parachutes_1948.jpg",
    lines=["Back at Rhein-Main I tell my co-pilot and my engineer. <q>My copilot and engineer gave me their candy rations.</q> <q>I made three handkerchief parachutes and tied strings tight around the candy.</q>",
           "Now we are on final into Tempelhof, in the three-minute stream of aircraft, with tons of flour behind us. Dropping anything from a plane on approach without authorization breaks the rules, and a colonel who finds out can ground a lieutenant.",
           "I can see the fence. The children are there. One rule says do not. One promise says do."],
    buttons=[dict(text="Fly a normal approach. A promise made at a fence is not an authorization. Explain at the fence next week.", target="hg6"),
             dict(text="Wiggle the wings. Crew chief: three parachutes out the flare chute, now.", target="h15", good=True,
                  log="July 1948 — I wiggled the wings and the crew chief pushed three handkerchief parachutes out the flare chute."),
             dict(text="Go around and ask Colonel Haun for permission first. One phone call from operations.", target="hg5")])

add(id="hg5", type="gameover", cut="brass", back="h14", photo="halvorsen_rigging_candy_parachutes_1948.jpg",
    lines=["I land clean and ask the colonel. He is running the busiest airfield in the world with a runway built too short, and a lieutenant wants to drop candy on it.",
           "The answer is the one I expected. The children at the fence watch a plane that does not wiggle."],
    fact="What really happened: he did not ask. <q>I didn't think you'd approve it</q>, he told his colonel later, and <q>I didn't want anybody to know about it.</q> The drops stayed secret for three weeks.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="hg6", type="gameover", cut="paper", back="h14", photo="halvorsen_rigging_candy_parachutes_1948.jpg",
    lines=["I fly a normal approach. The rule is the rule, and nobody can court-martial a man for keeping it.",
           "Thirty children wait at the wire for a plane that wiggles its wings. Then twenty. Then none."],
    fact="What really happened: <em>We wiggled the wings and delivered the goods the next day. What a jubilant celebration.</em> His worry afterward, by his own account, was that the children waving at the fence would give him away.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h15", type="story", year="TEMPELHOF · LATE JULY–AUGUST 1948", title="UNCLE WIGGLY WINGS", photo="halvorsen_wiesbaden_loading_c47s_1948b.jpg",
    lines=["<q>Three weeks we did it - three parachutes each time.</q> <q>Well, we couldn't buy very much gum and candy in the American military, so I'd have to wait a week.</q> <q>All week the kids were out there still waving, so I dropped it again and the crowd got bigger and bigger.</q>",
           "I tell no one outside the crew. <q>I didn't want anybody to know about it.</q> <q>I got concerned, because I made about three drops, and then word got around that somebody's dropping candy bars out of their airplane.</q>",
           "Letters begin to pile up at base operations at Tempelhof. They are addressed to Onkel Wackelflügel, Uncle Wiggly Wings, and to Der Schokoladenflieger, the Chocolate Flier.",
           "On July 28 Major General William H. Tunner arrives at Wiesbaden to take command of the airlift. He has run the Hump route over the Himalayas. He believes in schedules, not heroics."],
    terms=[("OPERATION VITTLES", "the American name for the Berlin Airlift; the British half was Operation Plainfare")],
    log="Late July–Aug 1948 — Three drops in three weeks. Letters to Uncle Wiggly Wings at base operations.",
    buttons=[dict(text="Continue", target="h16")])

# ---------------------------------------------------------------- Black Friday
add(id="h16", type="decision", year="OVER TEMPELHOF · AUGUST 13, 1948", title="BLACK FRIDAY", photo="halvorsen_c47s_unloading_tempelhof_1948.jpg",
    lines=["August 13, 1948. Rain, low cloud, radar trouble. A C-54 ahead of us overshoots and crashes at the end of the runway and burns. A second blows its tires braking to avoid it. A third lands on a runway still under construction.",
           "The tower starts stacking the arriving planes in circles over the field, 3,000 feet to 12,000 feet, in cloud, waiting for a gap. General Tunner is in one of them, and he is on the radio ordering every plane in the stack sent home to its base.",
           "From today his rule is this: one approach, by instruments, every time. If you miss it, you do not circle and try again. You go back down the corridor to Rhein-Main with your ten tons still aboard.",
           "We are next. The weather is at minimums. Berlin needs the load."],
    buttons=[dict(text="Fly the one instrument approach. If I miss it, take the ten tons back to Rhein-Main.", target="h17", good=True,
                  log="Aug 13, 1948 — Black Friday. Tunner's rule: one approach, miss it and go home with the load."),
             dict(text="Hold in the stack over Tempelhof and wait for a hole in the weather. The city needs this load today.", target="hg7")])

add(id="hg7", type="gameover", cut="wopr", back="h16", photo="halvorsen_tempelhof_planes_lined_up_aug1948.jpg",
    lines=["I hold in the stack. So does everyone. Thirty aircraft circle blind in the cloud over a city, each one three hundred feet from the next, while the runway below is on fire.",
           "On the radar screen we are a column of blips with nowhere to go."],
    fact="What really happened: Tunner broke up the stack that day and banned stacking for the rest of the airlift. One approach only; a missed approach meant flying the load home. The rule cut the accident rate, and the steady three-minute stream it produced is what let the lift reach 8,000 tons a day by spring.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h17", type="story", year="RHEIN-MAIN · AUGUST 1948", title="FLYING LIKE MAD, SIR", photo="halvorsen_rheinmain_c47s_loading_1948.jpg",
    lines=["A Berlin newspaper runs a photograph: a C-54 on final to Tempelhof with three small parachutes under it. The tail number is readable. <q>Holy cow, we're in trouble!</q>",
           "<q>He got a picture of my airplane and the parachutes and my Colonel saw it and he got angry with me.</q> Colonel James R. Haun, my squadron commander, calls me in. The way I tell it afterward: he asks what I have been doing. <q>Flying like mad, sir.</q> <q>I'm not stupid. What else you been doing?</q>",
           "I tell him. <q>I didn't think you'd approve it.</q> The trouble is not only the candy. <q>It turns out that the general had seen the article before the colonel.</q> <q>The general then told him, 'You'd better wake up, Colonel, because one of your pilots is dropping parachutes.'</q>",
           "General Tunner's verdict comes down the same line: <q>Keep doing it!</q> <q>I think the colonel was more upset that the general found out before he did than he was at what I did.</q>"],
    log="Aug 1948 — A newspaper photo gave me away. Colonel Haun was angry. General Tunner said keep doing it.",
    buttons=[dict(text="Continue", target="h18")])

add(id="h18", type="story", year="SEPTEMBER–OCTOBER 1948", title="OPERATION LITTLE VITTLES", photo="halvorsen_wiesbaden_trucks_loading_1948.jpg",
    lines=["The Air Force gives it a name, Operation Little Vittles, and Colonel Haun sets up a press conference in Frankfurt. <q>So we got all the stuff we could drop.</q> Crews across the squadron hand in their candy rations. The AP calls me the Lollipop Bomber.",
           "In Chicopee, Massachusetts, a college student named Mary Connors reads about it. <q>Then Mary Connors, a college student from Chicopee, Mass., got a hold of the confectioners association.</q> Her offer: <q>We'll tie up all the parachutes. Have the candy sent to us.</q> Schoolchildren in 22 schools tie handkerchiefs in a former fire station.",
           "<q>Before I got donations from big candy companies, the children of America were sending me donations.</q> By November a Chicopee paper counts 12 tons of candy and 3,600 parachutes shipped.",
           "October 31: crews drop candy over ten German cities. The Soviets complain to the State Department. Containment, it turns out, includes who the children of Berlin are waving at."],
    terms=[("PROPAGANDA", "information spread to win people over to a side; both sides used the airlift this way")],
    log="Sept–Oct 1948 — Little Vittles. Mary Connors and the Chicopee schoolchildren. Twelve tons of candy by November.",
    buttons=[dict(text="Continue", target="h19")])

add(id="h19", type="story", year="NOVEMBER 2, 1948", title="TRUMAN WINS", photo="halvorsen_truman_advisors_oval_office_1948.jpg", tick="1948-truman-wins",
    lines=["November 2, 1948. Every poll and nearly every newspaper has Governor Thomas Dewey of New York beating President Truman. The Chicago Tribune prints DEWEY DEFEATS TRUMAN before the votes are counted.",
           "Truman wins: 303 electoral votes to 189. He is the man who said, in June, that the United States would stay in Berlin, and who sent the planes instead of the tanks.",
           "<q>And of course we loved President Truman, the pilots.</q>",
           "Berlin's daily minimum has just been raised to 5,620 tons. Winter is coming, and Stalin has said winter will finish the job."],
    terms=[("ELECTION OF 1948", "Truman beat Dewey in the upset nobody predicted; he kept the Berlin policy")],
    log="Nov 2, 1948 — Truman beats Dewey. The pilots loved him.",
    buttons=[dict(text="Continue", target="h20")])

# ---------------------------------------------------------------- Mercedes: the both-good fork
add(id="h20", type="decision", year="TEMPELHOF · EARLY NOVEMBER 1948", title="A LETTER ABOUT CHICKENS", photo="halvorsen_tempelhof_aerial_1948.jpg",
    lines=["Hundreds of letters now. One is from a seven-year-old girl, Mercedes Simon, at 15 Hähnelstrasse, near the approach path. The planes frighten her chickens, she writes, so they will not lay. Could I drop candy in her yard instead? She describes the white chickens so I will know the house.",
           "Our approach crosses thousands of roofs. The drops happen at a few seconds' notice from the flare chute, in a three-minute stream, under Tunner's rules.",
           "A letter from one child, among hundreds, and a house I have never seen."],
    buttons=[dict(text="Look for the white chickens from the cockpit on the next approaches.", target="h20b", good=True,
                  log="Nov 1948 — I looked for Mercedes Simon's chickens from the approach."),
             dict(text="Write back. Mail her candy through the Berlin post with a letter.", target="h21", good=True,
                  log="Nov 4, 1948 — I mailed Mercedes Simon candy and a letter."),
             dict(text="Swing off the approach path over the Hähnelstrasse neighborhood and make her a special drop.", target="hg8")])

add(id="hg8", type="gameover", cut="fridge", back="h20", photo="halvorsen_tempelhof_aerial_1948.jpg",
    lines=["I take a ten-ton aircraft off the approach line, low, over a residential district, to find one yard with white chickens.",
           "The plane behind me is three minutes back and does not know where I went. The tower does."],
    fact="What really happened: he never left the approach. He looked for the house from the cockpit, could not find it among the roofs, and on November 4, 1948, mailed Mercedes a package of candy and a letter. She kept the letter. In 1972, as commander of Tempelhof, he knocked at 15 Hähnelstrasse and she showed it to him.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h20b", type="story", year="THE APPROACH · NOVEMBER 1948", title="THOUSANDS OF ROOFS", photo="halvorsen_tempelhof_crowd_watches_1948.jpg",
    lines=["Approach after approach I look down for a yard with white chickens. From the cockpit of a loaded C-54 coming in over the buildings, every yard is a yard.",
           "I cannot find it. I do not leave the line to look.",
           "On November 4 I do the only thing left."],
    buttons=[dict(text="Continue", target="h21")])

add(id="h21", type="story", year="NOVEMBER 4, 1948 → WINTER", title="WINTER", photo="halvorsen_tempelhof_c54s_snow_1948-49.jpg", sfx="wind",
    lines=["November 4, 1948. I mail Mercedes Simon a package of candy and a letter through the Berlin post. She keeps the letter. I will see it again in 24 years.",
           "The winter of 1948–49 is one of the worst fog winters on record. <q>Stalin says, 'Boy, wait till winter comes, it'll take care of the whole problem.' But we got in sophisticated radar, long range radar to space the aeroplanes in the corridor.</q>",
           "Ground Controlled Approach: a man at a radar screen talks us down through the cloud. <q>Very calm and soothing and in bad weather and being pushed around, this soothing voice, oh boy, it just relaxes you and then you can fly better.</q>",
           "<q>I think the worst cargo I ever flew was, was fifty gallon drums of gasoline.</q> <q>The best load we ever had was a load of bottled milk, be fresh whole milk for the kids in Berlin, and that was great.</q>"],
    terms=[("GCA", "Ground Controlled Approach: a radar operator on the ground talks the pilot down through fog")],
    log="Nov 4, 1948 — A letter to Mercedes Simon. Winter — Fog, radar, GCA voices, coal and gasoline and milk.",
    buttons=[dict(text="Continue", target="h22")])

# ---------------------------------------------------------------- January 1949: home
add(id="h22", type="decision", year="RHEIN-MAIN · JANUARY 1949", title="ROTATION", photo="halvorsen_berlin_coal_rations_1948.jpg",
    lines=["January 1949. My tour is up. The orders home are cut. Captain Lawrence Caskey will take over Little Vittles; the squadron, the candy companies and the Chicopee schoolchildren will keep it going without me.",
           "The blockade is not over. Stalin has not blinked. The fog is still on the corridors, and the kids are still at the fence. Alta's letters come more often now; I have asked her to marry me.",
           "A man can ask to extend. Pilots have."],
    buttons=[dict(text="Go home on schedule. Hand Little Vittles to Captain Caskey.", target="h23", good=True,
                  log="Jan 1949 — I rotated home and handed Little Vittles to Captain Caskey."),
             dict(text="Ask to extend until the blockade is lifted. The operation has my name on it.", target="hg9")])

add(id="hg9", type="gameover", cut="panic", back="h22", photo="halvorsen_berlin_coal_rations_1948.jpg",
    lines=["I extend. The operation does not need me; it has 22 schools and a candy association. Alta's letters get shorter.",
           "In April a wedding date in Las Vegas passes without me in it."],
    fact="What really happened: Halvorsen rotated home in mid-January 1949 (his last recorded airlift flight is dated January 3) and handed Little Vittles to Capt. Lawrence Caskey. He married Alta Jolley in Las Vegas on April 16, 1949. The operation ran on without him until May 13.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h23", type="story", year="UTAH · FEBRUARY 1949", title="HOME", photo="halvorsen_utah_boys_boxelder_1940.jpg",
    lines=["Mid-January 1949 I land in the United States to a welcome I did not expect: reporters, the Air Force, the newsreels. In February Utah gives me a homecoming, with re-enactment candy drops over Salt Lake City and Ogden.",
           "By my count we have dropped about 20 tons of candy so far. The total by the end will be more than 20 tons on roughly 250,000 small parachutes, by the Air Force's figure.",
           "The Air Force gives me the Cheney Award for 1948, the award for an act of valor, extreme fortitude or self-sacrifice in a humanitarian interest. General Hoyt Vandenberg, the Chief of Staff, presents it.",
           "I am 28. I went to Berlin hating Germans and came home with a mailbag of letters from German children."],
    log="Feb 1949 — Home to Utah. The Cheney Award for 1948.",
    buttons=[dict(text="Continue", target="h24")])

add(id="h24", type="story", year="WASHINGTON, D.C. · APRIL 4, 1949", title="NATO", photo="halvorsen_truman_nato_signing_1949.jpg", tick="1949-nato", sfx="pen",
    lines=["April 4, 1949. In Washington, the United States, Canada and ten Western European countries sign the North Atlantic Treaty. An attack on one is an attack on all.",
           "It is the first peacetime military alliance the United States has ever joined. The country that stayed out of Europe's quarrels for 150 years now promises to fight for them.",
           "The blockade did that. <q>The Berlin blockade brought the British and Americans and the French and the Germans together and brought them to a common goal and united them.</q>",
           "<q>If the Berlin airlift hadn't have happened ... if we'd have backed out of there, if the politicians had pulled back ... the world would be a different world today. It's just that clear in my view.</q>"],
    terms=[("NATO", "North Atlantic Treaty Organization, April 1949: a peacetime military alliance; an attack on one member is an attack on all")],
    log="Apr 4, 1949 — NATO signed. A peacetime alliance.",
    buttons=[dict(text="Continue", target="h25")])

add(id="h25", type="story", year="APRIL 16, 1949", title="THE EASTER PARADE", photo="halvorsen_tempelhof_planes_lined_up_aug1948.jpg",
    lines=["April 16, 1949. Las Vegas, Nevada. Alta Jolley and I are married.",
           "The same day, in Germany, General Tunner runs what the crews call the Easter Parade. His order, as I tell it later: <q>Hey, let's show 'em what we can do in one day.</q> In 24 hours the airlift lands 12,941 tons of coal in 1,383 flights, one landing every 62 seconds.",
           "<q>Well the Easter Parade on the 16th of April 1949 was the final straw for Stalin. It was a demonstration of what could be done now that the airlift had matured.</q>",
           "<q>It wasn't long after that that negotiations got very serious.</q> <q>Stalin was getting a black eye.</q>"],
    log="Apr 16, 1949 — I married Alta. The same day the Easter Parade landed 12,941 tons in Berlin.",
    buttons=[dict(text="Continue", target="h26")])

add(id="h26", type="story", year="MAY 12, 1949 · 12:01 A.M.", title="THE BLOCKADE LIFTS", photo="halvorsen_c47s_unloading_tempelhof_1948.jpg", tick="1949-lift",
    lines=["May 12, 1949, one minute past midnight. The barriers go up on the autobahn at Helmstedt. The first trains roll into West Berlin in 328 days. Stalin has lifted the blockade.",
           "By that night the airlift has flown 1,583,721 tons in 194,531 flights, the UPI reports from Frankfurt. The planes keep flying until September 30 to build a stockpile in case he tries again. Over the whole lift 86 airmen and civilians die in crashes, by the Air Force's count.",
           "Eleven days later, on May 23, the western zones become a country: the Federal Republic of Germany. Little Vittles makes its last drop on May 13.",
           "<q>The Berlin airlift was a major change in the world politics and shift in the Cold War era.</q> It was fought, and won, without a shot."],
    terms=[("FEDERAL REPUBLIC OF GERMANY", "West Germany, founded May 23, 1949 from the three Western zones")],
    log="May 12, 1949 — Stalin lifts the blockade. The planes fly on to September.",
    buttons=[dict(text="Continue", target="h27")])

# ---------------------------------------------------------------- review and end
add(id="h27", type="review", title="MY CHRONICLE", photo="halvorsen_with_berlin_children_1948.jpg",
    buttons=[dict(text="What really happened →", target="h28")])

add(id="h28", type="end", title="WHAT REALLY HAPPENED", photo="halvorsen_tempelhof_1989.jpg",
    lines=["Your route ends here: 1949.",
           "Gail Halvorsen stayed in the Air Force 31 years. From February 1970 to February 1974 he commanded Tempelhof Central Airport, the field he had flown into in 1948, and in 1972 he knocked at 15 Hähnelstrasse, where Mercedes Simon showed him the letter he had mailed her in 1948. He retired a colonel in 1974 and ran a Berlin–Utah student exchange from his farm at Spanish Fork.",
           "On February 8, 2002, he carried the German team's placard into the opening ceremony of the Salt Lake City Winter Olympics. In 2014 he received the Congressional Gold Medal awarded to the Civil Air Patrol's World War II members. <q>Look at me. I've had a lot of great things happen and met a lot of people, but really it's all because of two sticks of gum.</q>",
           "He died February 16, 2022, in Provo, Utah, at 101, and is buried in Provo City Cemetery. Berlin's mayor said his act had never been forgotten."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
