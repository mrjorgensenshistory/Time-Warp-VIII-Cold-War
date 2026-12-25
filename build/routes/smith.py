# -*- coding: utf-8 -*-
# Route M — Margaret Chase Smith, Skowhegan, Maine → the United States Senate (the Declaration of Conscience)
# Sources (see research/smith.md): the Declaration of Conscience, Congressional Record, 81st Cong., 2d sess., pp. 7894–95 (read in the
# Library of America reprint and the Margaret Chase Smith Library release copy) = every <q>…</q> on m12–m13; Senate Historical Office
# pages ("A Declaration of Conscience"; Byrd, Classic Senate Speeches; "Communists in Government Service"; "Have You No Sense of Decency?";
# censure table); history.house.gov biography; NARA Milestone Documents (S. Res. 301); Time, July 5 and Nov 22, 1954; Smith, Declaration of
# Conscience (Doubleday 1972, ed. W. C. Lewis Jr.) as quoted by LOA, the Senate Historical Office, HistoryNet and American Heritage =
# every <em>…</em> below. Third-party words (McCarthy, Truman, Welch, Acheson, Lewis) are attributed in the line itself.
# Framing: she is an anticommunist who objected to METHOD and EVIDENCE (she called the Hiss case a "proved case" in the speech itself,
# indicted the Democratic administration's "complacency," and introduced a 1953 bill against the Communist Party). The route never has
# the player accuse anyone, never argues Rosenberg or Hiss guilt (ticks only), and does not overclaim the speech: Korea buried it in
# three weeks; the payoff is persistence to the Dec 2, 1954 censure vote.
# Decisions (7): m2 run for the Senate against the state party vs stay in the House · m8 the photostats (BOTH GOOD: asking Joe for the
# proof and telling the liberals she thought he had something both really happened, in that spring) · m10 draft the speech with Lewis
# vs wait for a senior Republican vs name McCarthy · m11 the subway: go to the floor vs hold it vs shelve it · m17 the lost committee
# seat: absorb it vs fight it · m24 the 1954 primary: run on the record vs answer Jones in kind vs import help · m26 fly home for the
# censure vote vs finish the tour vs vote and then sign the apology card.
# Cautious-right forks (brief): m8 (ask for proof, not attack), m10 (name no senator), m17 (absorb the demotion), m24 (run on the record).
# <!-- VERIFY --> list (wording reaches us through secondary quotation, or a fact rests on one outlet):
#   m8  "It looked as if Joe was onto something disturbing and frightening." — memoir via Senate Historical Office (WORDING UNVERIFIED at the book)
#   m9  "Perhaps I'm stupid, Joe. But they don't prove a thing to me that backs up your charges." — memoir via LOA (WORDING UNVERIFIED)
#   m9  "Week after week went by … My doubts increased." / "Joe had the Senate paralyzed with fear." — memoir via HistoryNet (WORDING UNVERIFIED)
#   m9  dinner-invitation sentence — memoir via LOA / Smithsonian (WORDING UNVERIFIED)
#   m10 "I was a freshman Senator, and in those days, freshman Senators were to be seen and not heard." — memoir via Senate Historical Office (WORDING UNVERIFIED)
#   m11 McCarthy's "Remember Margaret, I control Wisconsin's twenty-seven convention votes!" — Senate Historical Office (Byrd); narrated, not <q>
#   m13 "two rows behind" (Senate) vs "three feet behind" (NYT via American Heritage) — line uses the Senate wording
#   m14 "Snow White and the Six Dwarfs" (Senate) vs "Seven Dwarfs" (memoir via LOA) — line uses the Senate wording
#   m17 the note slipped under her office door — HistoryNet only [1-SRC]; the line says "the record says"
#   m17 "January 1951" — HistoryNet plus LOA's "seven months after"; the Senate's Byrd text gives no month
#   m19 1952 donations returned — Brennan via Smithsonian [1-SRC]; hedged
#   m20 ammunition-shortage subcommittee (CSM) and the 1953 bill against the Communist Party (Smithsonian) — each [1-SRC]; hedged
#   m24 vote totals 96,457–19,356 — Wikipedia citing OurCampaigns; Time gives "five times as many votes" and 263 of 626 precincts
#   m25 "The Soviet leaders smile only with their faces…" — her See It Now report as printed by Time, Nov 22, 1954 (WORDING as Time prints it)
#   m25 "I certainly would not miss that session." — memoir via LOA (WORDING UNVERIFIED)
#   m26/mg12 the refused Republican apology card — Brennan via Smithsonian [1-SRC]; hedged
#   m27 last subway exchange "fellow travellers" — memoir via LOA (WORDING UNVERIFIED); narrated with "the record says"
#   m29 27 convention votes (House, Freeman) vs 26 (NARA Prologue) — line says 27

ROUTE = dict(
    id="smith", name="Margaret Chase Smith", short="SMITH", color="#D9A441", music="titans.mp3",
    role="Senator from Maine · the first one to say no to McCarthy", years="1948–1954",
    portrait="card_smith.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1948: the House, the lone no, the Senate run
add(id="m0", type="intro", year="SKOWHEGAN, MAINE → WASHINGTON · 1948", title="MARGARET CHASE SMITH", photo="smith_senate_portrait.jpg",
    lines=["I am Margaret Chase Smith. I was born December 14, 1897, in Skowhegan, Maine, the oldest of six. My father was the town barber. My mother waited tables and worked in a shoe factory.",
           "I never went to college. I was a telephone operator, a teacher, a newspaper clerk and the office manager of a woolen mill. In 1930 I married Clyde Smith, and in 1936 Maine sent him to Congress. I ran his office.",
           "In April 1940 Clyde was dying of heart disease and asked me to run for his seat. He died April 8. I won the special election in June. I have been Maine's congresswoman for eight years.",
           "It is 1948. I am fifty years old, a Republican on the House Armed Services Committee, and there is a Senate seat open in Maine."],
    terms=[("CONGRESSWOMAN", "a member of the House of Representatives; the House and the Senate together are Congress")],
    buttons=[dict(text="Begin", target="m1")])

add(id="m1", type="story", year="MARCH 23 → JUNE 12, 1948", title="THE LONE NO", photo="smith_1943.jpg", sfx="pen",
    lines=["Last July a bill went to Congress to give women regular status in the Army, the Navy, the Marine Corps and the new Air Force. Not reserve-only. Regular. I have carried it in the House Armed Services Committee.",
           "March 23. The House Armed Services Committee strikes the regular status out and retitles my bill the Women's Armed Services Reserve Act. The committee vote has exactly one no on it. Mine.",
           "I take it to the House floor. On May 19 the House puts the regular status back. The Senate passes it unanimously May 26; the House, 206 to 133, June 2. On June 12 President Truman signs it.",
           "Women can now serve in the regular armed forces of the United States. Six weeks later the President orders the armed forces desegregated."],
    terms=[("REGULAR STATUS", "a permanent place in the armed forces, with the same rank and pay rules as men; a reserve is called up only when needed")],
    log="June 12, 1948 — My women's regular-status bill signed. I cast the lone no in committee to get it there.",
    buttons=[dict(text="Continue", target="m2")])

add(id="m2", type="decision", year="MAINE · JUNE 1948", title="THE PARTY'S MAN", photo="smith_1940_sworn.jpg", tick="1948-blockade",
    lines=["Senator Wallace White is retiring. The Maine Republican organization has already picked its man for the seat: Governor Horace Hildreth. Two others are running too.",
           "Nobody in the party asked me. A woman has never been elected to the Senate without first being appointed to it. My campaign has no money to speak of; my slogan is a record, not a promise.",
           "The primary is June 21. Across the ocean, Stalin is about to close every road and railroad into West Berlin.",
           "If I run and lose, I lose the House seat too."],
    terms=[("PRIMARY", "the election inside a party that picks its candidate for the general election")],
    buttons=[dict(text="Run for the Senate against the governor and the state organization, on my record.", target="m3", good=True,
                  log="June 21, 1948 — I ran against my own party's governor for the Senate, and won the primary with more votes than my three rivals combined."),
             dict(text="Stay in the House. The seat is safe, the Armed Services work is unfinished, and the party will owe me.", target="mg1")])

add(id="mg1", type="gameover", cut="broke", back="m2",
    lines=["I stay in the House. Governor Hildreth takes the Senate nomination and the party is grateful.",
           "In 1950, when a senator from Wisconsin starts reading names, I am in the other chamber, and nobody there is listening to a congresswoman from Maine."],
    fact="What really happened: Smith ran against the state party's choice and won the June 21, 1948 primary with nearly 64,000 votes, more than her three rivals combined, then took the general election in September with 71 percent.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m3", type="story", year="SEPTEMBER 13, 1948 → JANUARY 3, 1949", title="THE ONLY WOMAN IN THE SENATE", photo="smith_truman.jpg", tick="1948-truman-wins",
    lines=["Maine votes in September. I win with 71 percent. I am the first woman elected to both houses of Congress, and the first to reach the Senate without being appointed to it first.",
           "November 2. The rest of the country votes. Every poll says Thomas Dewey. Harry Truman wins anyway, and the Democrats take back both houses.",
           "January 3, 1949. I take the oath in the Senate chamber. Ninety-six senators. One woman.",
           "I am put on the Committee on Expenditures in the Executive Departments. Its investigating subcommittee will matter more than anyone in this room knows."],
    terms=[("CONTAINMENT", "the American policy of stopping communism from spreading beyond where it already is")],
    log="Jan 3, 1949 — Sworn in. Ninety-six senators, one woman.",
    buttons=[dict(text="Continue", target="m4")])

# ---------------------------------------------------------------- 1949: the shocks
add(id="m4", type="story", year="APRIL 4, 1949", title="A PEACETIME ALLIANCE", photo="smith_nato_1949.jpg", tick="1949-nato",
    lines=["April 4. In Washington, the United States, Canada and ten European nations sign the North Atlantic Treaty. An attack on one is an attack on all. We have never joined a military alliance in peacetime before.",
           "Berlin is still fed by airplanes. Greece and Turkey hold because of American money. The Marshall Plan is rebuilding Western Europe. Containment is working, and it is expensive.",
           "At home the House Un-American Activities Committee has a case that will not go away. A former State Department official named Alger Hiss is accused of passing secrets to the Soviets in the 1930s. His first trial ends this summer with a hung jury.",
           "The Senate ratifies the treaty in July, eighty-two to thirteen."],
    terms=[("NATO", "the North Atlantic Treaty Organization: a peacetime military alliance of the United States, Canada and Western Europe, 1949")],
    log="Apr 4, 1949 — NATO signed. A peacetime alliance, the first in our history.",
    buttons=[dict(text="Continue", target="m5")])

add(id="m5", type="story", year="SEPTEMBER 23, 1949", title="THE BOMB IS NOT OURS ALONE", photo="smith_baker_1946.jpg", sfx="bank",
    tick="1949-bomb",
    lines=["September 23. President Truman announces that the Soviet Union has set off an atomic explosion. It happened August 29, in Kazakhstan. Our planes picked up the fallout in September.",
           "Most estimates said years away. Nobody said this year.",
           "In the Senate cloakroom the question is not how. The question is who told them.",
           "The federal loyalty program has checked millions of government workers since 1947 and found no spies. That does not reassure anyone this week."],
    terms=[("LOYALTY PROGRAM", "Truman's 1947 order that every federal employee be checked for ties to communist groups")],
    log="Sept 23, 1949 — The Soviets have the bomb. Three years early.",
    buttons=[dict(text="Continue", target="m6")])

add(id="m6", type="story", year="OCTOBER 1, 1949 → JANUARY 1950", title="CHINA, THEN HISS", photo="smith_hiss_1950.jpg", tick="1949-china",
    lines=["October 1. In Peking, Mao Zedong proclaims the People's Republic of China. The most populous country on earth is communist. Chiang Kai-shek's government retreats to the island of Formosa.",
           "In Washington the Republicans have a phrase for it: the loss of China. As if it had been ours to lose, and someone in the State Department had let it go.",
           "January 21, 1950. A New York jury convicts Alger Hiss of perjury: lying under oath about passing documents to a Soviet courier. Five years in prison. The Secretary of State, Dean Acheson, says he will not turn his back on Alger Hiss.",
           "Twelve days later Britain arrests a physicist named Klaus Fuchs, who worked at Los Alamos. He confesses to giving the Soviets the secrets of the bomb."],
    terms=[("PERJURY", "lying under oath")],
    log="Jan 21, 1950 — Hiss convicted. Fuchs confesses. The bomb, China, and now spies.",
    buttons=[dict(text="Continue", target="m7")])

# ---------------------------------------------------------------- 1950: Wheeling and the photostats
add(id="m7", type="story", year="WHEELING, WEST VIRGINIA · FEBRUARY 9, 1950", title="I HAVE HERE IN MY HAND", photo="smith_mccarthy_usia.jpg", tick="1950-wheeling",
    lines=["February 9. Joseph McCarthy, the junior senator from Wisconsin, speaks to the Ohio County Women's Republican Club in Wheeling. He tells them he has a list of 205 communists working in the State Department. \"I have here in my hand a list of 205.\"",
           "The next night on the radio the number is 57. On February 20, on the Senate floor, he talks for five hours. It is 57 cases, then 81. He reads none of the names.",
           "Joe came into the Senate two years before me. I count him a friend.",
           "The galleries are full. The reporters are filing. In two weeks the country knows his name."],
    terms=[("THE RED SCARE", "the fear, 1947 to 1954, that communists had secretly entered the government, the schools and the movies")],
    log="Feb 9, 1950 — Wheeling. Joe says he has a list: 205, then 57, then 81.",
    buttons=[dict(text="Continue", target="m8")])

add(id="m8", type="decision", year="FEBRUARY → MAY 1950", title="THE PHOTOSTATS", photo="smith_photostat_1950.jpg",
    lines=["Joe waves photostats on the floor: photographic copies of documents he says prove his cases. A Senate subcommittee under Millard Tydings, a Democrat, is looking into the charges. Republicans are lining up behind Joe.",
           "The record of my own first reaction, as I later write it: <em>It looked as if Joe was onto something disturbing and frightening.</em>",
           "Several liberal senators come to my office, one after another, and urge me to take issue with him. I am a Republican. He is a Republican. It is an election year.",
           "He is in the chamber now, with the folder under his arm."],
    terms=[("PHOTOSTAT", "a photographic copy of a document, made on a Photostat machine; the Xerox of 1950")],
    buttons=[dict(text="Ask Joe to show me the photostats. I want to see the proof before I decide anything.", target="m9", good=True,
                  log="Spring 1950 — I asked Joe to show me the photostats. I wanted the proof first."),
             dict(text="Tell the liberals who come to my office that I think he has something, and keep watching him.", target="m9", good=True,
                  log="Spring 1950 — I told the liberals I thought Joe had something in his charges. I kept watching."),
             dict(text="Join the senators attacking him on the floor this week. A Republican voice will carry.", target="mg2")])

add(id="mg2", type="gameover", cut="tackle", back="m8",
    lines=["I rise and attack Joe with the Democrats, three weeks after Wheeling, before I have read a page of what he claims to hold.",
           "Now I am the Republican who defended the State Department without evidence, in an argument about evidence."],
    fact="What really happened: in the first weeks Smith refused to join the senators attacking McCarthy. She later wrote that she had told the liberals who came to her office that she thought he had something in his charges. Then she asked him for the proof.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m9", type="story", year="SPRING 1950", title="THEY DON'T PROVE A THING", photo="smith_senate_1950.jpg",
    lines=["Joe brings me the photostats. I read them. The record of what I tell him, as I later write it: <em>Perhaps I'm stupid, Joe. But they don't prove a thing to me that backs up your charges.</em>",
           "He says he will bring more. He does not. <em>Week after week went by with charge after charge by Joe McCarthy which remained unproved. My doubts increased.</em>",
           "State Department employees are named on the floor, where no one can sue a senator for what he says. Men lose their jobs on an accusation. Guilt by association. Guilt by accusation.",
           "<em>Joe had the Senate paralyzed with fear.</em> People in this city have stopped accepting dinner invitations, in case Joe someday names someone who sat at the same table."],
    terms=[("CONGRESSIONAL IMMUNITY", "the Constitution's rule that a senator cannot be sued or prosecuted for anything said in debate")],
    log="Spring 1950 — I read Joe's photostats. They proved nothing. He never brought more.",
    buttons=[dict(text="Continue", target="m10")])

add(id="m10", type="decision", year="MAY 1950", title="WHO WILL SPEAK?", photo="smith_1943.jpg",
    lines=["No Democrat can answer Joe without looking like he is covering for Hiss. No senior Republican will answer him in an election year. The record of what I was, as I later write it: <em>I was a freshman Senator, and in those days, freshman Senators were to be seen and not heard.</em>",
           "The columnist Walter Lippmann and other newspaper friends tell me someone has to say it. Bill Lewis, my administrative assistant, has a legal pad.",
           "Senate rules forbid attacking another senator by name on the floor. And I still believe there are communists in the government. The Hiss case is real. The Fuchs case is real.",
           "May is nearly over."],
    buttons=[dict(text="Draft it myself with Lewis. Attack the methods, name no senator, and fault the Democrats' complacency too.", target="m11", good=True,
                  log="May 1950 — Bill Lewis and I drafted a statement. Methods, not names. Democrats and Republicans both."),
             dict(text="Wait. A freshman is seen and not heard. One of the senior Republicans will take this on before summer.", target="mg3"),
             dict(text="Draft it, and name McCarthy and his eighty-one cases one by one, with what each photostat does and does not show.", target="mg4")])

add(id="mg3", type="gameover", cut="clock", back="m10",
    lines=["I wait for a senior member to lead. The summer goes by. Then the year.",
           "The first censure resolution against Joe is introduced by a Republican in July 1954. The senior members waited four years. So did I."],
    fact="What really happened: no senior senator of either party took McCarthy on in 1950. Smith and her aide William C. Lewis Jr. drafted the Declaration of Conscience themselves and circulated it to six Republicans. Ralph Flanders's censure resolution did not come until July 30, 1954.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="mg4", type="gameover", cut="gavel", back="m10",
    lines=["I name him. I name the cases. The presiding officer stops me under the rules for impugning a fellow senator, and the story the next morning is a Republican fight, not a declaration.",
           "Joe answers in kind the same afternoon. He is better at it than I am."],
    fact="What really happened: Senate Rule XIX forbids a senator from imputing unworthy conduct to another senator in debate. Smith chose, as the Senate Historical Office puts it, not to attack McCarthy but to denounce the tactics. Her speech never says his name.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- June 1, 1950
add(id="m11", type="decision", year="JUNE 1, 1950 · ABOUT NOON", title="THE SUBWAY", photo="smith_mccarthy_mic_1954.jpg",
    lines=["The little subway car runs from the Senate Office Building to the Capitol. I get on with my folder. Joe gets on behind me.",
           "He looks at me and says: \"Margaret, you look very serious. Are you going to make a speech?\"",
           "<q>Yes, and you will not like it!</q>",
           "He answers: \"Remember Margaret, I control Wisconsin's twenty-seven convention votes!\" The 1952 convention. The talk of a woman on the ticket. He means it as a threat, and I hear it as one.",
           "Six Republicans have signed the statement in my folder. Bill Lewis is waiting upstairs with copies for the press gallery."],
    buttons=[dict(text="Go up to the floor and give the speech, with Joe two rows behind me.", target="m12", good=True,
                  log="June 1, 1950 — In the subway Joe asked if I was making a speech. Yes, and you will not like it."),
             dict(text="Hold it one week. Twenty-seven convention votes are worth one more round of signatures.", target="mg5"),
             dict(text="Shelve it. Keep the 1952 talk alive and let the Tydings committee finish its report.", target="mg6")])

add(id="mg5", type="gameover", cut="paper", back="m11",
    lines=["I hold the speech a week to gather more names. By Friday, Joe knows what is in it and the six who signed are getting telephone calls.",
           "The next week there are four signatures. The week after that, war in Korea, and no one is listening."],
    fact="What really happened: Smith gave the speech that afternoon, June 1, 1950, with six Republican signatures on the attached statement. North Korea invaded the South twenty-four days later, and the Senate Historical Office records that the speech then receded into the background.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="mg6", type="gameover", cut="wopr", back="m11",
    lines=["I put the folder away. The vice-presidential talk goes on for a while.",
           "In 1952 the ticket goes to Eisenhower and a senator from California named Nixon. The Senate goes four more years without a Republican saying it out loud."],
    fact="What really happened: Smith gave the speech. The 1952 Republican ticket went to Eisenhower and Richard Nixon anyway; the 1950 Newsweek cover asking whether she could be vice president came and went.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m12", type="story", year="THE SENATE FLOOR · JUNE 1, 1950", title="I SPEAK AS A REPUBLICAN", photo="smith_declaration_1950.jpg", sfx="camera", tick="1950-declaration",
    lines=["I stand at my desk. Joe sits two rows behind me. Fifteen minutes.",
           "<q>Mr. President, I would like to speak briefly and simply about a serious national condition. It is a national feeling of fear and frustration that could result in national suicide and the end of everything that we Americans hold dear.</q>",
           "<q>I speak as a Republican. I speak as a woman. I speak as a United States Senator. I speak as an American.</q>",
           "<q>The United States Senate has long enjoyed worldwide respect as the greatest deliberative body in the world. But recently that deliberative character has too often been debased to the level of a forum of hate and character assassination sheltered by the shield of congressional immunity.</q>",
           "<q>I think that it is high time that we remembered that the Constitution, as amended, speaks not only of the freedom of speech but also of trial by jury instead of trial by accusation.</q>"],
    terms=[("DECLARATION OF CONSCIENCE", "Smith's June 1, 1950 Senate speech against accusation without evidence; six Republicans signed its statement")],
    log="June 1, 1950 — The Declaration of Conscience. Trial by jury instead of trial by accusation.",
    buttons=[dict(text="Continue", target="m13")])

add(id="m13", type="story", year="THE SENATE FLOOR · JUNE 1, 1950", title="THE FOUR HORSEMEN OF CALUMNY", photo="smith_declaration_1950_p2.jpg",
    lines=["<q>Those of us who shout the loudest about Americanism in making character assassinations are all too frequently those who, by our own words and acts, ignore some of the basic principles of Americanism - The right to criticize. The right to hold unpopular beliefs. The right to protest. The right of independent thought.</q>",
           "<q>The Democratic administration has greatly lost the confidence of the American people by its complacency to the threat of communism here at home and the leak of vital secrets to Russia through key officials of the Democratic administration. There are enough proved cases to make this point without diluting our criticism with unproved charges.</q>",
           "<q>The Nation sorely needs a Republican victory. But I do not want to see the Republican Party ride to political victory on the Four Horsemen of Calumny - fear, ignorance, bigotry, and smear.</q>",
           "<q>As an American, I condemn a Republican Fascist just as much as I condemn a Democrat Communist.</q> Then the statement, signed by Tobey, Aiken, Morse, Ives, Thye and Hendrickson: <q>We are Republicans. But we are Americans first.</q>",
           "I sit down. Joe gets up and leaves the chamber without a word. A few senators come over. Most stay in their seats."],
    terms=[("CALUMNY", "a false statement made to ruin someone's reputation")],
    log="June 1, 1950 — Fear, ignorance, bigotry and smear. Six signed. Joe walked out without a word.",
    buttons=[dict(text="Continue", target="m14")])

add(id="m14", type="story", year="JUNE 1950", title="EIGHT TO ONE", photo="smith_portrait_usia.jpg",
    lines=["The mail comes in sacks. It runs eight to one in my favor. The Hartford Courant calls it a cool breeze of honesty from Maine. Newsweek puts me on the cover and asks whether a woman could be vice president.",
           "The other letters call me Moscow-loving. The Saturday Evening Post calls the seven of us the soft underbelly of the Republican Party.",
           "At a lunch at the Capitol, President Truman tells me: \"Mrs. Smith, your Declaration of Conscience was one of the finest things that has happened here in Washington in all my years in the Senate and the White House.\" He is a Democrat. I attacked his administration in the same speech.",
           "Joe does not answer on the floor. He gives the seven of us a name instead: Snow White and the Six Dwarfs. No vote is ever called on the Declaration. The Senate goes back to work."],
    log="June 1950 — Mail eight to one. Truman thanked me. Joe called us Snow White and the Six Dwarfs.",
    buttons=[dict(text="Continue", target="m15")])

# ---------------------------------------------------------------- Korea
add(id="m15", type="story", year="JUNE 25, 1950", title="KOREA", photo="smith_task_force_smith_1950.jpg", sfx="bank", tick="1950-korea",
    lines=["June 25, a Sunday. North Korean tanks cross the 38th parallel into South Korea. Seoul falls in three days. President Truman sends American planes, then ships, then soldiers, under a United Nations flag, without asking Congress for a declaration of war. He calls it a police action.",
           "The first American infantry to meet the North Koreans, a few hundred men from Japan, are overrun near Osan on July 5.",
           "Twenty-four days after my speech, nobody is talking about it. A country at war with communists abroad is not in a mood to argue about how it hunts them at home.",
           "On July 17 I accept a commission as a lieutenant colonel in the Air Force Reserve. In Congress the loyalty bills move faster than ever."],
    terms=[("POLICE ACTION", "Truman's name for the Korean War: a UN response to an invasion, fought without a declaration of war"),
           ("38TH PARALLEL", "the line of latitude dividing communist North Korea from South Korea")],
    log="June 25, 1950 — North Korea invades. The speech is buried under the war.",
    buttons=[dict(text="Continue", target="m16")])

add(id="m16", type="story", year="SEPTEMBER 15, 1950", title="INCHON", photo="smith_inchon_1950.jpg", tick="1950-inchon",
    lines=["September 15. General Douglas MacArthur lands the Marines at Inchon, behind the North Korean army, through thirty-foot tides that every planner said made it impossible. Seoul is retaken in two weeks. The North Korean army collapses.",
           "By October our troops are across the 38th parallel and driving north toward the Chinese border on the Yalu River. MacArthur says the boys will be home by Christmas.",
           "In New York, the FBI has arrested Julius Rosenberg, and then his wife Ethel, on charges of running a ring that passed atomic secrets to Moscow. Every charge Joe makes now sounds a little more possible.",
           "In November the Chinese come in."],
    log="Sept 15, 1950 — Inchon. By November the Chinese are in the war.",
    buttons=[dict(text="Continue", target="m17")])

add(id="m17", type="decision", year="JANUARY 1951", title="A NOTE UNDER THE DOOR", photo="smith_hungnam_1950.jpg", tick="1951-smith-removed",
    lines=["Three hundred thousand Chinese soldiers crossed the Yalu in November. The Marines fought their way out of the Chosin Reservoir in December and sailed from Hungnam with a hundred thousand Korean refugees on the decks. Seoul has fallen a second time.",
           "January. The record says it came as a note slipped under my office door after hours: I am off the Permanent Subcommittee on Investigations. Joe has given my seat to the newly elected senator from California, Richard Nixon. Seven months after the speech.",
           "Senate custom says a sitting member keeps her seat. He broke the custom. The Republican Policy Committee drops me too.",
           "The investigating subcommittee is where the hearings will be. I am now outside the room."],
    terms=[("SUBCOMMITTEE", "a small group of a committee's members that does the detailed work, including investigations")],
    buttons=[dict(text="Absorb it. Keep every roll call, keep the Armed Services work, and say nothing to the press.", target="m18", good=True,
                  log="Jan 1951 — Joe took my subcommittee seat and gave it to Nixon. I absorbed it and kept working."),
             dict(text="Take it to the floor. Demand that the Republican conference restore the seat under Senate custom.", target="mg7"),
             dict(text="Call the reporters. Let the country see what a Declaration of Conscience costs a senator.", target="mg8")])

add(id="mg7", type="gameover", cut="brass", back="m17",
    lines=["I take the seat fight to the Republican conference. The vote is on Joe's ground, in Joe's year, with the war going badly.",
           "I lose the vote and the headline is that the Senate backed McCarthy against Snow White."],
    fact="What really happened: Smith absorbed the demotion. She stayed on the parent committee, moved to Appropriations and Armed Services in 1953 as the first woman on both, and kept her record. McCarthy's Gallup approval was still 50 percent in January 1954; she outlasted him instead of fighting him on committee seats.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="mg8", type="gameover", cut="blank", back="m17",
    lines=["I call the press. The story runs for a day: woman senator complains about committee assignment.",
           "Joe runs the subcommittee for four more years either way, and now I am the one who made it personal."],
    fact="What really happened: Smith did not make a public fight of it. The Senate Historical Office records the removal in one sentence and her response in none; she went back to work and faced McCarthy's protégé in the 1954 primary instead.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m18", type="story", year="APRIL 1951", title="TRUMAN FIRES MACARTHUR", photo="smith_wake_1950.jpg", tick="1951-macarthur",
    lines=["April 5. Judge Irving Kaufman sentences Julius and Ethel Rosenberg to death for conspiracy to commit espionage. The appeals will take two years.",
           "April 11. President Truman relieves General MacArthur of all his commands. MacArthur has been saying in public, and in a letter read in the House, that the war should be carried into China. The President said no. The general kept saying it.",
           "MacArthur comes home to the biggest parades this country has seen and tells a joint session of Congress that old soldiers never die. I am in the chamber. The Senate holds hearings for weeks. The firing stands.",
           "The war goes on where it started, along the 38th parallel, in trenches."],
    terms=[("CIVILIAN CONTROL", "the rule that the elected President commands the generals, not the other way around")],
    log="Apr 11, 1951 — Truman fired MacArthur for disagreeing in public. The Rosenbergs were sentenced to death the week before.",
    buttons=[dict(text="Continue", target="m19")])

# ---------------------------------------------------------------- 1952–1953
add(id="m19", type="story", year="NOVEMBER 4, 1952", title="I SHALL GO TO KOREA", photo="smith_ike_1952.jpg", tick="1952-ike",
    lines=["All year, checks arrive from people in other states who want me to run for national office. The record says I send them back: I am in a Maine race, not a national one. The vice-presidential talk of 1950 does not come to anything.",
           "The Republicans nominate General Dwight Eisenhower. For vice president they pick Senator Richard Nixon of California, the man who has my subcommittee seat.",
           "In October Eisenhower promises that if elected, he will go to Korea himself. November 4, he wins 39 states. Republicans take the Senate.",
           "Joe is re-elected in Wisconsin. In January he will be a committee chairman."],
    log="Nov 4, 1952 — Eisenhower elected. Nixon is vice president. Joe will chair a committee.",
    buttons=[dict(text="Continue", target="m20")])

add(id="m20", type="story", year="JANUARY → MARCH 1953", title="THE CHAIRMAN", photo="smith_hearings_1954.jpg", tick="1953-stalin",
    lines=["January 1953. Joe becomes chairman of the Committee on Government Operations and of its Permanent Subcommittee on Investigations. The subcommittee I sat on. He hires a twenty-five-year-old lawyer named Roy Cohn as chief counsel. The hearings begin in February.",
           "I move to Appropriations and Armed Services, the first woman on either. The record says I chair a subcommittee on the shortage of ammunition in Korea, and that I introduce a bill to outlaw the Communist Party. I have not changed my mind about communists. I have changed my mind about Joe.",
           "March 5. Stalin dies in Moscow. Nobody knows what comes next.",
           "By summer the Democrats on Joe's subcommittee have walked out. He is running it alone."],
    terms=[("CHAIRMAN", "the senator who runs a committee: sets the hearings, calls the witnesses, hires the staff")],
    log="Jan 1953 — Joe is chairman now. Stalin dies in March. I keep my own committee work.",
    buttons=[dict(text="Continue", target="m21")])

add(id="m21", type="story", year="JUNE 19, 1953", title="SING SING", photo="smith_rosenbergs_1951.jpg", tick="1953-rosenbergs",
    lines=["June 19, 1953. After two years of appeals and a last-day stay lifted by the Supreme Court, Julius and Ethel Rosenberg are executed in the electric chair at Sing Sing prison, New York. He is thirty-five. She is thirty-seven. They leave two sons.",
           "They are the only American civilians executed for espionage in the Cold War. The judge said their crime was worse than murder, that it gave the Soviets the bomb years early and so caused the war in Korea.",
           "Decades from now, decoded Soviet cables will show Julius ran a spy ring. Ethel's part, and the death sentences, will still be argued.",
           "I named the Gold case among the proved cases in my speech. Proved cases are what Joe never had."],
    terms=[("ESPIONAGE", "spying: passing a country's secrets to another government")],
    log="June 19, 1953 — The Rosenbergs executed at Sing Sing.",
    buttons=[dict(text="Continue", target="m22")])

add(id="m22", type="story", year="JULY 27, 1953", title="THE 38TH PARALLEL", photo="smith_armistice_1953.jpg", tick="1953-armistice",
    lines=["July 27, 1953, at Panmunjom. After two years of talking and dying along the same line, the generals sign an armistice. The shooting stops at ten o'clock that night. Korea stays divided at the 38th parallel, almost exactly where it was in June 1950.",
           "Thirty-six thousand Americans are dead. Our prisoners come home through the summer. No treaty is ever signed.",
           "At home Joe's subcommittee is now investigating the United States Army. A Republican Army, under a Republican President who was its general.",
           "In Maine a Biddeford lawyer named Robert L. Jones, a protégé of Joe's, is getting ready to run against me in the Republican primary."],
    terms=[("ARMISTICE", "an agreement to stop fighting; not a peace treaty")],
    log="July 27, 1953 — Armistice at Panmunjom. Korea divided where it began.",
    buttons=[dict(text="Continue", target="m23")])

# ---------------------------------------------------------------- 1954
add(id="m23", type="story", year="APRIL 22 → JUNE 9, 1954", title="ON TELEVISION", photo="smith_welch_mccarthy_1954.jpg", sfx="camera", tick="1954-hearings",
    lines=["The Army says Joe and Roy Cohn pressured it for favors for a drafted staff member. Joe says the Army is holding the man hostage to stop his investigation. The Senate holds hearings on both charges, and ABC and DuMont carry them live. Thirty-six days. Twenty million people watch.",
           "In March, Edward R. Murrow spent a half hour of See It Now on film of Joe himself. Now the country sees him every afternoon: the interrupting, the point of order, the pile of papers.",
           "June 9. Joe attacks a young lawyer in the firm of the Army's counsel, Joseph Welch, who is not in the room. Welch answers him: \"Until this moment, Senator, I think I never really gauged your cruelty or your recklessness.\" And then: \"Have you no sense of decency?\"",
           "The gallery applauds. In January half the country approved of Joe. By August it is a third."],
    terms=[("McCARTHYISM", "accusing people of communism without evidence; named for Senator Joseph McCarthy")],
    log="Spring 1954 — The Army–McCarthy hearings on television. Have you no sense of decency?",
    buttons=[dict(text="Continue", target="m24")])

add(id="m24", type="decision", year="MAINE · JUNE 21, 1954", title="BARE KNUCKLES", photo="smith_1961_usnwr.jpg",
    lines=["Robert L. Jones is running against me for the Republican nomination. Joe introduced him to Maine. He calls his campaign bare knuckles, and he insists he is not Joe's boy. Joe does not come to Maine to campaign for him. Joe does not need to.",
           "The national press is in Maine to see whether McCarthy's man can take a Republican seat away from the Republican who crossed him first.",
           "I take no campaign contributions. I never have.",
           "The primary is the same week the hearings end."],
    buttons=[dict(text="Run on my record. Do not answer Jones in kind, and do not say McCarthy's name.", target="m25", good=True,
                  log="June 21, 1954 — I ran on my record against Joe's protégé and won five to one."),
             dict(text="Answer in kind. Call Jones McCarthy's boy in every town hall in Maine and make the primary about Joe.", target="mg9"),
             dict(text="Bring in the national press and the Senate Republicans who signed the Declaration to campaign beside me.", target="mg10")])

add(id="mg9", type="gameover", cut="drill", back="m24",
    lines=["I make the primary about Joe. Every speech is about Wisconsin. Jones gets what he wanted: a famous opponent and a fight on television.",
           "Maine voters, who do not like being told what their primary is about, split the difference, and five to one becomes a race."],
    fact="What really happened: Smith ran on her record and did not answer Jones in kind. Time reported she won five times as many votes as Jones; her aide Bill Lewis wrote that the result lifted McCarthy's power over the Senate.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="mg10", type="gameover", cut="fridge", back="m24",
    lines=["Senators from Vermont and Oregon and New York campaign through Maine for me, with the New York papers in tow.",
           "Jones has his issue now: Washington is trying to tell Maine who its senator is. He loses anyway. So does my record of never needing anyone's help to win in Maine."],
    fact="What really happened: Smith ran her own campaign, as she always had, without accepting contributions, and won the June 21, 1954 primary with about 83 percent of the vote.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m25", type="story", year="SEPTEMBER → NOVEMBER 1954", title="SPECIAL CORRESPONDENT", photo="smith_face_the_nation_1956.jpg",
    lines=["I win the general election on September 13 with 58.6 percent. In July, Senator Ralph Flanders of Vermont, a Republican, introduced a resolution to censure Joe. A select committee under Arthur Watkins of Utah has recommended it on two counts.",
           "In October I leave on a world tour I am paying for myself: twenty-three countries, Churchill and de Gaulle, Nehru, Franco, Chiang, six days in Moscow and a meeting with Molotov. Edward R. Murrow asked to send a camera crew along. I did not want it. Then I agreed. My reports run weekly on See It Now.",
           "From Moscow, as Time prints it: <q>The Soviet leaders smile only with their faces - never with their hearts; the little people smile with their hearts - when they get a chance to do so.</q>",
           "Before I left, a reporter asked what I would do if the censure came to the floor while I was away. The record of my answer, as I later write it: <em>I certainly would not miss that session.</em>"],
    terms=[("CENSURE", "a formal vote by the Senate condemning one of its own members; he keeps his seat, but the condemnation stays on the record")],
    log="Fall 1954 — Re-elected. On a world tour with Murrow's cameras. The censure is coming to the floor.",
    buttons=[dict(text="Continue", target="m26")])

add(id="m26", type="decision", year="EUROPE · NOVEMBER 1954", title="FLY HOME", photo="smith_res301_1954.jpg",
    lines=["The Senate is called back into special session on November 8 to take up the Watkins Committee's report. I am in Europe with Murrow's crew and a schedule that runs through the winter.",
           "The count is not certain. The Republican side is splitting down the middle. Joe is telling the newspapers the committee did the communists' work for them.",
           "Some of my Republican colleagues are already talking about a card of apology to send Joe after the vote, to hold the party together.",
           "The next flight home leaves tonight."],
    buttons=[dict(text="Fly home for the November 8 session and vote to condemn.", target="m27", good=True,
                  log="Nov 1954 — I flew home from Europe for the censure session."),
             dict(text="Finish the tour. Sixty-six votes condemn him as surely as sixty-seven, and the reports are promised to Murrow.", target="mg11"),
             dict(text="Fly home, vote to condemn, then sign the colleagues' apology card to Joe to hold the party together.", target="mg12")])

add(id="mg11", type="gameover", cut="panic", back="m26",
    lines=["I stay in Europe. The vote is 66 to 22 and the result is the same.",
           "What is not the same is the record: the first senator to stand up to Joe was in Paris the day the Senate finally did."],
    fact="What really happened: Smith rearranged the tour and flew back for the November 8 session. On December 2, 1954, she was one of the 67 votes to condemn McCarthy; 22 voted no. The Republicans split 22 to 22. Senator Kennedy of Massachusetts, in the hospital, did not vote.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="mg12", type="gameover", cut="dust", back="m26",
    lines=["I vote to condemn him, and then I sign the card that says I am sorry about it.",
           "Joe keeps the card. Everyone who reads the Declaration of Conscience after this reads the card too."],
    fact="What really happened: the record says Smith refused to sign the card her Republican colleagues sent McCarthy apologizing for the censure. She had voted to condemn him and did not take it back.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="m27", type="story", year="DECEMBER 2, 1954", title="SIXTY-SEVEN TO TWENTY-TWO", photo="smith_mccarthy_mic_1954.jpg", sfx="camera", tick="1954-censure",
    lines=["December 2, 1954. Senate Resolution 301. The clerk calls the roll. I vote yes. Sixty-seven to twenty-two: Joe's conduct is \"contrary to senatorial traditions and is hereby condemned.\"",
           "Every Democrat present votes yes. The Republicans split exactly in half, twenty-two and twenty-two. The counts are about abusing the Senate's committees and insulting the senators who investigated him. Not one word of the resolution is about communism.",
           "He keeps his seat and his chairmanship until the Democrats take the Senate in January. The reporters stop coming. Four years and ten months after Wheeling.",
           "The record says we ride the little subway together once more. He says we seem to be following each other. I tell him that if he does not watch out, people will say we are fellow travellers."],
    terms=[("CONDEMNED", "the word the Senate used in Resolution 301; the Senate's own table lists it as a censure")],
    log="Dec 2, 1954 — The Senate condemned Joe, 67 to 22. I voted yes.",
    buttons=[dict(text="Continue", target="m28")])

add(id="m28", type="review", title="MY CHRONICLE", photo="smith_senate_portrait.jpg",
    buttons=[dict(text="What really happened →", target="m29")])

add(id="m29", type="end", title="WHAT REALLY HAPPENED", photo="smith_1971.jpg",
    lines=["Your route ends here: 1954.",
           "Joseph McCarthy died in May 1957, at forty-eight. Margaret Chase Smith served in the Senate until 1973 and cast 2,941 roll-call votes in a row without missing one. On January 27, 1964, she announced for President with no paid staff, no advertising and no contributions; at the Republican convention in San Francisco that July she became the first woman placed in nomination for President by a major party, and her name stayed on the ballot to the end with 27 delegate votes.",
           "In 1972, at seventy-four, she lost her seat to William Hathaway, 53 to 47. She built her library in Skowhegan, received the Presidential Medal of Freedom in 1989, and died at home in Skowhegan on May 29, 1995, Memorial Day, at ninety-seven.",
           "The Senate Historical Office keeps the Declaration of Conscience among its classic speeches. It did not end McCarthy. It was the first time a senator said it."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
