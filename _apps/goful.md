---
layout: app
slug: goful
name: "Goful"
tagline: "Play Go against 40 opponents, see where you lost points, and train on your own mistakes."

# ── UNLISTED: PRE-LAUNCH ──────────────────────────────────────────────────────
# Goful is not released yet. `status` is deliberately NOT "live": every listing
# on this site filters on `where: "status", "live"` (home, /apps/, llms.txt,
# llms-full.txt, ai-index.json, ai-sitemap.xml, footer, you-might-like,
# /lagerland-apps/, the /for/ hubs, the language hubs), so this page exists at
# its URL and appears nowhere else. `sitemap: false` keeps it out of
# sitemap.xml and `noindex: true` keeps it out of search results.
#
# The URLs are needed before release: the app's paywall and Settings
# (SupportLinks.privacyURL) and App Store Connect's Privacy Policy URL point to
# /apps/goful/privacy/, its Support URL is /apps/goful/support/, and App Review
# opens them.
#
# Facts: ~/Downloads/Go/APP_BLUEPRINT.md (§2 to §8, §10; verified against code
# 2026-12-17) and MASTER.md (2026-12-18: Goful: Go Strategy Board Game, App
# Store ID 6846838496; iPhone, iPad, and macOS pending; Premium Monthly, Yearly
# (one-week free trial each) and Lifetime, all with Family Sharing; tips Coffee,
# Supporter, Huge; all READY_TO_SUBMIT). Mac claimed by owner decision
# 2026-12-18 although blueprint §8 has not verified a normal launch on a Mac.
# House rules for every language:
# - Never give a life-and-death problem count above 90; say "classical problems
#   from Go's oldest books, each checked by the engine".
# - Never call the rank or rating official or calibrated: it is Goful's own
#   estimate. Never "a stronger opponent at every step"; never claim measured
#   opponent strengths or anything about 3d to 5d play.
# - No size claims for Fuseki Compass (3 build orders), Yose Counting (6
#   problems), or Joseki Lab beyond "85 lines" ("a sampler, not a dictionary").
#   Never mention Tesuji Gym, SGF import, iCloud, widgets, notifications, or
#   anything in blueprint §9.
# - The seven sets are "made in Blender", never "handcrafted". All are free.
# - All 40 opponents are free with unlimited games (unlike Xiangqiful).
# - App languages: 39 (blueprint §7). "Goful" and "Goful Premium" are never
#   translated. KataGo is named on the site (not in the App Store name).
# Prices and the trial length stay out of the prose until Apple approves the
# products (a token for a product the catalog doesn't list would print
# literally); the plan cards below hide themselves until then.
# Screenshots: the 8 Lamplight App Store slides (2026-12-17), 990 px WebP;
# per-language sets for de fr es it pt nl ja ko id es-mx pt-br zh pl tr ru ar.
#
# ON LAUNCH: follow ~/Downloads/githubcode/GOFUL-LAUNCH.md (outside the repo).
status: upcoming
sitemap: false
noindex: true
# Pre-launch only: the catalog lists live platforms only. Ignored once the
# catalog has them (_includes/app-facts.html). Delete on launch.
prelaunch_platforms: ["iOS", "iPadOS", "macOS"]
# ──────────────────────────────────────────────────────────────────────────────

quick_answer: "Goful is a Go (baduk, weiqi) app for iPhone, iPad, and Mac. You play 40 computer opponents from 25 kyu to 5 dan on 9×9, 13×13, or 19×19 boards, and then the KataGo engine reviews the game on your device: it scores every move by the points it gave away, names each mistake (an ignored atari, a misread ladder, a slow move), and turns up to five of your mistakes per game into puzzles for your daily training. It also has 79 lessons in eight tracks, classical life-and-death problems, a skill assessment, and seven board and stone sets in 2D and 3D. All 40 opponents and all seven sets are free; the free tier also includes 2 game reviews, 3 training puzzles, and 2 coach hints a day, and Goful Premium removes those limits. It works offline, needs no account, shows no ads, and collects no data."

category: games

app_store_url: "https://apps.apple.com/app/id6846838496"

price:
  model: freemium

plans_footnote: "Prices in USD; the App Store shows your local price at checkout. Monthly and Yearly each start with a free trial for new subscribers; cancel before it ends and you are not charged. They renew automatically unless turned off at least 24 hours before the current period ends; manage or cancel them in your Apple Account settings. Lifetime is a one-time purchase with nothing to renew. Monthly, Yearly, and Lifetime all support Family Sharing. Restore purchases is on the Goful Premium screen and in Settings. Apple handles refunds through the standard App Store refund flow."

# Free / Monthly / Yearly / Lifetime. The Free column lists only the limits in
# blueprint §3. The paid cards hide themselves until the catalog lists the
# approved products.
plans:
  - name: "Free"
    price: "{P_ZERO}"
    summary: "Every opponent, every board set, and a daily allowance of engine review, with no time limit."
    features:
      - "Unlimited games against all 40 opponents, any board size, rules, or handicap"
      - "2 game reviews a day by KataGo, at the quick depth"
      - "3 training puzzles a day, from your own mistakes and the classics"
      - "2 coach hints a day: the best move or who owns the board"
      - "Every lesson except the Advanced track"
      - "The Handicap Dojo and the Skill Assessment, unlimited"
      - "All 7 board and stone sets, in 2D and 3D"
      - "Your rank, skill radar, and the last 7 days of progress"
  - name: "Premium · Monthly"
    price: "{P_MONTHLY}/mo"
    kind: monthly
    summary: "Full Premium, billed monthly after a free trial. Cancel anytime."
    features:
      - "Unlimited game reviews at full depth"
      - "Unlimited training puzzles and coach hints"
      - "The Advanced lessons and every capture drill"
      - "Your whole progress history"
      - "Free trial for new subscribers"
  - name: "Premium · Yearly"
    price: "{P_YEARLY}/yr"
    kind: yearly
    summary: "The same Premium, billed once a year after a free trial. About {SAVE_YEARLY}% less than paying monthly."
    features:
      - "Everything in Premium · Monthly"
      - "About {SAVE_YEARLY}% less than twelve months of Monthly"
      - "Free trial · cancel anytime in your Apple Account settings"
  - name: "Lifetime"
    price: "{P_LIFETIME} once"
    kind: lifetime
    summary: "All of Premium for one payment."
    highlight_label: "Pay once"
    features:
      - "Everything in Premium"
      - "One-time purchase with nothing to renew or cancel"
      - "Family Sharing included"

icon: "/assets/icons/goful.png"
og_image: "/assets/og/goful.png"

seo:
  title: "Go Game App with AI Review for iPhone & Mac | Goful"
  description: "Play Go (baduk, weiqi) against 40 AI opponents, then let KataGo show where you lost points. Your mistakes become puzzles. iPhone, iPad, and Mac."
  keywords:
    - "go game app"
    - "baduk app"
    - "weiqi app"
    - "learn go game"
    - "go board game offline"
    - "katago iphone"
    - "tsumego app"
    - "go game analysis"

hero:
  pre_headline: "Go (baduk, weiqi) games, lessons, and KataGo review for iPhone, iPad, and Mac"
  headline: "Play Go against 40 opponents, then see exactly where you lost."
  secondary: "KataGo reviews every game on your device and scores each move by the points it gave away."
  subheadline: "Each mistake gets a name you can work on, such as an ignored atari or a misread ladder, and up to five per game come back as puzzles in tomorrow's training. Around that loop sit 79 lessons, classical life-and-death problems, and seven board and stone sets in 2D and 3D."
  cta_label: "Download Free"
  cta_subline: "Free to download · all 40 opponents free · no ads · no account · works offline"
  alt: "Goful on iPhone: a 19×19 game against Sumin on the 3D board, Black to move"

screenshots:
  - src: "/assets/screenshots/goful/1.webp"
    caption: "A 19×19 game against Sumin, a 16 kyu opponent, on the 3D board."
  - src: "/assets/screenshots/goful/2.webp"
    caption: "Game review: KataGo scores every move in points on your device, with both sides' accuracy and the moves that cost you the most."
  - src: "/assets/screenshots/goful/3.webp"
    caption: "A missed capture from your own game, back as a puzzle: Black to play, find the best move."
  - src: "/assets/screenshots/goful/4.webp"
    caption: "The ladder of 40 opponents from 25 kyu to 5 dan, each with a rank and a playing style, plus today's challenge."
  - src: "/assets/screenshots/goful/5.webp"
    caption: "Progress: your rank seal, your rating over time, and what your games say about you."
  - src: "/assets/screenshots/goful/6.webp"
    caption: "A lesson on connected stones, from the Fundamentals track."
  - src: "/assets/screenshots/goful/7.webp"
    caption: "Seven board and stone sets made in Blender: Honinbo, Jade Pavilion, Hanok, Kyoto Night, Glacier, Celestial, and Sumi-e."
  - src: "/assets/screenshots/goful/8.webp"
    caption: "No ads and no account. Goful works offline and does no tracking."

who_for:
  - "You know the rules of Go but can't tell why you keep losing"
  - "You're a kyu player who wants engine analysis of your own games on your phone"
  - "You want your mistakes named in words (an ignored atari, a slow move, the wrong direction) instead of a bare win-rate number"
  - "You like training built from your own weak spots, with puzzles that come back until you solve them"
  - "You're new to Go and want to start with the capture rule, then a ladder of opponents from 25 kyu up"
  - "You want a Go app that works offline, without an account or ads"

who_not_for:
  - "You want to play other people: Goful is single-player, with no online games"
  - "You're a dan player studying professional games; Goful has no game database"
  - "You need a complete joseki dictionary or fuseki course; Joseki Lab's 85 lines are a sampler"
  - "You need your games and progress to sync between devices; each device keeps its own"
  - "You're on Android or Windows: Goful needs iOS 18 or iPadOS 18 or later, or a Mac with macOS 15 or later"

founder:
  entity_type: "Organization"
  name: "Lagerland Apps"
  role: "Independent Apple developer · Finland · one-person studio since 2025"
  location: "Finland"
  overline: "Why we built this"
  heading: "For the player who knows the rules and still can't see why the game slipped away."
  story: "Go's rules take a few minutes to learn. Knowing where a 200-move game went wrong can take years, and a single win-rate number doesn't say much on its own. Goful starts from that question. After each game, KataGo reviews it on your device, scores every move by the points it gave away, and names each mistake in Go terms with a tip for the next game. The mistakes then become your next training session. It is the fourth app in the series after Chessful, Shogiful, and Xiangqiful, and like them it runs without a server or an account."
  signals:
    - "KataGo, an open-source Go engine (MIT), and its official neural network run inside the app, so analysis needs no cloud and no account"
    - "Mistakes are sorted into 13 Go-specific types, among them the ignored atari, the ladder misread, the overplay, and the wrong direction"
    - "Life-and-death problems from public-domain classics, each one checked with KataGo before it ships"
    - "The app comes in 39 languages"
    - "No ad, analytics, or tracking SDKs, and the app collects nothing"
  external_link:
    label: "Read the Lagerland studio backstory →"
    href: "/lagerland-apps/"
  support_email: "support@lagerland.app"
  response_time: "Support emails go to one inbox and are answered personally, usually within a day."

value_points:
  - title: "See where you lost points"
    description: "KataGo replays your game on your device and scores every move by the points it gave away, from brilliant to blunder. You get both sides' accuracy, the three moves that cost you the most, and a graph of the score lead you can drag through the game."
  - title: "Mistakes named in Go terms"
    description: "Each mistake opens with its type, such as an ignored atari, a ladder misread, or a slow move, plus a short explanation, a tip, the engine's line played out stone by stone, and the territory before and after."
  - title: "Train on your own games"
    description: "Up to five of your mistakes per game become puzzles. The daily session mixes them with classical problems and brings back the ones you missed, on a spaced-repetition schedule."
  - title: "Offline, with no account"
    description: "Games, the engine, reviews, lessons, and training all run on your device, so Goful works the same in airplane mode. There is no account to create, and the app collects nothing."

features:
  - title: "40 opponents from 25 kyu to 5 dan"
    description: "Climb a ladder of 40 computer opponents in eight tiers of five, from Novice to Master. Each has a rank and a playing style. Two are open at the start, and beating an opponent twice opens the next. A daily challenge picks one you haven't beaten yet. Every opponent is free, with unlimited games."
  - title: "9×9, 13×13, or 19×19, with handicaps"
    description: "Choose the board size, Japanese or Chinese rules, komi, your color, and 2 to 9 handicap stones (2 to 5 on 9×9). Once you have a rank, the new-game sheet suggests a handicap from the rank gap, one stone per rank."
  - title: "Game review with on-device KataGo"
    description: "Every move is rated brilliant, best, good, inaccuracy, mistake, or blunder by the points it lost, with a guard so a game that's already decided doesn't fill up with blunders. You see the result, both sides' accuracy, your three costliest moves, a winning-chance and score-lead graph, and the engine's preferred move as a ghost stone. Free players get 2 reviews a day at the quick depth; Premium makes them unlimited and runs them at full depth."
  - title: "13 mistake types, each with a tip"
    description: "Ignored atari, self-atari, missed capture, ladder misread, life and death, missed tesuji, dead group, overplay, slow move, unneeded defense, wrong direction, opening mistake, and endgame loss. Each comes with what happened, why it matters, and what to look for next game."
  - title: "Your mistakes become puzzles"
    description: "Up to five of your own mistakes per game turn into puzzles: find the move you missed. The daily session of 3, 5, or 8 puzzles is built from your weaknesses and the puzzles due for review, and always includes at least one life-and-death problem in a session of three or more."
  - title: "Classical life-and-death problems"
    description: "The Tsumego Trail climbs from one-move to three-move and five-move problems taken from Go's oldest books, among them the Xuanxuan Qijing and the Igo Hatsuyōron. Each problem keeps the book's own answer and was checked with KataGo. Capture Drills practice the capturing techniques one by one."
  - title: "79 lessons in eight tracks"
    description: "Fundamentals, Capturing, Life & Death, Fuseki, Joseki, Middlegame, Yose, and Advanced. Each lesson is a short run of pages: explanations with a board diagram, sequences played move by move, puzzles on the board, and a question at the end. The lessons draw on Arthur Smith's The Game of Go (1908), the Song-dynasty Classic of Go in Thirteen Chapters, the Ten Precepts of Go, and AlphaGo's games. Every track is free except Advanced."
  - title: "Joseki Lab, Fuseki Compass, and Yose Counting"
    description: "Joseki Lab has 85 corner sequences in ten families, from the star point to the avalanche, each checked with KataGo; you play one side while the book replies, and a known mistake shows how it gets punished. Fuseki Compass has opening build orders and pick-the-point positions scored by KataGo. Yose Counting asks what an endgame position calls for, then for the move, and scores the two apart."
  - title: "Handicap Dojo and a Skill Assessment"
    description: "The Handicap Dojo has 11 handicap scenarios on 19×19, 13×13, and 9×9, each with a goal, such as winning by 10 points or still being in the game at move 40. The Skill Assessment is twelve positions answered with no hints, and gives a starting rank from 25 kyu to 1 dan and a five-skill radar. Both are free and unlimited."
  - title: "Progress you can act on"
    description: "Your rank as a red seal, your rating over time on a kyu and dan scale, points lost per game phase (fuseki, chuban, and yose), accuracy per game, the skill radar, and weakness trends with arrows. The Dashboard picks one insight from your games, such as how many points your yose leaks per game. The rank is Goful's own estimate from your games, not an official rank. Free players see the last 7 days of history; Premium keeps all of it."
  - title: "Seven board and stone sets, in 2D and 3D"
    description: "Honinbo, Jade Pavilion, Hanok, Kyoto Night, Glacier, Celestial, and Sumi-e, made in Blender. Play on the flat board or the 3D one and switch any time without losing the game. High-contrast stones are an option on the flat board. Every set is free."
  - title: "An in-game coach when you want one"
    description: "Best move shows the engine's suggestion as a ghost stone, and Territory tints the board by who owns each area. Each hint lasts until the next move. Free players get 2 a day; Premium makes them unlimited, and you can hide the coach's buttons in Settings."
  - title: "iPhone, iPad, and Mac"
    description: "On iPad and Mac the controls sit beside the board, and each window can play its own game. The Mac menus and an iPad keyboard add shortcuts for a new game, analyzing a game, passing, undo, stepping through moves, and copying the game as SGF. Game Center adds 56 achievements and 8 leaderboards if you sign in. The app comes in 39 languages."

# Methodology disclosure: emits HowTo schema via _layouts/app.html. Every step
# traces to blueprint §4 (Game screen, Game review, Puzzle session, Progress).
how_it_works:
  heading: "From the last stone to tomorrow's puzzles."
  intro: "This is what happens between the end of a game and your next training session."
  steps:
    - title: "Play a game"
      detail: "Pick one of the open opponents, a board size, the rules, and a handicap if you want one. Two passes end the game: the engine proposes the dead stones, you tap to change any, and Goful counts the score."
    - title: "KataGo reviews every move"
      detail: "Tap “Analyse the game” on the result card and KataGo goes through the game on your device. Every move is rated by the points it lost, both sides get an accuracy score, and your three costliest moves are listed first. Free players get 2 reviews a day at the quick depth; Premium is unlimited at full depth."
    - title: "Mistakes are named in Go terms"
      detail: "Each mistake gets one of 13 types, such as ignored atari, ladder misread, or wrong direction, with an explanation, a tip, the engine's line stone by stone, and the territory before and after."
    - title: "Your mistakes become today's puzzles"
      detail: "Up to five of your mistakes per game become puzzles. The daily session of 3, 5, or 8 puzzles mixes them with classical life-and-death problems. Free players get 3 puzzles a day; Premium is unlimited."
    - title: "Spaced repetition brings misses back"
      detail: "A puzzle you miss comes back the next day. One you solve returns after 1 day, then 6, then at longer gaps, until it sticks."
    - title: "Progress shows what changed"
      detail: "Your rank, rating, accuracy, and points lost per phase update as you play and review. The rank is Goful's own estimate from your games against its opponents, not an official rank."

# Example coaching: each card is the app's own English explanation for that
# mistake type (Localizable.xcstrings explanation.<type>.1.*; checked
# 2026-12-18), quoted as the app spells it.
example_insights:
  overline: "What Goful explains"
  heading: "What a Go mistake looks like, explained."
  intro: "Six examples of what Goful shows in a game review, in the app's own words. Each says what happened, why it matters, and what to look for in your next game."
  cards:
    - tag: "Ignored atari"
      headline: "Your group was in atari, and this move didn’t save it."
      body: "A group in atari can be captured next move. Save it by gaining liberties, or decide to give it up on purpose. When a group is down to one liberty, deal with it before anything else."
    - tag: "Ladder misread"
      headline: "This ladder doesn’t work."
      body: "A ladder only captures if nothing stands in its path. Here a stone on the way changes the result. Before starting or running from a ladder, follow its diagonal to the edge and look for ladder breakers."
    - tag: "Life and death"
      headline: "The life or death of a group was decided here."
      body: "Whether a large group lives can decide the whole game, so it comes before points that only look big. Check the weak groups on the board, yours and your opponent’s, before playing elsewhere."
    - tag: "Overplay"
      headline: "This stone landed in your opponent’s strong area."
      body: "Weak stones right next to a strong position become an easy target and help your opponent build. Approach strong positions from a distance instead of up close."
    - tag: "Slow move"
      headline: "This area was already settled."
      body: "Neither player could gain much here, so the move was slow while a bigger point waited elsewhere. Play the urgent point first, then the biggest point on the board."
    - tag: "Endgame loss"
      headline: "Points were lost in the endgame."
      body: "In the endgame, sente moves come first, the largest first, and only then the largest gote moves. Compare the size of the moves on the board before choosing one."

privacy:
  data_collection: "none"
  tracking: false
  account_required: false
  app_privacy_label: "Goful collects no data and runs no servers of its own. Its privacy manifest declares no tracking and no collected data types, and the app links no advertising or analytics SDKs."
  notes:
    - "No account, and no network code of its own"
    - "KataGo, the reviews, and the coaching all run on your device"
    - "Games, lessons, puzzles, and progress are stored only on your device"
    - "No analytics, advertising, or tracking SDKs"
    - "No camera, photos, microphone, location, or contacts access"
    - "Purchases and the optional Game Center are handled by Apple"
  policy_url: "/apps/goful/privacy/"

faq:
  - q: "What is Goful?"
    a: "Goful is a Go app for iPhone, iPad, and Mac built around one loop: play, find out why you lost, and train on it. You play 40 computer opponents from 25 kyu to 5 dan, the KataGo engine reviews each game on your device and scores every move in points, and the mistakes it finds become puzzles in your daily training. It also has 79 lessons, classical life-and-death problems, and seven board and stone sets. It works offline, without an account or ads."
  - q: "Is Go the same game as baduk and weiqi?"
    a: "Yes. Go is the Japanese-derived name used in English; the game is called weiqi in Chinese and baduk in Korean. Two players place black and white stones on the intersections of a grid, usually 19×19, and the player who surrounds more territory wins. Goful plays it on 9×9, 13×13, and 19×19 boards, with Japanese or Chinese rules."
  - q: "Is Goful good for complete beginners?"
    a: "Yes. On first launch, a new player watches the capture rule acted out on the board and then makes a capture themselves. The Fundamentals track starts from the first stone, and the opponent ladder begins at 25 kyu. If you already play, onboarding skips the rules, and the Skill Assessment gives you a starting rank."
  - q: "What engine does Goful use?"
    a: "KataGo, a strong open-source Go engine, with its official neural network. Both are built into the app and run entirely on your device, so reviews need no cloud and no account. Goful turns KataGo's output into moves scored in points and mistakes named in Go terms. KataGo is under the MIT license, and Settings › Acknowledgements shows its license notices."
  - q: "How strong are the opponents?"
    a: "There are 40 opponents in eight tiers, labeled from 25 kyu to 5 dan. Each is KataGo weakened by its own rank and playing style. The ranks are Goful's own labels, not matched to human ranks or measured against rated players. Two opponents are open at the start, and beating one twice opens the next. All 40 are free, with unlimited games."
  - q: "Can I play against other people?"
    a: "No. Goful is a single-player app with no accounts, servers, or online games. It is meant to make you better between the games you play with people, at a club or online."
  - q: "Does Goful work offline?"
    a: "Yes. Games, the engine, reviews, lessons, training, and progress all run on your device. A connection is needed only for what Apple handles: buying or restoring Premium, and Game Center if you use it. A paid Premium stays on for 7 days without a connection."
  - q: "Is Goful free? What does Premium add?"
    a: "Goful is free to download, and the free tier has no time limit: unlimited games against all 40 opponents, every board set, every lesson except the Advanced track, the Handicap Dojo and the Skill Assessment, 2 game reviews a day at the quick depth, 3 training puzzles a day, 2 coach hints a day, and the last 7 days of progress history. Goful Premium removes the daily limits, runs reviews at full depth, and adds the Advanced lessons, every capture drill, and your whole history. It comes as Monthly or Yearly, each with a free trial for new subscribers, or Lifetime, and all three support Family Sharing. There are no ads in either tier."
  - q: "How does Goful rank me?"
    a: "Your rank comes from your results against Goful's opponents, using the EGF rating formula against their kyu and dan labels. Before you have played enough, it comes from the Skill Assessment: twelve positions answered with no hints, mapped to a rank from 25 kyu to 1 dan. Both are Goful's own estimates and are not calibrated against rated players, so treat the rank as a way to follow your progress, not as an official grade."
  - q: "Where do the life-and-death problems and lessons come from?"
    a: "From public-domain sources: Go classics such as the Xuanxuan Qijing and the Igo Hatsuyōron, Arthur Smith's The Game of Go (1908), the Classic of Go in Thirteen Chapters, and the Ten Precepts of Go. Each problem keeps the book's own answer and was checked with KataGo, and only problems that pass the checks ship. Settings › Acknowledgements credits every source."
  - q: "Can I review games I played somewhere else?"
    a: "No. Goful reviews the games you play in the app against its opponents. On the Mac, and on an iPad with a keyboard, you can copy a game as SGF to open it in another program."
  - q: "What are the tips in Settings?"
    a: "Three optional ways to support the app: “A coffee,” “Supporter,” and “Big thanks.” They unlock nothing, because Premium already includes every feature. They are one-time purchases handled by Apple."
  - q: "Does my progress sync between iPhone, iPad, and Mac?"
    a: "No. Your games, reviews, and training progress stay on the device you use, and there is no account or server to sync through. One Premium purchase does cover iPhone, iPad, and Mac with the same Apple Account; on another device, use Restore purchases to unlock it."
  - q: "Can I change the board and stones?"
    a: "Yes, for free. Choose from seven sets made in Blender: Honinbo, Jade Pavilion, Hanok, Kyoto Night, Glacier, Celestial, and Sumi-e. Each comes in 2D and 3D, and you can switch between the flat and the 3D board during a game. Settings also has high-contrast stones, coordinates, move numbers, a last-move marker, and an option to confirm each move."
  - q: "Does Goful use Game Center?"
    a: "Only if you want it to. Sign-in is offered in Settings and never forced. Your results feed 56 achievements and 8 leaderboards: rating, best and weekly accuracy, win streak, opponents defeated, training streak, puzzles solved, and overall skill. Nothing in the app depends on Game Center."
  - q: "Which languages is Goful in?"
    a: "39: English, Arabic, Catalan, Chinese (Simplified and Traditional), Croatian, Czech, Danish, Dutch, Finnish, French, German, Greek, Hebrew, Hindi, Hungarian, Indonesian, Italian, Japanese, Korean, Malay, Norwegian, Polish, Portuguese, Romanian, Russian, Slovak, Spanish, Swedish, Thai, Turkish, Ukrainian, and Vietnamese, with regional versions of English, French, Portuguese, and Spanish. Japanese, Korean, and Chinese use their own Go terms; the other languages keep the Japanese terms such as atari, sente, and joseki."

support:
  email: "support@lagerland.app"
  url: "/apps/goful/support/"

release:
  first_release: "2026-12-18"
  last_updated: "2026-12-18"
  version: "1.0"

related_apps: ["xiangqiful", "shogiful", "chessful"]

show_body: true
about_heading: "What Goful is: Go games, KataGo review, and training"
last_updated: 2026-12-18
---
Goful is a [Go app for iPhone, iPad, and Mac](#features) for the player who knows the rules and wants to know why the game slipped away. Go, called baduk in Korea and weiqi in China, is played with black and white stones on the intersections of a grid. Two players take turns placing stones, and the one who surrounds more of the board wins.

You start by playing. Forty computer opponents in eight tiers run from 25 kyu to 5 dan, each with a rank and a style, on 9×9, 13×13, or 19×19 boards, with handicap stones when you want them. Every opponent is free. Play on a flat board or a 3D one, in any of seven board and stone sets made in Blender.

After the game, [KataGo](https://github.com/lightvector/KataGo), a strong open-source Go engine, reviews it on your device. It scores every move by the points it gave away and [names each mistake in Go terms](#insights): an ignored atari, a misread ladder, a slow move, the wrong direction. Up to five of your mistakes per game [become puzzles](#how-it-works), and spaced repetition brings back the ones you miss.

Beyond the review there are 79 lessons in eight tracks, classical life-and-death problems from Go's oldest books (each checked with KataGo), Joseki Lab, Fuseki Compass, Yose Counting, the Handicap Dojo, and a Skill Assessment that gives you a starting rank.

Everything runs on your device, and the app collects nothing; the [privacy policy](/apps/goful/privacy/) explains what stays on your device and what Apple handles. Goful has no online play: it is for practice between the games you play with people. If you also play Western, Japanese, or Chinese chess, [Chessful](/apps/chessful/), [Shogiful](/apps/shogiful/), and [Xiangqiful](/apps/xiangqiful/) follow the same loop.

The free version includes unlimited games against all 40 opponents, every board set, and every lesson except the Advanced track, plus two game reviews, three training puzzles, and two coach hints a day. Goful Premium lifts the daily limits, reviews at full depth, and adds the Advanced lessons and your whole progress history, monthly or yearly with a free trial, or once with Lifetime. Published by Lagerland Apps, an independent Apple developer in Finland.
