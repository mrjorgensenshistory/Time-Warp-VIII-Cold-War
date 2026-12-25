# -*- coding: utf-8 -*-
# Route V — Ron Kovic, Massapequa, Long Island (the postwar-America route: born July 4, 1946; ships out for Vietnam Dec 1965; STOPS there)
# Sources (see research/kovic.md): Scheer Intelligence / KCRW interview, Truthdig Feb 20, 2016 (https://www.truthdig.com/?p=9898);
# ScheerPost Feb 19, 2016; "Live at Truthdig," June 29, 2016; Scheer Intelligence Jan 29, 2019 via AlterNet Feb 9, 2019
# (https://www.alternet.org/2019/02/forever-wars-and-debunking-the-great-con-of-american-patriotism); ScheerPost July 3, 2022; ScheerPost
# May 22 and July 4, 2026; Michael Dolan interview, American History magazine, Nov 2016 (HistoryNet); Tim Gilmer, New Mobility, June 2003;
# Truthdig Kovic/Stone/Scheer transcript; Gale Vietnam War Reference Library entry and Gale summary of Born on the Fourth of July
# (Encyclopedia.com); George Kirchmann, "The Farm District," Patch Massapequa, Aug 27, 2013; Wikipedia (Ron Kovic; Massapequa, NY; 3/7).
# Every <q>…</q> is his recorded spoken word from those interviews. <em>…</em> = his own written words: EXACTLY TWO memoir lines are used
# (v5 the birthday cake; v8 "We turned the woods into a battlefield"), both as quoted by Gale/Encyclopedia.com — FAIR-USE FLAG for Mike:
# Born on the Fourth of July (1976; Akashic 2005/2016) is in copyright; two short sentences, non-commercial classroom use, attributed.
# Kennedy's "Ask not…" (v11) is Kennedy's public speech, in plain quotation marks, not <q>.
# Decisions (7): v3 the new house, 1953 (Massapequa / stay in Ladysmith / a city apartment) · v6 the take-cover drill, c. 1956 (under the
# desk / run home / go to the window) · v11 "Ask not," Jan 1961 (the Marines someday / the Navy like my parents / the Peace Corps) ·
# v15 eighteen, July 4, 1964 (summer school first, then the Marines / enlist today without the diploma / the Yankees tryout) ·
# v17 the Levittown recruiting station, Sept 1964 (sign / keep the A&P job and wait for the draft / community college and a deferment) ·
# v19 Parris Island (finish / ask for a discharge) · v21 Camp Lejeune, 1965 (volunteer for Vietnam / wait my turn / put in for embassy duty).
# No both-good forks in this route. Cautious/unglamorous right answers: v6 (duck under the desk), v15 (summer school first), v19 is a 2-button fork.
# <!-- VERIFY --> list (not fixed by a primary source, or sources conflict):
#   v0/v3  the move to Massapequa c. 1953–54 and the house at 227 Toronto Ave built 1953 — Hofstra record (page blocked) + one real-estate listing;
#          the year of the move is not in any loaded source. GI Bill / VA financing of the house is NOT confirmed: the slides say only
#          "a new house in a new suburb, built for families like ours"; the GI Bill is taught in `terms`, not in his mouth.
#   v4     Eli Kovic's job title: Kovic says "A&P food store"; one paraphrase says "managed," three secondary sources say clerk/checker. Slides say "works at the A&P."
#   v4     "one of six children": "second of six" (Wikipedia/Gale) vs "five younger siblings" (AWTT/Biography) conflict.
#   v6     take-cover drills at his Massapequa elementary school specifically — no Kovic source; New York State schools held them; narrated, never voiced as his memory.
#   v9     Sputnik "mourned as an American loss" — Gale summary of the memoir, not a read page; hedged "the record says."
#   v12/v13 Cuban missile crisis and Nov 22, 1963 — no Kovic sentence exists; narrated.
#   v14    recruiters "a month before graduation" (Gale) — one visit, spring 1964.
#   v16    Eli got him a part-time supermarket job before graduation — Gale summary.
#   v15/vg8 "invited to try out for the Yankees" — Gale, single source.
#   vg9    monthly draft calls 1965 (under 10,000 early in the year; above 30,000 by fall) — Selective Service tables, teacher to confirm.
#   v18    arrival by train at Parris Island — Gale summary; the Yemassee station detail is not stated on screen.
#   v20    the pool-table "We're going to war" memory — Kovic dates it to Tonkin, which predates his enlistment; shown undated at Lejeune.
#   v21/vg12 "about 38,000 Marines in Vietnam, Dec 1965; about 70,000 by end of 1966" — USMC official history (Shulimson), teacher to confirm.
#   v22    "H&S Company, 3rd Battalion, 7th Marines" — AWTT / Wikipedia citing The Telegraph.
#   v24    hunger strike length (17 vs 19 days) is avoided on screen.
# No period slurs appear in the quoted material. No Vietnam combat is depicted; the route stops at the door in December 1965.

ROUTE = dict(
    id="kovic", name="Ron Kovic", short="KOVIC", color="#C9A0DC", music="price.mp3",
    role="Massapequa, Long Island · the boy the suburb raised for the Marines", years="1946–1965",
    portrait="card_kovic.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- the new suburb
add(id="v0", type="intro", year="MASSAPEQUA, LONG ISLAND · 1954", title="RON KOVIC", photo="kovic_levittown_aerial_1959.jpg", tick="1946-kovic-born",
    lines=["I am Ron Kovic. I am eight years old. We live in a new house on Toronto Avenue in Massapequa, on the south shore of Long Island, New York.",
           "<q>I was born on the Fourth of July, that's my real birthday.</q> July 4, 1946, in Ladysmith, Wisconsin.",
           "<q>My father and mother had both served in the Navy during World War II.</q> They met in the service. There are six of us children.",
           "The house is new. The street is new. The whole town is new. A few years ago most of this was potato farms."],
    terms=[("BABY BOOM", "the jump in American births after World War II, 1946 to 1964; 3.4 million babies were born in 1946 alone")],
    buttons=[dict(text="Begin", target="v1")])

add(id="v1", type="story", year="JULY 4, 1946 · LADYSMITH, WISCONSIN", title="THE COUNTRY'S BIRTHDAY", photo="kovic_magic_carpet_1945.jpg",
    lines=["<q>I had been born on the country's birthday.</q> Fireworks on my birthday, every year, as if the whole town came out for me.",
           "<q>I grew up very patriotic, both my mother and father had served in the Navy.</q> <q>That's how my family began, my parents met and were later married during the war years.</q>",
           "<q>Both of my uncles had served in the Navy during World War II, or were Marines.</q>",
           "Millions of men came home in 1945 and 1946. Millions of babies came the year after. I am one of them."],
    terms=[("GI BILL", "the 1944 law that paid returning veterans for college, job training, and low-interest home loans")],
    log="July 4, 1946 — Born on the country's birthday, to two Navy veterans.",
    buttons=[dict(text="Continue", target="v2")])

add(id="v2", type="story", year="AUGUST 29, 1949", title="THE SOVIET BOMB", photo="kovic_baker_1946.jpg", sfx="bank", tick="1949-bomb",
    lines=["August 29, 1949. The Soviet Union tests an atomic bomb of its own. For four years only the United States had one. In September President Truman tells the country.",
           "I am three. I know none of this. I know a kitchen, a yard, and the Fourth of July.",
           "The grown-ups know. From now on every argument between Washington and Moscow has the bomb standing behind it.",
           "The country is building: bombers and bomb shelters, and new houses by the hundred thousand for the men who came home."],
    terms=[("CONTAINMENT", "America's plan to stop communism from spreading past where it already was")],
    log="Aug 1949 — The Soviets have the bomb. I am three.",
    buttons=[dict(text="Continue", target="v2b")])

add(id="v2b", type="story", year="JUNE 25, 1950 – JULY 1953", title="KOREA", scene="korea", tick="1950-korea",
    lines=["June 25, 1950. North Korea invades South Korea. President Truman sends American troops under a United Nations flag and calls it a police action, not a war. In November, China comes in.",
           "April 1951: Truman fires General MacArthur for publicly disagreeing with him. The fighting settles along the 38th parallel and stays there for two more years.",
           "Men from every town go. Reservists who came home in 1945 are called back. I am four, then five, then six.",
           "The war ends in 1953 where it began. Nobody wins. 36,000 Americans are dead. I start school."],
    terms=[("38TH PARALLEL", "the line that divided North and South Korea before the war and after it")],
    log="1950–53 — Korea: a police action that ended where it began.",
    buttons=[dict(text="Continue", target="v3")])

add(id="v3", type="decision", year="1953", title="A NEW HOUSE IN A NEW SUBURB", photo="kovic_levittown_houses_loc.jpg", tick="1953-armistice",
    lines=["July 27, 1953. The fighting in Korea ends with an armistice at the 38th parallel, right where it started. The same year, my family moves.",
           "On Long Island, farmers are selling potato fields to builders. Nassau County had 658 farms in 1945; by 1969 there will be 83. Houses go up by the hundred, built for families like ours: a veteran, a wife, and a lot of children.",
           "Dad can get work at the A&P. There are jobs at the aircraft plants. The house has three bedrooms, a yard, and a street full of boys my age.",
           "Mom and Dad decide. Where do we live?"],
    terms=[("LEVITTOWN", "the first mass-built suburb, 17,000 houses on Long Island, 1947–51; Massapequa, eight miles east, was built the same way by many builders")],
    buttons=[dict(text="A new house in a new suburb on Long Island. We go to Massapequa.", target="v4", good=True,
                  log="1953 — We moved to a new tract house on Toronto Avenue, Massapequa, Long Island."),
             dict(text="Stay in Ladysmith, near the grandparents. Small-town Wisconsin is safe.", target="vg1"),
             dict(text="An apartment in the city, near the jobs. Rent, and save for later.", target="vg2")])

add(id="vg1", type="gameover", cut="broke", back="v3",
    lines=["We stay in Ladysmith. The town is the same size it was before the war. So is the paycheck.",
           "On Long Island, a street called Toronto Avenue fills up with other people's children."],
    fact="What really happened: the Kovics moved to 227 Toronto Avenue, Massapequa, a house built in 1953. Massapequa went from about 3,500 people in 1940 to about 40,000 in 1960, almost all of it families like theirs.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg2", type="gameover", cut="blank", back="v3",
    lines=["We take an apartment in the city. Six children, two bedrooms, a landlord who did not want children in the first place.",
           "The new houses out on the Island cost less a month than the rent."],
    fact="What really happened: millions of veterans' families left crowded city apartments for new suburbs in the late 1940s and 1950s. GI Bill home loans often made a new house cheaper per month than city rent. The Kovics went to Massapequa.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="v4", type="story", year="1954–1956 · TORONTO AVENUE", title="DAD AT THE A&P, MOM AT HOME", photo="kovic_ap_1956.jpg", tick="1956-interstate",
    lines=["Dad works at the A&P, the biggest grocery chain in the country. Long days. He comes home tired and goes back in the morning.",
           "Mom is home with the six of us. <q>I grew up in a lower-income, working family on Long Island.</q>",
           "Every family on the block is the same shape: a father who drives to work, a mother at home, children everywhere. Massapequa High School opens in 1955 because there are suddenly that many of us.",
           "June 29, 1956. President Eisenhower signs the Interstate Highway Act: 41,000 miles of new roads. The country is being built for cars and for families like ours."],
    terms=[("A&P", "the Great Atlantic & Pacific Tea Company, the largest supermarket chain in America in the 1950s"),
           ("INTERSTATE HIGHWAY ACT", "the 1956 law that paid for a national system of freeways, partly so cities could be evacuated in a nuclear attack")],
    log="1950s — Dad at the A&P, Mom at home with six of us. 1956 — The Interstate Highway Act.",
    buttons=[dict(text="Continue", target="v5")])

add(id="v5", type="story", year="SUMMER 1955", title="LITTLE LEAGUE AND MICKEY MANTLE", photo="kovic_little_league_1955.jpg",
    lines=["<q>I wanted to be a major league baseball player.</q> I play in the Massapequa Little League. Mickey Mantle plays center field for the Yankees, and I want to be him.",
           "I am a Cub Scout. On Memorial Day we march in the parade behind the men who were in the war. Everyone's father was in the war.",
           "July 4 is my birthday and the country's. <q>We'd eat lots of ice cream and watermelon and I'd open up all the presents</q> <em>and blow out the candles on the big red, white, and blue birthday cake.</em>",
           "Then the fireworks."],
    terms=[("LITTLE LEAGUE", "organized youth baseball, founded 1939; it spread to thousands of new suburbs in the 1950s")],
    log="1955 — Little League, Cub Scouts, Mickey Mantle, and a red, white and blue cake.",
    buttons=[dict(text="Continue", target="v6")])

# ---------------------------------------------------------------- the drill
add(id="v6", type="decision", year="c. 1956 · MASSAPEQUA ELEMENTARY SCHOOL", title="THE SIREN IN THE HALLWAY", photo="kovic_drill_1962.jpg",
    lines=["A siren goes off in the hallway in the middle of arithmetic. It is a drill. New York schools hold them: if the Soviets drop the bomb, this is what we do.",
           "The film the schools show has a cartoon turtle named Bert. He pulls into his shell when the flash comes. Duck, and cover.",
           "I am ten. The teacher is counting. Everybody is moving."],
    terms=[("DUCK AND COVER", "the 1951 civil-defense film and school drill: get under a desk, face down, hands over the back of your neck")],
    buttons=[dict(text="Under the desk, face down, hands over the back of my neck, like Bert.", target="v7", good=True,
                  log="c. 1956 — Take-cover drill. Under the desk, hands over my neck, like Bert the Turtle."),
             dict(text="Run for the door. Home is six blocks. Mom is there.", target="vg3"),
             dict(text="Go to the window. If there is a flash, I want to see which way it is.", target="vg4")])

add(id="vg3", type="gameover", cut="drill", back="v6",
    lines=["I run. The hallway is full of children going the other way, down. The teacher calls my name once.",
           "Six blocks is a long way in the time the film says you have."],
    fact="What really happened: Duck and Cover (Federal Civil Defense Administration, 1951) told children to duck and cover wherever they were when the flash came, never to run for home. New York schools drilled it through the 1950s and into the 1960s. No record says what Ron Kovic did in his drills; the drill itself is the record.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg4", type="gameover", cut="fridge", back="v6",
    lines=["I go to the window. The glass is the first thing a blast turns into pieces.",
           "The teacher pulls me down by the collar. In the film, Bert never looks."],
    fact="What really happened: on May 5, 1955, the government built a test town of houses, cars, and mannequin families at the Nevada Test Site and set off a 29-kiloton bomb over it to see what a blast did to a suburb. Windows went first. The drill said under the desk, away from the glass.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="v7", type="story", year="1954–1956 · THE LIVING ROOM", title="TELEVISION", photo="kovic_family_tv_1958.jpg", tick="1954-censure",
    lines=["There is a television in the living room now. Most houses on the block have one. We watch it together after supper.",
           "In 1954 the set shows the Army–McCarthy hearings, day after day: a senator who said communists were everywhere, and the lawyers who finally ask him if he has any decency. In December the Senate censures him.",
           "My show is I Led Three Lives: an FBI man pretending to be a communist, every week, catching spies next door.",
           "On television the enemy is always someone's neighbor. We lock the door anyway."],
    terms=[("McCARTHYISM", "accusing people of being communists without evidence; Senator Joseph McCarthy's hearings were on TV in 1954 and ended him")],
    log="1954 — Television: the McCarthy hearings, then I Led Three Lives.",
    buttons=[dict(text="Continue", target="v8")])

add(id="v8", type="story", year="1955–1956 · SATURDAY", title="JOHN WAYNE AND THE MIRROR", photo="kovic_wayne_1952.jpg",
    lines=["Saturday matinee: John Wayne in Sands of Iwo Jima. Audie Murphy in To Hell and Back. Sgt. Rock comic books under my bed.",
           "<q>I had grown up with John Wayne movies, 'Sgt. Rock' comic books, and a whole romanticizing of war.</q>",
           "<q>I remember standing in front of the mirror in my house in Massapequa in New York, practicing the salute at nine years old.</q> <q>And I was given the Marine Corps Guidebook when I was nine years old.</q>",
           "In the trees behind Toronto Avenue the boys on the block play war all summer. <em>We turned the woods into a battlefield.</em>"],
    terms=[("SANDS OF IWO JIMA", "the 1949 John Wayne movie about Marines in the Pacific, made with the Marine Corps' help")],
    log="1955 — John Wayne, Sgt. Rock, the Marine Corps Guidebook at nine, the salute in the mirror.",
    buttons=[dict(text="Continue", target="v9")])

add(id="v9", type="story", year="OCTOBER 4, 1957", title="SPUTNIK OVER LONG ISLAND", photo="kovic_sputnik_1957.jpg", tick="1957-sputnik",
    lines=["October 4, 1957. The Soviet Union puts a satellite into orbit. Sputnik: a metal ball the size of a beach ball, 184 pounds, beeping on the radio every 96 minutes as it passes over.",
           "It passes over Long Island. People stand in their yards at dusk looking for the moving light. The newspapers say the Russians are ahead.",
           "I am eleven. The record says the boys on my block took it as an American loss, as if we had lost a game. The grown-ups are quieter than that.",
           "A rocket that can put a ball in orbit can put a bomb on Massapequa. Nobody says it to the children. We hear it anyway."],
    terms=[("SPUTNIK", "the first artificial satellite, Soviet, October 4, 1957; it started the space race")],
    log="Oct 4, 1957 — Sputnik. The boys took it as a loss.",
    buttons=[dict(text="Continue", target="v10")])

add(id="v10", type="story", year="1958", title="NASA, AND SCIENCE HOMEWORK", photo="kovic_explorer1_1958.jpg", tick="1958-nasa",
    lines=["January 31, 1958. America answers with Explorer 1. July 29: President Eisenhower signs the law creating NASA. September: the National Defense Education Act sends money to schools for science and math.",
           "At school there is suddenly more arithmetic and a new science book. The country has decided that children are a weapon too.",
           "<q>I wasn't much of a student.</q> I am good at other things: handstands, wrestling, running, baseball.",
           "A boy in a West Virginia coal town is building rockets this year. I am building a batting stance."],
    terms=[("NDEA", "the National Defense Education Act, 1958: federal money for science, math and language teaching after Sputnik")],
    log="1958 — Explorer 1, NASA, and the NDEA. More math for all of us.",
    buttons=[dict(text="Continue", target="v10b")])

add(id="v10b", type="story", year="MAY 1960 · MASSAPEQUA HIGH SCHOOL", title="A FRESHMAN, AND A SPY PLANE", photo="kovic_u2_nasa.jpg", tick="1960-u2",
    lines=["May 1, 1960. A U-2 spy plane is shot down over the Soviet Union and its pilot, Francis Gary Powers, is captured alive. The summit meeting between Eisenhower and Khrushchev falls apart two weeks later.",
           "In September I start at Massapequa High School, the class of 1964. The school is five years old. So is almost everything in town.",
           "<q>I didn't particularly like school.</q> <q>Yeah, I was a varsity wrestler, and quite athletic.</q> Wrestling in the winter, pole vault on the track team in the spring.",
           "On the wall of the gym the Marines have a poster. I have had the Guidebook for five years."],
    terms=[("U-2", "the American high-altitude spy plane; one was shot down over the USSR on May 1, 1960")],
    log="1960 — Massapequa High, class of 1964. Wrestling, pole vault, the Marine poster in the gym.",
    buttons=[dict(text="Continue", target="v11")])

# ---------------------------------------------------------------- Kennedy
add(id="v11", type="decision", year="JANUARY 20, 1961 · THE LIVING ROOM", title="\"ASK NOT\"", photo="kovic_jfk_inaugural_1961.jpg", tick="1961-farewell",
    lines=["January 17. On television, President Eisenhower says goodbye and warns the country about something he calls the military-industrial complex. Three days later a new President stands in the snow and the cold without a coat.",
           "\"Ask not what your country can do for you. Ask what you can do for your country.\" He is 43. He was in the Navy, like my parents.",
           "<q>I remember how tremendously inspired I was watching John F. Kennedy's speech that day; I couldn't wait to serve my country.</q>",
           "I am fourteen. There are several ways to do what he is asking."],
    terms=[("MILITARY-INDUSTRIAL COMPLEX", "Eisenhower's farewell-speech name for the arms industry and the military together gaining too much power")],
    buttons=[dict(text="Serve in uniform when I am old enough. The Guidebook on my shelf says Marines.", target="v12", good=True,
                  log="Jan 20, 1961 — Kennedy: \"Ask not.\" I couldn't wait to serve my country. Marines."),
             dict(text="Serve the way my parents did, and the way he did. The Navy, when I am old enough.", target="vg5"),
             dict(text="Serve the new way he talked about in the campaign: a Peace Corps, without a rifle.", target="vg6")])

add(id="vg5", type="gameover", cut="paper", back="v11",
    lines=["I decide on the Navy. Mom and Dad's Navy, Kennedy's Navy. A ship, a sea bag, and no John Wayne.",
           "In the bottom drawer, a Marine Corps Guidebook I have had since I was nine goes on waiting."],
    fact="What really happened: his parents and uncles had been Navy and Marines, but the boy with the Marine Corps Guidebook enlisted in the Marines in September 1964. He said later that Kennedy's call and the movies he grew up on pointed the same way.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg6", type="gameover", cut="clock", back="v11",
    lines=["I decide on the Peace Corps. Teach somewhere far away, build a school, come home at 21.",
           "The application, when it comes, asks about college."],
    fact="What really happened: Kennedy created the Peace Corps by executive order on March 1, 1961, and most of its early volunteers were college graduates. Kovic needed summer school to finish high school with a general diploma. He chose the Marines.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="v12", type="story", year="OCTOBER 22–28, 1962", title="THIRTEEN DAYS", photo="kovic_jfk_quarantine_1962.jpg", tick="1962-cuba",
    lines=["Monday, October 22, 1962, 7 p.m. The President is on every channel. Soviet missiles are in Cuba, 90 miles from Florida. He orders a naval quarantine of the island.",
           "I am a junior at Massapequa High. We have practiced for this since grade school: the siren, the desk, the hands over the neck. This week nobody treats the drill as a game.",
           "New York City is the target everyone assumes. We are 30 miles from Manhattan. Every boy in school can do that arithmetic.",
           "Sunday, October 28. Khrushchev agrees to take the missiles out. The hallways are loud on Monday. Nobody says what they were thinking all week."],
    terms=[("CUBAN MISSILE CRISIS", "October 1962: thirteen days when the U.S. and USSR came closest to nuclear war over Soviet missiles in Cuba")],
    log="Oct 1962 — The missiles in Cuba. Thirteen days, 30 miles from the city.",
    buttons=[dict(text="Continue", target="v13")])

add(id="v13", type="story", year="NOVEMBER 22, 1963", title="DALLAS", photo="kovic_jfk_dallas_1963.jpg",
    lines=["Friday, November 22, 1963. Senior year. In the middle of the afternoon the loudspeaker says the President has been shot in Dallas, Texas. Then it says he is dead.",
           "Schools across the country let out early. The television networks stay on the air for four days without a commercial. The set in our living room stays on all weekend.",
           "He said ask what you can do for your country. He is 46. I am 17.",
           "I have one semester left and I am not going to graduate on time. <q>To graduate from high school, I had to go to summer school.</q>"],
    log="Nov 22, 1963 — Kennedy is killed. The television stays on all weekend.",
    buttons=[dict(text="Continue", target="v14")])

# ---------------------------------------------------------------- the recruiters
add(id="v14", type="story", year="MAY 1964 · THE GYM", title="TWO MARINES", photo="kovic_parris_island_1947.jpg", tick="1964-recruiters",
    lines=["A month before graduation, two Marines in dress blues come to the high school. The whole senior class goes to the gym to hear them.",
           "They stand straighter than anyone I have ever seen. The record says they told us there was nothing finer than the Marines, and that the President had asked what we could do for our country.",
           "<q>I felt a bit insecure, and I felt that I wanted my life to stand for something.</q> <q>I wanted my father and my mother and my family and all my friends to be proud of me.</q>",
           "<q>I was not a great student, there were not a lot of opportunities for me to go off to college.</q> The Marines do not ask about my grades."],
    terms=[("RECRUITER", "a serviceman whose job is signing up new enlistees; in 1964 recruiters visited public high schools as a matter of course")],
    log="May 1964 — Two Marine recruiters in the gym. I wanted my life to stand for something.",
    buttons=[dict(text="Continue", target="v15")])

add(id="v15", type="decision", year="JULY 4, 1964", title="EIGHTEEN", photo="kovic_mantle_1953.jpg",
    lines=["<q>I was 18 years old, and I had just turned 18 on the Fourth of July; the Independence Day is my birthday.</q> Fireworks again.",
           "Eighteen means I can enlist today without anyone's signature. The recruiter said so. I am in summer school for the credits I need for a general diploma.",
           "One account says I am invited to try out for the Yankees. Mantle was a kid from Oklahoma once.",
           "Dad says: <q>Get a job, do something with your life.</q>"],
    terms=[("GENERAL DIPLOMA", "a New York high-school diploma without the Regents exams; it did not open most college doors")],
    buttons=[dict(text="Finish summer school first. Get the diploma in August, then the Marines in September.", target="v16", good=True,
                  log="July 1964 — Eighteen. Summer school first; the diploma, then the Marines."),
             dict(text="Enlist today, on my birthday. The Marines take men without a diploma.", target="vg7"),
             dict(text="Take the Yankees tryout. The Marines will still be there if it fails.", target="vg8")])

add(id="vg7", type="gameover", cut="blank", back="v15",
    lines=["I sign on my birthday and skip the last weeks of summer school. No diploma.",
           "The Marines take me. My mother does not look at the paper for a long time."],
    fact="What really happened: he finished summer school and graduated from Massapequa High School with a general diploma, which he said he was ashamed of, and enlisted in September 1964, two months after his eighteenth birthday.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg8", type="gameover", cut="tackle", back="v15",
    lines=["I go to the tryout. There are two hundred boys with arms like mine, and some of them can hit a curveball.",
           "September comes. The recruiting station in Levittown is still open."],
    fact="What really happened: one account says he was invited to try out for the Yankees. He never played professional baseball. In September 1964 he and his father drove to the Marine recruiting station in Levittown.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="v16", type="story", year="AUGUST 1964", title="A DIPLOMA, AND THE GULF OF TONKIN", photo="kovic_maddox_1964.jpg", tick="1964-tonkin",
    lines=["August 2 and 4, 1964. The news says North Vietnamese torpedo boats attacked an American destroyer, the USS Maddox, in the Gulf of Tonkin. August 7: Congress passes a resolution giving the President power to use force in Vietnam. Two votes against.",
           "I finish summer school. <q>I was so ashamed of that general diploma.</q>",
           "Dad has gotten me a part-time job at a supermarket. The record says the Marine recruiting station is near it.",
           "<q>And also, I felt a subtle pressure from my father to do something with my life.</q>"],
    terms=[("GULF OF TONKIN RESOLUTION", "August 1964: Congress let President Johnson use military force in Vietnam without declaring war")],
    log="Aug 1964 — Tonkin. The general diploma. A supermarket job near the recruiting station.",
    buttons=[dict(text="Continue", target="v17")])

add(id="v17", type="decision", year="SEPTEMBER 1964 · LEVITTOWN, LONG ISLAND", title="THE RECRUITING STATION", photo="kovic_lbj_tonkin_1964.jpg", sfx="pen",
    lines=["Dad drives me to the Marine Corps recruiting station in Levittown. He comes in with me. The sergeant has the papers ready.",
           "Four years. Parris Island first. The sergeant says everything I have seen in the movies and more.",
           "Nassau Community College takes general diplomas. A student gets a deferment. The supermarket job is steady, and the draft is only taking a few thousand men a month.",
           "<q>And that pretty much led me to join the Marines.</q> Dad is waiting."],
    terms=[("THE DRAFT", "Selective Service: men 18 to 26 could be called up; college students could be deferred")],
    buttons=[dict(text="Sign the Marine enlistment papers with Dad beside me.", target="v18", good=True,
                  log="Sept 1964 — I signed at the Levittown recruiting station. Dad came in with me."),
             dict(text="Keep the supermarket job and let the draft decide. It may never call.", target="vg9"),
             dict(text="Enroll at the community college and take the student deferment.", target="vg10")])

add(id="vg9", type="gameover", cut="wopr", back="v17",
    lines=["I keep the job. I stock shelves and wait for a letter.",
           "The letter is coming either way. I have handed the choice to a draft board."],
    fact="What really happened: he signed in September 1964. Monthly draft calls that were a few thousand early in 1965 passed 30,000 by that fall as the war grew; waiting was not staying home, it was letting someone else choose when. In WarGames the computer learns that the only winning move is not to play; the draft board was not that computer.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg10", type="gameover", cut="gavel", back="v17",
    lines=["I enroll. Night classes, a deferment card, the supermarket by day.",
           "In the mirror on Toronto Avenue, a nine-year-old is still saluting."],
    fact="What really happened: college deferments kept many of his classmates out of Vietnam; he said there were not a lot of opportunities for him to go off to college. He enlisted in the Marines in September 1964 with his father beside him.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- Parris Island
add(id="v18", type="story", year="SEPTEMBER 1964", title="THE TRAIN SOUTH", photo="kovic_yellow_footprints.jpg", sfx="whistle",
    lines=["<q>I went to boot camp; I went to Parris Island, South Carolina, Marine Corps boot camp in September of '64.</q> The train south is the longest trip I have ever taken.",
           "The drill instructors are screaming before my feet are on the ground. The haircut takes a minute. Nobody says my name again for weeks.",
           "<q>I had no idea what going into the military service was really going to be like that first day.</q>",
           "<q>Boot camp was nothing like I thought it was going to be.</q>"],
    terms=[("PARRIS ISLAND", "the Marine Corps recruit depot in South Carolina, where every Marine east of the Mississippi has been trained since 1915")],
    log="Sept 1964 — Parris Island. Nothing like I thought it was going to be.",
    buttons=[dict(text="Continue", target="v19")])

add(id="v19", type="decision", year="FALL 1964 · PARRIS ISLAND", title="THE DRILL INSTRUCTOR", photo="kovic_drill_instructor.jpg",
    lines=["Weeks of it. The drill instructor owns the hours. Recruits who cannot keep up are set back to start over, or sent home with a discharge. It happens every week.",
           "This is not Sands of Iwo Jima. Nobody here is John Wayne, least of all me.",
           "A letter home could say the word. Dad would understand. Dad would also have to answer the neighbors."],
    buttons=[dict(text="Finish. Whatever this is, I signed for it.", target="v20", good=True,
                  log="Fall 1964 — I finished boot camp. Nobody here was John Wayne."),
             dict(text="Ask the drill instructor for a discharge. I am not suited for this.", target="vg11")])

add(id="vg11", type="gameover", cut="brass", back="v19",
    lines=["I ask. The drill instructor hears every word and does not change his face.",
           "The paperwork for the unsuited takes weeks. The train north takes a day. Toronto Avenue has heard."],
    fact="What really happened: he finished boot camp and went on to Camp Lejeune, North Carolina. The Marines he trained with went to Vietnam within a year, most of them without volunteering.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="v20", type="story", year="1965 · CAMP LEJEUNE, NORTH CAROLINA", title="THE POOL TABLE", photo="kovic_danang_1965.jpg",
    lines=["<q>I was stationed there for a while after boot camp.</q> Camp Lejeune: infantry training, then waiting.",
           "March 8, 1965. The first Marine combat battalions land at Da Nang, South Vietnam. It is on every television on the base.",
           "<q>And I was standing around a pool table with a bunch of Marines, and the television was on.</q> <q>And all of a sudden it became very quiet.</q> <q>We're going to war, we're going to war.</q>",
           "By summer there are tens of thousands of Marines in Vietnam. The ones at Lejeune know their turn is coming. The only question is when."],
    terms=[("DA NANG", "the South Vietnamese port where the first U.S. Marine ground units landed on March 8, 1965")],
    log="March 1965 — Marines land at Da Nang. Around the pool table: we're going to war.",
    buttons=[dict(text="Continue", target="v21")])

add(id="v21", type="decision", year="1965 · CAMP LEJEUNE", title="VOLUNTEER", photo="kovic_starlite_1965.jpg",
    lines=["There is a form. A Marine can request orders to Vietnam. Nobody has to; the Corps is sending whole battalions and every man at Lejeune will go in his turn.",
           "There are other forms too. Embassy guard duty, Sea School, a year somewhere with a clean uniform. Marines put in for those every week.",
           "<q>I believed in the war.</q> Our fathers won theirs. <q>I wanted to win in Vietnam at the time.</q>",
           "<q>I did not doubt my country.</q>"],
    buttons=[dict(text="Volunteer for Vietnam. Put the request in, and put it in again when it comes back.", target="v22", good=True,
                  log="1965 — I volunteered for Vietnam, and kept volunteering until they sent me."),
             dict(text="Wait my turn. Every Marine at Lejeune is going anyway; let the orders come.", target="vg12"),
             dict(text="Put in for embassy guard duty. Serve the country in a clean uniform somewhere.", target="vg13")])

add(id="vg12", type="gameover", cut="wopr", back="v21",
    lines=["I wait. Other men's names go up on the board. Mine does not, not yet.",
           "At home, nothing has changed except that I am the one who did not ask."],
    fact="What really happened: he volunteered repeatedly and was sent in December 1965. He was right that waiting was not avoiding: Marine strength in Vietnam grew from about 38,000 at the end of 1965 to about 70,000 a year later, and the men who waited went too. The choice was when, not whether. The only winning move was not on the form.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="vg13", type="gameover", cut="panic", back="v21",
    lines=["I put in for embassy duty. Dress blues, a marble lobby, a capital city somewhere.",
           "The Marine next to me gets my seat on the plane."],
    fact="What really happened: he said <q>I volunteered to go to Vietnam; I had never flown across the country before in my life,</q> and <q>I couldn't wait to go to Vietnam.</q> He was sent in December 1965 to the 3rd Battalion, 7th Marines.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- December 1965
add(id="v22", type="story", year="DECEMBER 1965 · TORONTO AVENUE", title="LEAVING THE HOUSE", photo="kovic_starlite2_1965.jpg", sfx="whistle", tick="1965-ships-out",
    lines=["<q>And I volunteered several times, and finally I was sent to Vietnam in December of 1965.</q> Orders: Headquarters and Service Company, 3rd Battalion, 7th Marines. They have been in Vietnam since July.",
           "Home on leave first. The same house. The same mirror. Then the flight west, the first of my life: <q>I had never flown across the country before in my life.</q>",
           "<q>And I couldn't wait to go to Vietnam.</q> I am nineteen. There are about 38,000 Marines in Vietnam this month and I have asked to be one of them.",
           "The door of the house on Toronto Avenue closes behind me. This is where this story stops."],
    log="Dec 1965 — Orders to 3/7. I left the house in Massapequa for Vietnam. I couldn't wait.",
    buttons=[dict(text="Continue", target="v23")])

add(id="v23", type="review", title="MY CHRONICLE", photo="kovic_little_league2_1955.jpg",
    buttons=[dict(text="What really happened →", target="v24")])

add(id="v24", type="end", title="WHAT REALLY HAPPENED", photo="kovic_wall_memorial.jpg",
    lines=["Your route ends here: 1965.",
           "Ron Kovic served a 13-month tour, volunteered for a second, and on January 20, 1968, during that second tour, was shot through the foot and then the spine near the DMZ. He was 21, paralyzed from the chest down, and spent more than a year in the Bronx VA hospital, which he found dirty, understaffed and short of supplies.",
           "At home he turned against the war he had believed in, joined Vietnam Veterans Against the War in 1971, and interrupted President Nixon's acceptance speech at the 1972 Republican convention from his wheelchair.",
           "He wrote Born on the Fourth of July in 1974 on a $42 typewriter; it was published in 1976, and Oliver Stone's film of it, with Tom Cruise as Kovic, came out in 1989 and won two Academy Awards. He turned 80 on July 4, 2026.",
           "The Vietnam Time Warp continues his story."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
