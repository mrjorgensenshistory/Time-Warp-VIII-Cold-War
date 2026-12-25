# -*- coding: utf-8 -*-
# Route R — Tibor "Ted" Rubin, Pásztó, Hungary → Mauthausen → Company I, 8th Cavalry → Camp 5, Pyoktong (the prisoner who fed the camp)
# Sources (see research/rubin.md): Army Medal of Honor microsite for Rubin (built from the 2005 Soldiers profile; most <q>…</q> below);
# White House transcript Sept 23, 2005; Congressional Record July 29, 2014 (Rep. Lowenthal); Medal of Honor citation (CMOHS);
# Orange County Register Q&A Oct 18, 2005; Jewish Journal May 16, 2002 / Sept 15, 2005 / Dec 8, 2015; JTA Dec 8, 2015; NPR Sept 23, 2005
# (WUSF mirror); Army "Disaster at Unsan" Nov 7, 2016; Army "Clinging to hope" Apr 14, 2023; National WWII Museum July 12, 2021;
# Stars and Stripes archive-photo caption (Aug 8, 2019) for the April 22, 1953 Freedom Village interview; Fox "Foxhole" interview with
# Daniel Cohen (July 2015) for the Mauthausen detail that is Cohen's narration, not Rubin's words.
# <q>…</q> = Rubin's recorded speech, or a comrade's recorded/affidavit words where the line names the comrade. No <em>: he left no memoir.
# Rule 5 (brief): the Holocaust is stated plainly in two intro lines; the first sergeant is never named on a slide ("my first sergeant");
# no slurs printed. No game-over is placed inside the Holocaust (slides r1–r3 are story only): a meme GIF has no place there, so the
# first decision is the 1949 English test.
# Decisions (7): r6 English test (retake vs wait for citizenship vs stay a butcher) · r8 the "safe zone" for a non-citizen vs go ·
# r10 the hill, July 23, 1950 (foxhole to foxhole vs fall back vs dig in at one hole) · r12 Hamm (go now vs wait for dark vs send for
# medics) · r15 Unsan, the last machine gun (take it vs stay in the rifle line vs break out south) · r18 the Chinese offer of Hungary
# (refuse vs accept) · r20 the storehouses (go over the wire vs stay inside).
# Cautious-reads-right forks: r6 (go back and retake a test, unglamorous) and r18 (stay a prisoner). Both-good forks: none; every fork
# has one documented outcome.
# Game-over cuts: paper, blank, clock, wopr, drill, clock, tackle, fridge, panic, gavel, dust (wopr/drill/fridge each used).
# Ticks: 1945-superpowers, 1946-iron, 1948-blockade, 1949-bomb, 1949-china, 1950-korea, 1950-rubin-hill, 1950-inchon, 1950-unsan,
# 1951-macarthur, 1951-camp5, 1952-ike, 1953-stalin, 1953-little-switch, 1953-rosenbergs, 1953-armistice. (Not ticked: 1947-truman,
# 1947-marshall, 1948-truman-wins, 1949-nato — the DP/New York years have fewer slides than crossings; the integrator may add them.)
# <!-- VERIFY --> list (single-source, book-only, or wording that reaches us second-hand):
#   r0  father died at Buchenwald — Army microsite / Forney, not his own words; the line says "the Army's record says"
#   r1  caught "near the Switzerland border" — WWII Museum / Cohen; exact place unfixed
#   r2  forest work camp, the seven Polish prisoners, "the little rat" — Cohen's narration (Fox "Foxhole"); not on a slide as his words
#   r2  <q>I was lucky.</q> — his invariable answer per Cohen; wording as Cohen reports it
#   r4  "about three years" as a displaced person — AP/Times of Israel only [1-SRC]
#   r5  butcher's apprentice in Yorkville / Upper East Side — Wikipedia (citing Jewish Journal); the line says "the record says"
#   r7  "February 13, 1950" joined the 8th Cavalry — Congressional Record 2014; the Army microsite misrenders it as "deployed to Korea"
#   r7  basic-training post — NOT FOUND; omitted
#   r8  the "safe zone" offer to a non-citizen — Army microsite quotes him on it; the Okinawa / 29th Infantry setting is book-only
#       (Task & Purpose via Cohen) and is NOT on the slide; the line says "the record says"
#   r9  1st Cavalry Division landed Pohang-dong July 18, in the line at Yongdong July 22 — general history (CMH pages did not load)
#   r10 the hill's exact place — citation says "Taegu-Pusan road link"; CMH chronology puts the 8th Cavalry near Yongdong; the slide
#       says "a hill on the withdrawal road" and names neither
#   r11 "walked among the dead and cannot stop crying" — Cohen's narration; the line says "the record says"
#   r11 two officers recommended him; both later KIA; the first sergeant did not process the papers — comrades' affidavits (Jewish
#       Journal 2002/2005); "two" vs "three/four" recommendations varies by source
#   r12 sniper fire / Hamm's affidavit — Army microsite + Jewish Journal 2002; <q>one of the greatest men I have ever known</q> is Hamm
#   r15 "three men had already died" on the gun — Bush's account; citation says "three previous gunners became casualties"
#   r16 captured "about November 2, 1950" — WWII Museum; Stripes caption says only "November, 1950"
#   r17 Unsan prisoners reached Camp 5 "beginning in late January 1951" — POW-record search summary; WORDING UNVERIFIED
#   r18 <q>My English at the time wasn't so good, but I told them I'd have to go (with the POWs).</q> and (rg10 fact)
#       <q>I wouldn't want to leave without them, because I had my brothers there.</q> — Stars and Stripes Sept 2005 as excerpted by
#       Legal Insurrection; WORDING UNVERIFIED at Stripes
#   r19 maggots / James Bourgeois — Ned Forney (paraphrase) and HistoryNet; the line says "will say"
#   r19 Kaddish for the dead — Bush's account
#   r20 <q>No one wanted to help anyone. Everybody was for himself.</q> — Sgt. Leo Cormier, Jewish Journal 2002
#   r23 "in every way" / "hang me up from the first cherry tree" — 2019 Stripes caption summarizing the April 22, 1953 story; the
#       1953 article itself did not load; WORDING UNVERIFIED
#   r24 discharge date, hospital stay Apr–Nov 1953 — NOT FOUND; the line says so. "100 percent disability" — Jewish Journal 2002
#   r27 "of 138 files, his was the thickest" — Jewish Journal 2002; "recommended at least twice" — the two-officers version
# Not used, per the memo: the "Arthur Peyton"/"Artice Watson" name question (no name on any slide); "Jesus, Mohammed, Moses, Buddha"
# (search-summary only); "good job and nice clothes" (Bush's phrasing); goat-dropping "medicine" (book-only); "looked like ants" (unverified).

ROUTE = dict(
    id="rubin", name="Tibor Rubin", short="RUBIN", color="#A3B86C", music="price.mp3",
    role="Mauthausen → Korea · the prisoner who fed the camp", years="1944–1953",
    portrait="card_rubin.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1929–1945: Pásztó, Mauthausen
add(id="r0", type="intro", year="PÁSZTÓ, HUNGARY · 1929 → 1944", title="TIBOR RUBIN", photo="rubin_moh_2005.jpg",
    lines=["I am Tibor Rubin. I was born June 18, 1929, in Pásztó, Hungary, a town of about 120 Jewish families. My father, Ferenc, is a shoemaker. There are six of us children.",
           "In March 1944 the German army occupies Hungary. I am fourteen. Between May and July the Germans and the Hungarian police put more than 430,000 Hungarian Jews on trains to Auschwitz.",
           "My mother Rosa and my little sister Ilonka are killed in the gas chamber there. The Army's record says my father dies at Buchenwald. This is the Holocaust. It is my family.",
           "The photograph is me on September 23, 2005, at 76, wearing the Medal of Honor. This route is how I get from Pásztó to there."],
    terms=[("THE HOLOCAUST", "Nazi Germany's murder of six million European Jews, 1941–1945")],
    buttons=[dict(text="Begin", target="r1")])

add(id="r1", type="story", year="SPRING 1944 · THE BORDER", title="RUN FOR SWITZERLAND", photo="rubin_mauthausen_camp_1945.jpg",
    lines=["Spring 1944. Jewish men and boys are being taken for forced labor. I run: west, across Austria, toward Switzerland, where there is no war.",
           "The record says I am caught near the Swiss border. I am fourteen. The Germans put me on a train to Mauthausen, a camp on the Danube in Austria where prisoners are worked to death in a stone quarry.",
           "<q>In Mauthausen, they told us right away, 'You Jews, none of you will ever make it out of here alive.'</q>",
           "The photograph is the Mauthausen gate on the day the US Army arrived, May 1945."],
    terms=[("MAUTHAUSEN", "a Nazi concentration camp in Austria; prisoners were worked to death in its quarry")],
    log="Spring 1944 — Caught at the Swiss border, fourteen years old. Sent to Mauthausen.",
    buttons=[dict(text="Continue", target="r2")])

add(id="r2", type="story", year="MAUTHAUSEN · 1944 → 1945", title="FOURTEEN MONTHS", photo="rubin_mauthausen_liberation_1945.jpg",
    lines=["Fourteen months. I am one of the few children in the camp. The guards do not bother much with a boy they count as nothing. That is part of why I live.",
           "<q>Every day so many people were killed.</q> <q>Bodies piled up God knows how high.</q> <q>We had nothing to look forward to but dying.</q>",
           "For some months the record puts me in a forest work camp, where I learn to steal food from the Germans without being seen. Seven Polish prisoners look after me there. None of the seven survives.",
           "Asked for the rest of my life how I got through it, I give the same two words: <q>I was lucky.</q> The photograph is Mauthausen survivors on May 6, 1945, the day after the Americans came."],
    log="1944–45 — Fourteen months in Mauthausen. I learn to steal food and stay alive.",
    buttons=[dict(text="Continue", target="r3")])

add(id="r3", type="story", year="MAUTHAUSEN · MAY 5 → AUGUST 1945", title="THE AMERICANS", photo="rubin_dp_camp_linz.jpg", tick="1945-superpowers",
    lines=["May 5, 1945. Soldiers of the US 11th Armored Division come through the gate. I am fifteen. <q>When they found me I was just bones and lice and disease and filth.</q>",
           "<q>The American Soldiers had great compassion for us.</q> <q>Even though we were filthy, we stunk and had diseases, they picked us up and brought us back to life.</q> They put me in a home for children who have lost their parents.",
           "I make a promise. <q>I made a promise that I would go to the United States and join the Army to express my thanks.</q>",
           "In August the war ends everywhere. Two countries come out of it stronger than all the others, the United States and the Soviet Union, and they do not trust each other. The photograph is Jewish survivors receiving bread at the Bindermichl displaced persons camp in Linz, Austria, a few miles from Mauthausen, after the war."],
    log="May 5, 1945 — The Americans. I promise to join their Army one day.",
    buttons=[dict(text="Continue", target="r4")])

# ---------------------------------------------------------------- 1945–1950: displaced person, New York, the Army
add(id="r4", type="story", year="AUSTRIA · 1945 → 1948", title="DISPLACED PERSON", photo="rubin_dp_camp_wittlich_1945.jpg", tick="1946-iron",
    lines=["I have no home to go back to. Pásztó's Jews are gone. For about three years, one account says, I live as a displaced person in camps run by the Allies and the United Nations.",
           "In March 1946 Winston Churchill says an iron curtain has come down across Europe. Hungary is on the Soviet side of it. The Communists take over the government there a piece at a time.",
           "I am seventeen, then eighteen. I want one thing: America, and the promise I made at the gate.",
           "The photograph is displaced persons at a camp run by the US Army at Wittlich, Germany, in April 1945."],
    terms=[("DISPLACED PERSON", "a refugee left without a home or country after the war"), ("IRON CURTAIN", "Churchill's name for the line dividing Soviet-controlled Eastern Europe from the West")],
    log="1945–48 — A displaced person in Austria. Hungary goes behind the iron curtain.",
    buttons=[dict(text="Continue", target="r5")])

add(id="r5", type="story", year="NEW YORK · 1948", title="A GREENHORN IN MANHATTAN", photo="rubin_new_york_52nd_1948.jpg", tick="1948-blockade",
    lines=["1948. I reach New York. My brother Emery, who came out of Mauthausen with me, comes to America too. I speak Hungarian, some German and very little English.",
           "I work as a shoemaker, my father's trade, and then, the record says, as a butcher's apprentice in Yorkville on the Upper East Side.",
           "In June the Soviets block every road and rail line into West Berlin. American and British planes begin flying the city its food and coal, around the clock. The radio calls it the airlift.",
           "The photograph is 52nd Street, New York, in 1948."],
    terms=[("BERLIN AIRLIFT", "flying food and coal into West Berlin over the Soviet blockade, 1948–49")],
    log="1948 — New York. Shoemaker, then butcher's apprentice. Berlin is blockaded.",
    buttons=[dict(text="Continue", target="r6")])

add(id="r6", type="decision", year="NEW YORK · 1949", title="THE ENGLISH TEST", photo="rubin_new_york_52nd_july1948.jpg", tick="1949-bomb",
    lines=["1949. I walk into an Army recruiting office to keep my promise. Every recruit takes a written test, in English. I fail it.",
           "In September the news says the Soviet Union has set off an atomic bomb of its own. The Army is going to need men.",
           "I have a steady job at the butcher shop. I am not a citizen. The test will be given again next year.",
           "The photograph is 52nd Street, New York, in July 1948."],
    buttons=[dict(text="Work on the English and take the test again next year.", target="r7", good=True,
                  log="1950 — Second try at the Army English test. I pass, with help from the men beside me."),
             dict(text="Wait for citizenship papers, then enlist as an American.", target="rg1"),
             dict(text="Stay at the butcher shop. A steady trade is how a greenhorn gets ahead.", target="rg2")])

add(id="rg1", type="gameover", cut="paper", back="r6",
    lines=["I wait for papers. Citizenship takes five years of residence, and I have been here one.",
           "By the time the certificate comes, the war in Korea has been over for months."],
    fact="What really happened: Rubin did not wait. He retook the English test in 1950, passed it with help from the men testing beside him, and joined the 8th Cavalry Regiment on February 13, 1950. He did not become a US citizen until November 27, 1953, after the armistice.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="rg2", type="gameover", cut="blank", back="r6",
    lines=["I stay behind the counter. The apron fits. The promise stays where it is.",
           "In July 1950 the 1st Cavalry Division sails for Korea without me."],
    fact="What really happened: Rubin came back and passed the test in 1950. <q>When I came to America, it was the first time I was free. It was one of the reasons I joined the U.S. Army, because I wanted to show my appreciation.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="r7", type="story", year="1950 · THE 8TH CAVALRY", title="PRIVATE RUBIN", photo="rubin_8thcav_soldier_1950.jpg", tick="1949-china",
    lines=["Second try. I pass, with help from the men taking the test beside me. On February 13, 1950, the record says, I become a soldier of the 8th Cavalry Regiment, 1st Cavalry Division. Private Tibor Rubin. The men call me Ted.",
           "Since October the largest country in Asia has been Communist too: Mao Zedong has proclaimed the People's Republic of China. Most of the men in my barracks have never heard of Korea.",
           "My first sergeant in Company I lets it be known that he does not like Jews. Nearly a dozen men of the company will later swear in affidavits that he volunteered me for the most dangerous jobs. I do not know that yet. I know the jobs.",
           "The photograph is a soldier of my regiment, the 8th Cavalry, in Korea in August 1950."],
    terms=[("1ST CAVALRY DIVISION", "an Army infantry division on occupation duty in Japan in 1950; it kept its old horse-cavalry name")],
    log="Feb 13, 1950 — Private, Company I, 8th Cavalry. A first sergeant who does not like Jews.",
    buttons=[dict(text="Continue", target="r8")])

add(id="r8", type="decision", year="JAPAN · JUNE 25 → JULY 1950", title="A SAFE ZONE", photo="rubin_un_troops_offload_1950.jpg", tick="1950-korea",
    lines=["June 25, 1950. North Korean tanks cross the 38th parallel into South Korea. The United Nations votes to stop them, and President Truman sends the US forces nearest at hand, the ones in Japan. He calls it a police action. The 1st Cavalry Division is going.",
           "The record says an officer tells me I do not have to go. I am not a citizen. A non-citizen can be held back in a safe assignment.",
           "Company I, the men from basic training, are loading for Korea.",
           "The photograph is United Nations troops coming ashore at Pusan in the summer of 1950."],
    terms=[("POLICE ACTION", "Truman's name for the Korean War; Congress never declared war"), ("38TH PARALLEL", "the line dividing North and South Korea")],
    buttons=[dict(text="Go with Company I. These are my men.", target="r9", good=True,
                  log="July 1950 — I turn down the safe zone and ship for Korea with Company I."),
             dict(text="Take the safe assignment. A non-citizen is not required to go.", target="rg3")])

add(id="rg3", type="gameover", cut="clock", back="r8",
    lines=["I stay in Japan with a clipboard. The regiment sails without me.",
           "Within a week of landing, Company I is in the line and falling back."],
    fact="What really happened: Rubin went. <q>But I could not just leave my unit for some 'safe zone.'</q> <q>I was with these guys in basic training. Even though I wasn't a citizen yet, America was my country.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- July–October 1950: the perimeter, the hill, the breakout
add(id="r9", type="story", year="KOREA · JULY 18 → 22, 1950", title="FALLING BACK", photo="rubin_1stcav_search_july1950.jpg",
    lines=["July 18, 1950. The 1st Cavalry Division lands at Pohang-dong on the east coast of Korea. Four days later we are in the line at Yongdong, on the road to Taegu, and the North Koreans are pushing us back.",
           "The whole Eighth Army is going backward toward the port of Pusan. The generals mean to hold a ring around it and wait for help. Someone has to stay on every hill so the rest can get back down the road.",
           "My first sergeant picks me for rear guard. The men will say later that he picked me on purpose.",
           "The photograph is 1st Cavalry Division soldiers searching a suspected North Korean soldier, July 1950."],
    terms=[("PUSAN PERIMETER", "the ring around the port of Pusan where UN forces held out in summer 1950"), ("REAR GUARD", "the men left behind to hold off the enemy while the rest withdraw")],
    log="July 1950 — Korea. Falling back toward Pusan. Picked for rear guard.",
    buttons=[dict(text="Continue", target="r10")])

add(id="r10", type="decision", year="A HILL ON THE WITHDRAWAL ROAD · JULY 23, 1950", title="ONE MAN, ONE HILL", photo="rubin_naktong_1950.jpg", tick="1950-rubin-hill", sfx="bank",
    lines=["July 23, 1950. The order is to stay on this hill and keep the road open while the battalion pulls out behind me. Then the column is gone and it is me, a rifle, the grenades they left and a line of empty foxholes along the crest.",
           "At first light the North Koreans come up the slope, more of them than I can count. <q>I figured I was a goner.</q>",
           "There are foxholes enough for a squad. The squad is not here.",
           "The photograph is a 1st Cavalry Division machine gun crew on the Naktong River line, August 1950."],
    buttons=[dict(text="Run foxhole to foxhole and fire from each. Make it look like a squad.", target="r11", good=True,
                  log="July 23, 1950 — Twenty-four hours alone on the hill, foxhole to foxhole."),
             dict(text="Pull back down the hill and catch the column. One man cannot hold it.", target="rg4"),
             dict(text="Dig in at the best foxhole and stay there. Moving around draws fire.", target="rg5")])

add(id="rg4", type="gameover", cut="wopr", back="r10",
    lines=["I slide down the back of the hill and run for the road. The North Koreans are on the crest behind me in minutes.",
           "The battalion is still strung out on the road below. There is nothing between them and the enemy now."],
    fact="What really happened: Rubin held the hill for about 24 hours. His citation says the stand single-handedly slowed the enemy advance and let the 8th Cavalry Regiment complete its withdrawal. Two of his officers recommended him for the Medal of Honor for it.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="rg5", type="gameover", cut="drill", back="r10",
    lines=["I stay in one hole and fire from it. By the second attack they know exactly where the one gun is.",
           "They walk their fire onto that spot and come around both sides."],
    fact="What really happened: Rubin kept moving. <q>But I ran from one foxhole to the next, throwing hand grenades...</q> The attackers could not tell how many men were on the hill. He held it about 24 hours.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="r11", type="story", year="THE PUSAN PERIMETER · JULY 24 → AUGUST 1950", title="WHAT A HILL COSTS", photo="rubin_taegu_cemetery_1950.jpg",
    lines=["Morning. The slope below me is covered with North Korean dead. <q>I couldn't think straight - in a situation like that, you become hysterical trying to save your life.</q> The record says I walk down among the dead afterward and cannot stop crying.",
           "The battalion got away. Two of my officers write me up for the Medal of Honor. The papers go to my first sergeant to send forward. The men will swear later that they never went any farther. Both officers are killed before the year is out.",
           "August. We hold the Naktong River line, the western edge of the Pusan Perimeter. Behind us, Marines and fresh divisions are landing at Pusan.",
           "The photograph is the 1st Cavalry Division's temporary cemetery at Taegu, August 1950."],
    log="Aug 1950 — The battalion got away. My medal papers stop at the first sergeant's desk.",
    buttons=[dict(text="Continue", target="r12")])

add(id="r12", type="decision", year="THE NAKTONG LINE · SUMMER 1950", title="LEONARD HAMM", photo="rubin_marines_wounded_pusan_1950.jpg",
    lines=["A patrol comes back without Corporal Leonard Hamm. He is down in the open, inside the field of fire of a North Korean sniper, and he is not moving.",
           "<q>But we didn't know if he was dead.</q>",
           "It is daylight. Dark is a long way off. The aid men are back with the battalion.",
           "The photograph is wounded men being carried to the rear near Pusan in 1950. They are Marines, not my company."],
    buttons=[dict(text="Go out now, under the sniper's fire, and drag him back.", target="r13", good=True,
                  log="Summer 1950 — I go out under sniper fire and bring Leonard Hamm back alive."),
             dict(text="Wait for dark. A sniper cannot shoot what he cannot see.", target="rg6"),
             dict(text="Hold position and send a runner for the aid men. It is their job.", target="rg7")])

add(id="rg6", type="gameover", cut="clock", back="r12",
    lines=["I wait for the sun to go down. It takes hours.",
           "Hamm does not have hours."],
    fact="What really happened: Rubin went out under fire and brought Hamm back alive. <q>All I could think about was that somebody back home was waiting for him to return.</q> Hamm swore in an affidavit that Rubin saved his life and called him <q>one of the greatest men I have ever known.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="rg7", type="gameover", cut="tackle", back="r12",
    lines=["I send a runner back for the aid men. They are far to the rear and under fire themselves.",
           "The field stays quiet where Hamm is lying."],
    fact="What really happened: Rubin did not wait for anyone. He went out under the sniper's fire himself and dragged Hamm back. Hamm's sworn affidavit was one of the documents that won Rubin the Medal of Honor 55 years later.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="r13", type="story", year="INCHON → THE 38TH PARALLEL · SEPTEMBER–OCTOBER 1950", title="THE BREAKOUT", photo="rubin_inchon_1950.jpg", tick="1950-inchon",
    lines=["September 15, 1950. General MacArthur lands the Marines at Inchon, on the west coast near Seoul, far behind the North Korean army. The next day the Eighth Army breaks out of the Pusan Perimeter. The 8th Cavalry drives north.",
           "The North Koreans who had us trapped in July are trapped themselves now. During the advance my unit takes several hundred of them prisoner.",
           "In October we cross the 38th parallel into North Korea. On October 19 the 1st Cavalry Division enters Pyongyang, the North Korean capital. MacArthur says the men may be home by Christmas.",
           "The photograph is landing ships unloading on Red Beach at Inchon, September 16, 1950."],
    terms=[("INCHON", "MacArthur's surprise landing behind North Korean lines, Sept 15, 1950")],
    log="Sept–Oct 1950 — Inchon. Breakout. North across the 38th parallel to Pyongyang.",
    buttons=[dict(text="Continue", target="r14")])

add(id="r14", type="story", year="UNSAN, NORTH KOREA · OCTOBER 29 → NOVEMBER 1, 1950", title="SIXTY MILES FROM CHINA", photo="rubin_8thcav_38th_oct1950.jpg",
    lines=["October 29. The 8th Cavalry moves into the hills around Unsan, about sixty miles south of the Yalu River and China. We relieve South Korean troops who say they have been fighting Chinese soldiers.",
           "Headquarters does not believe it. China has warned that it will not stand by if American troops come to its border. Prisoners in padded uniforms have been taken who speak Chinese. The orders say keep going north.",
           "My 3rd Battalion holds the ground southwest of the town. The nights are getting cold.",
           "The photograph is a machine gun team of my regiment on the 38th parallel, October 11, 1950, three weeks before Unsan."],
    terms=[("YALU RIVER", "the river on the border between North Korea and China")],
    log="Oct 29, 1950 — Unsan, sixty miles from China. Reports of Chinese soldiers; the orders say keep going.",
    buttons=[dict(text="Continue", target="r15")])

add(id="r15", type="decision", year="UNSAN · NIGHT OF NOVEMBER 1–2, 1950", title="THE LAST MACHINE GUN", photo="rubin_8thcav_mg_position_dec1950.jpg", tick="1950-unsan", sfx="bank",
    lines=["Night. Bugles and whistles in the dark, then the hills light up. <q>The whole mountain let loose.</q> The Chinese 39th Corps is attacking the whole regiment at once. China is in the war.",
           "By morning the 3rd Battalion is cut off at the river southwest of Unsan. Our firepower is down to one .30 caliber machine gun at the south end of the line, in the open. Three men have already gone down on it.",
           "Some men are slipping out south in small groups through the gaps while there are gaps. Others are staying with the wounded. <q>Nobody wanted to take over, but somebody had to.</q>",
           "The photograph is a .30 caliber machine gun position of the 8th Cavalry Regiment, December 1950."],
    buttons=[dict(text="Take the machine gun. Fire until the ammunition is gone.", target="r16", good=True,
                  log="Nov 1–2, 1950 — Unsan. I take the last machine gun and fire until the ammunition is gone."),
             dict(text="Stay in the rifle line. Three men have already gone down on that gun.", target="rg8"),
             dict(text="Go south now with the groups breaking out, while there is still a gap.", target="rg9")])

add(id="rg8", type="gameover", cut="fridge", back="r15",
    lines=["I keep my rifle and my hole. The machine gun stays silent at the south end.",
           "Without it, the Chinese come through the south end of the line first."],
    fact="What really happened: Rubin took the gun after three gunners became casualties and fired it until the ammunition ran out. His stand slowed the Chinese in his sector and let the remnants of the unit pull south. <q>We didn't have anything else left to fight with.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="rg9", type="gameover", cut="panic", back="r15",
    lines=["I slip out south in the dark with four other men. The hills between Unsan and our lines are full of Chinese.",
           "More than a thousand men of the 8th Cavalry are listed missing in the first count."],
    fact="What really happened: about 400 stragglers of the 8th Cavalry did make it back; the 3rd Battalion ceased to exist as a fighting unit by November 6. Rubin stayed on the gun, was badly wounded and was captured by the Chinese in early November 1950.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- November 1950 – April 1953: prisoner
add(id="r16", type="story", year="NORTH KOREA · NOVEMBER 1950", title="THE MARCH", photo="rubin_chinese_pows_nov1950.jpg", sfx="wind",
    lines=["The ammunition runs out. I am badly wounded and the Chinese take me. They march the prisoners north through the first snow to a valley the Americans will call Death Valley.",
           "Men who cannot walk are left where they fall. <q>Some of them gave up, and some of them prayed to be taken.</q>",
           "I have not been here before. But I know how a man dies in a camp, and I know how he does not. I walk.",
           "The photograph is Chinese soldiers captured by US Marines in November 1950, in the padded winter uniform of the army that holds me."],
    terms=[("DEATH VALLEY", "the prisoners' name for the camp at Pukchin, where many of the Unsan captives died that winter")],
    log="Nov 1950 — Wounded, captured by the Chinese. The march to Death Valley.",
    buttons=[dict(text="Continue", target="r17")])

add(id="r17", type="story", year="CAMP 5, PYOKTONG · EARLY 1951", title="THE YALU", photo="rubin_kapaun_dolan_1950.jpg",
    lines=["Early 1951. The Chinese move us to Camp 5 at Pyoktong, on the south bank of the Yalu. Across the river is China. One record says the Unsan prisoners begin reaching it in late January.",
           "Chaplain Emil Kapaun of my own 3rd Battalion is here. He stayed with the wounded at Unsan and was captured with them. He steals food for the men and prays with them. He dies in this camp in May 1951.",
           "The food is millet and sorghum, and not enough of it. Men die of hunger, cold and dysentery every day that winter. <q>They didn't have much more food to eat than we did.</q>",
           "The photograph is Chaplain Kapaun, right, and Captain Dolan carrying an exhausted soldier off a Korean battlefield in 1950."],
    terms=[("CAMP 5", "the Chinese prison camp at Pyoktong on the Yalu, the largest camp for UN prisoners")],
    log="Early 1951 — Camp 5 on the Yalu. Chaplain Kapaun. Men dying every day.",
    buttons=[dict(text="Continue", target="r18")])

add(id="r18", type="decision", year="CAMP 5 · 1951", title="AN OFFER FROM THE CHINESE", photo="rubin_camp5_pyoktong_1953.jpg",
    lines=["The Chinese learn that I was born in Hungary. Hungary is a Communist country now, an ally of theirs. They offer to send me home. No camp. No war.",
           "I am not an American citizen. I am a private with a Hungarian birth certificate and a bad accent, and the men around me are dying.",
           "<q>My English at the time wasn't so good, but I told them I'd have to go (with the POWs).</q> That is how I will tell it in 2005. Right now I have to decide it.",
           "The photograph is Camp 5 at Pyoktong in 1953."],
    buttons=[dict(text="Refuse. Stay a prisoner here, with the Americans.", target="r19", good=True,
                  log="1951 — The Chinese offer me Hungary. I refuse and stay with my brothers."),
             dict(text="Accept. Go to Hungary, and get word to the Army from there.", target="rg10")])

add(id="rg10", type="gameover", cut="gavel", back="r18",
    lines=["I go. Hungary is a Soviet satellite now, and a man who fought in an American uniform is not welcome in it.",
           "In 1953 I will tell a reporter what the Reds there would do with me: <q>hang me up from the first cherry tree.</q>"],
    fact="What really happened: Rubin refused. His Medal of Honor citation records that he chose to remain in the prison camp despite Chinese offers to return him to Hungary. <q>I wouldn't want to leave without them, because I had my brothers there.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="r19", type="story", year="CAMP 5 · 1951", title="WHAT I CAN DO", photo="rubin_macarthur_1stcav_1951.jpg", tick="1951-macarthur",
    lines=["I do what I learned at fourteen. I boil snow to clean wounds. When a man's wound goes to gangrene I let maggots eat the dead flesh; James Bourgeois will say it saved his arm and his life. Over the men who die I say Kaddish, the Jewish prayer for the dead.",
           "<q>You just cannot give up.</q> <q>I don't think the Lord is going to help you; he's only going to help you if you help yourself.</q> To the men who want to quit: <q>Eat. Drink. Your family is waiting for you. You will go home. This will pass.</q>",
           "I do not know it in the camp: on April 11, 1951, President Truman fires General MacArthur for publicly disagreeing with him about widening the war into China. Truce talks begin in July. They will stall for two years, mostly over men like us.",
           "The photograph is MacArthur passing a 1st Cavalry Division honor guard in Korea in early 1951, weeks before he is relieved."],
    terms=[("TRUMAN FIRES MACARTHUR", "April 11, 1951: the President removed the general for publicly opposing his limited-war policy")],
    log="1951 — Snow, maggots, Kaddish. Truman fires MacArthur; truce talks stall over the prisoners.",
    buttons=[dict(text="Continue", target="r20")])

add(id="r20", type="decision", year="CAMP 5 · NIGHTS, 1951 → 1953", title="THE STOREHOUSES", photo="rubin_1stcav_fire_dec1950.jpg", tick="1951-camp5",
    lines=["Night. The Chinese keep their food in storehouses and gardens outside the wire. The guards are hungry too, and they shoot.",
           "Inside, the men are starving. <q>One potato would have been worth a million dollars if any of us had had it to give.</q> Sergeant Leo Cormier will say of this camp: <q>No one wanted to help anyone. Everybody was for himself.</q>",
           "A prisoner caught outside the wire can expect torture or death. I know how to steal from a guarded storehouse. I learned it in Austria.",
           "The photograph is 1st Cavalry Division soldiers at a fire in the Korean winter of 1950. It is not the camp."],
    buttons=[dict(text="Go over the wire tonight. Bring back what I can and share it out evenly.", target="r21", good=True,
                  log="1951–53 — Nights over the wire for food, shared evenly. Thirty to forty men live who would not have."),
             dict(text="Stay inside. A man caught outside the wire is dead, and dead men feed no one.", target="rg11")])

add(id="rg11", type="gameover", cut="dust", back="r20",
    lines=["I stay inside and keep my own ration. It is the sensible choice. It is what almost everyone does.",
           "The hut I sleep in loses a man most weeks that winter."],
    fact="What really happened: Rubin went out nearly every night, breaking into Chinese storehouses and gardens, and shared the food evenly. His citation credits the raids, and his nursing, with saving the lives of as many as 40 fellow prisoners.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="r21", type="story", year="CAMP 5 · 1952", title="STALEMATE", photo="rubin_eisenhower_korea_dec1952.jpg", tick="1952-ike",
    lines=["1952. The front has frozen near the 38th parallel, where it began, and men still die on it every day. At Panmunjom the truce talks are stuck on one question: must every prisoner be sent back to his own side whether he wants to go or not? Thousands of Chinese and North Korean prisoners say they do not want to go. The Communists say they must.",
           "In the camp the Chinese hold classes on the glories of Communism and tell us the Americans are the ones blocking peace. Some men sign what they are told to sign. Thirty months is a long time.",
           "In November the Americans elect General Eisenhower president. He promised to go to Korea. In December he does, and walks a chow line at the front.",
           "The photograph is that visit, December 4, 1952."],
    terms=[("REPATRIATION", "sending prisoners back to their own side; the fight over forced return stalled the truce for 18 months")],
    log="1952 — Stalemate. Truce talks stuck on the prisoners. Eisenhower elected.",
    buttons=[dict(text="Continue", target="r22")])

add(id="r22", type="story", year="CAMP 5 · MARCH → APRIL 1953", title="THE SICK AND THE WOUNDED", photo="rubin_panmunjom_talks.jpg", tick="1953-stalin",
    lines=["March 5, 1953. Stalin dies in Moscow. Within weeks the Communist side agrees to something it had been refusing: an exchange of sick and wounded prisoners before any armistice.",
           "The Chinese make lists. I have wounds from Unsan that never healed right. The record says 684 United Nations prisoners are chosen, 149 of them Americans.",
           "My name is on the list.",
           "The photograph is officers of the United Nations armistice delegation at Panmunjom, where the exchange is arranged."],
    log="Mar 1953 — Stalin dies. An exchange of sick and wounded is agreed. My name is on the list.",
    buttons=[dict(text="Continue", target="r23")])

add(id="r23", type="story", year="PANMUNJOM → FREEDOM VILLAGE · APRIL 20 → 22, 1953", title="LITTLE SWITCH", photo="rubin_little_switch_1953.jpg", tick="1953-little-switch",
    lines=["April 20, 1953. Operation Little Switch. Ambulances carry us south across the line at Panmunjom into American hands. After about thirty months I am a free man for the second time in my life.",
           "April 22, Freedom Village at Munsan-ni. A reporter from Stars and Stripes asks me to compare my captors. I tell him the Chinese camp was better than Mauthausen <q>in every way</q>. A camp where men prayed to die was still better than the camp before it.",
           "He asks about Hungary. I tell him the Reds there could <q>hang me up from the first cherry tree.</q>",
           "The photograph is sick and wounded United Nations prisoners at Panmunjom during Little Switch, April 1953."],
    terms=[("OPERATION LITTLE SWITCH", "the April 20 – May 3, 1953 exchange of sick and wounded prisoners, before the armistice")],
    log="Apr 20–22, 1953 — Little Switch. Free again, at Freedom Village.",
    buttons=[dict(text="Continue", target="r24")])

# ---------------------------------------------------------------- 1953: home
add(id="r24", type="story", year="LONG BEACH, CALIFORNIA · SUMMER 1953", title="HOME, AND NOT A CITIZEN", photo="rubin_rosenbergs_1951.jpg", tick="1953-rosenbergs",
    lines=["Summer 1953. Hospitals, then Long Beach, California, where my brother Emery lives. The record does not fix my discharge date. My wounds leave me rated 100 percent disabled.",
           "June 19, 1953. Julius and Ethel Rosenberg are executed at Sing Sing prison in New York for passing atomic secrets to the Soviet Union. The country I fought for is afraid of spies and of Communists, and a senator named McCarthy has made a career of accusing people without evidence.",
           "I am a Hungarian national with two Purple Hearts and no vote.",
           "The photograph is Julius and Ethel Rosenberg in 1951, after their conviction."],
    log="Summer 1953 — Long Beach. The Rosenbergs executed. Still not a citizen.",
    buttons=[dict(text="Continue", target="r25")])

add(id="r25", type="story", year="JULY 27 → NOVEMBER 27, 1953", title="ARMISTICE", photo="rubin_armistice_clark_1953.jpg", tick="1953-armistice", sfx="pen",
    lines=["July 27, 1953. At Panmunjom the generals sign an armistice. The shooting stops. Korea stays divided at about the 38th parallel, where it began. No peace treaty is ever signed.",
           "In August, Big Switch: 3,597 more Americans come home. Twenty-one Americans refuse to come home and go to China instead.",
           "November 27, 1953. I take the oath as a citizen of the United States. <q>I always wanted to become a citizen of the United States, and when I became a citizen, it was one of the happiest days in my life.</q>",
           "The photograph is General Mark Clark signing the armistice agreement, July 27, 1953."],
    terms=[("ARMISTICE", "an agreement to stop fighting; not a peace treaty")],
    log="July 27, 1953 — Armistice at the 38th parallel. Nov 27 — I am a citizen.",
    buttons=[dict(text="Continue", target="r26")])

add(id="r26", type="review", title="MY CHRONICLE", photo="rubin_bush_applauds_2005.jpg",
    buttons=[dict(text="What really happened →", target="r27")])

add(id="r27", type="end", title="WHAT REALLY HAPPENED", photo="rubin_moh_2005.jpg",
    lines=["Your route ends here: 1953.",
           "Tibor Rubin worked as a butcher, then in his brother Emery's liquor store in Long Beach. He married Yvonne and raised two children, Frank and Rosalyn, in Garden Grove, California, and gave more than 20,000 volunteer hours at the Long Beach VA hospital.",
           "His comrades swore in affidavits that he had been recommended for the Medal of Honor in 1950 and that his first sergeant never sent the papers forward. A 2001 law ordered the Army to review the records of Jewish veterans who might have been denied awards because of prejudice; of 138 files, his was the thickest. On September 23, 2005, President George W. Bush placed the Medal of Honor around his neck at the White House. He was 76. <q>The real heroes are those who never came home. I was just lucky.</q>",
           "He died at home in Garden Grove on December 5, 2015, at 86. The Long Beach VA hospital is now the Tibor Rubin VA Medical Center. The photograph is from the day of the medal."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
