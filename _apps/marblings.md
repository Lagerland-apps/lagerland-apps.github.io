---
layout: app
slug: marblings
name: "Marblings"
tagline: "A family chore chart where every chore done drops a marble into your shared jar."

# ── UNLISTED: PRE-LAUNCH ──────────────────────────────────────────────────────
# Marblings is not released yet. `status` is deliberately NOT "live": every
# listing on this site filters on `where: "status", "live"` (home, /apps/,
# llms.txt, llms-full.txt, ai-index.json, ai-sitemap.xml, footer,
# you-might-like, the /for/ hubs, the language hubs, the More apps lists), so
# this page exists at its URL and appears nowhere else. `sitemap: false` keeps
# it out of sitemap.xml and `noindex: true` keeps it out of search results.
#
# The URLs are needed before release: the app's Plus screen (LegalLinks) and
# App Store Connect's Privacy Policy URL point to /apps/marblings/privacy/, the
# Support URL is /apps/marblings/support/, the Marketing URL is this page, and
# App Review opens them.
#
# Facts: ~/Downloads/housework/APP_BLUEPRINT.md (the app's folder is called
# "housework"; written from the code 2026-12-31) and MASTER.md. App Store ID
# 6853818203. iPhone and iPad by owner decision 2026-12-31 although App Store
# Connect holds only iPhone screenshots so far.
# House rules for every language (blueprint §8):
# - "Marblings", "Marblings Plus" and "Plus" are never translated or inflected.
#   The app's first name never appears anywhere.
# - Points stand under each name on the main screen, so never say nobody is
#   ranked or that there are no points. True: the reward is shared, and awards
#   never compare.
# - Nobody approves a chore. No money, bank or card; "Extra allowance" is only
#   a reward a family can pick.
# - The free widget is the jar on the Home Screen. Today, Next reward and every
#   Lock Screen widget need Plus.
# - Never promise an end to nagging or children who love chores. No numbers of
#   families, no ratings, no quotes.
# - Use the app's own words in each language (docs/GLOSSARY.md in the app).
# Prices and the trial length stay out of the prose until Apple approves the
# products (a token for a product the catalog doesn't list would print
# literally); the paid plan cards below hide themselves until then.
# Screenshots: the 10 App Store slides of 2026-12-31, 990 px WebP; per-language
# sets for de fr es it pt nl ja ko id es-mx pt-br zh pl tr ru ar.
#
# ON LAUNCH: follow ~/Downloads/githubcode/MARBLINGS-LAUNCH.md (outside the repo).
status: upcoming
sitemap: false
noindex: true
# Pre-launch only: the catalog lists live platforms only. Ignored once the
# catalog has them (_includes/app-facts.html). Delete on launch.
prelaunch_platforms: ["iOS", "iPadOS"]
# ──────────────────────────────────────────────────────────────────────────────

quick_answer: "Marblings is a chore chart app for families, on iPhone and iPad. You tap a chore and then who did it, and a glass marble in that person's color, with a tiny picture of the chore inside, drops into a jar the whole family shares. When the marbles reach the line you drew on the glass, you all get what you picked, such as pizza night. Everyone with an iPhone or iPad sees the same jar through iCloud, and a child without a phone can use a parent's. There are 100 chores with pictures, so kids who can't read yet can join in, and chores can take turns, come with a reminder, or go to whoever the jar picks. The free version covers a family of any size with 12 chores at a time; Marblings Plus removes the limits, and one purchase covers the whole household. It has no account, no ads, and no tracking."

category: lifestyle

app_store_url: "https://apps.apple.com/app/id6853818203"

price:
  model: freemium
price_tier: "Plus"
price_override: "Free for the whole family · Plus removes the limits"

pricing_note: "The free version has no time limit and covers a family of any size. Plus removes the limits for everyone in the household with one purchase. Monthly and Yearly renew until you cancel; Forever is paid once."

plans_footnote: "Prices in USD; the App Store shows your local price at checkout. Yearly starts with a free trial for new subscribers; cancel at least 24 hours before it ends and you aren't charged. Monthly and Yearly renew automatically unless you cancel at least 24 hours before the current period ends, in your App Store settings. Forever is a one-time purchase that never renews. One purchase covers the whole household, and all three support Family Sharing. Restore is on the Marblings Plus screen. If Plus ends, nothing is taken off your board."

plans:
  - name: "Free"
    price: "{P_ZERO}"
    summary: "The whole family, every marble, with no time limit and no account."
    features:
      - "Any number of people, and as many marbles as you earn"
      - "12 chores at a time, your own included"
      - "3 of them with days, turns, and a reminder"
      - "One reward at a time"
      - "One Tidy Party a week"
      - "Your last four jars on the shelf"
      - "The same jar on everyone's iPhone and iPad"
      - "The jar widget, Control Center buttons, Siri, and Shortcuts"
  - name: "Plus · Monthly"
    price: "{P_MONTHLY}/mo"
    kind: monthly
    summary: "No limits for the whole household, billed monthly."
    features:
      - "All 100 chores and as many of your own as you like"
      - "Days, turns, and reminders for every chore"
      - "Several rewards at once, and a Tidy Party any day"
      - "Every jar you've filled, and your year in marbles"
      - "Four more jar designs, and all the widgets"
  - name: "Plus · Yearly"
    price: "{P_YEARLY}/yr"
    kind: yearly
    summary: "The same Plus, billed once a year after a free trial."
    features:
      - "Free trial for new subscribers"
      - "Everything in Plus · Monthly"
      - "About {SAVE_YEARLY}% less than twelve months of Monthly"
      - "One purchase for the whole household"
  - name: "Plus · Forever"
    price: "{P_LIFETIME} once"
    kind: lifetime
    highlight: true
    highlight_label: "Pay once"
    summary: "All of Plus for your family, with one payment."
    features:
      - "Everything in Plus"
      - "One-time purchase, never renews"
      - "Family Sharing included"

icon: "/assets/icons/marblings.png"
og_image: "/assets/og/marblings.png"

seo:
  title: "Chore Chart App for Kids and Families | Marblings"
  description: "Every chore your kids finish drops a glass marble into the family jar. Fill it for pizza night. 100 chores with pictures, on every iPhone and iPad."
  keywords:
    - "chore chart app for kids"
    - "chore chart app for family"
    - "family chore app with rewards"
    - "marble jar reward system at home"
    - "reward chart app for kids"
    - "chore app for kids and parents"
    - "chore rotation app"
    - "chore chart app for ipad"

hero:
  pre_headline: "Family chore chart for iPhone and iPad"
  headline: "Every chore drops a marble in the jar. Fill it for pizza night."
  secondary: "Your daughter unloads the dishwasher after school, and the marble falls into the jar on your phone at work."
  subheadline: "Tap the chore, tap who did it, and a glass marble with a tiny picture of that chore clinks into the family's jar. When the marbles reach the line you drew, you all get what you picked. Kids who can't read yet go by the pictures, and a child without a phone can use yours."
  cta_label: "Start your family's jar"
  cta_subline: "Free for a family of any size · no account · no ads · iPhone and iPad"
  alt: "Marblings app icon: a red swirled marble dropping into a glass jar of blue, yellow, pink, and green marbles"

screenshots:
  - src: "/assets/screenshots/marblings/1.webp"
    alt: "Marblings' main screen: a glass jar of marbles on a wooden shelf, with the family's clay animals and their chores below, and a vacuum turning into a blue marble"
  - src: "/assets/screenshots/marblings/2.webp"
    alt: "The chore chart in Marblings: making the bed, feeding the pet, setting the table, cooking dinner, and homework, with a marble on each day somebody did it"
  - src: "/assets/screenshots/marblings/3.webp"
    alt: "The marbles have reached the line on the jar in Marblings, and the family gets its pizza night, earned together with 92 marbles"
  - src: "/assets/screenshots/marblings/4.webp"
    alt: "A parent at work sees on their iPhone that Mia has fed the pet at home"
  - src: "/assets/screenshots/marblings/5.webp"
    alt: "Monday in Marblings: last week's jar has its cork, and Leo gets the Does It All award for taking on all kinds of chores"
  - src: "/assets/screenshots/marblings/6.webp"
    alt: "Logging a chore in Marblings: fold laundry, worth 120 points, and the four family members to choose from under Who did it?"
  - src: "/assets/screenshots/marblings/7.webp"
    alt: "The catalog of 100 chores in Marblings, drawn as an open dollhouse with a room each for the kitchen, laundry, bathroom, pets, and more"
  - src: "/assets/screenshots/marblings/8.webp"
    alt: "A shake of the phone, and the jar in Marblings has picked Sam to do the next chore"
  - src: "/assets/screenshots/marblings/9.webp"
    alt: "A Tidy Party in Marblings with 57 seconds left on a red sun behind the jar, while marbles pile up inside"
  - src: "/assets/screenshots/marblings/10.webp"
    alt: "Marblings in the evening: the same jar and shelf by lamplight, in deep teal"

who_for:
  - "You've asked about the trash three times today, and you'd like everyone to see for themselves whose turn it is"
  - "Your kids fill a marble jar at school, and you'd like one at home"
  - "You're at work when the kids get home, and you'd like to see that the dog has been fed"
  - "You have a child who can't read yet, or one who doesn't have a phone"
  - "You're tired of keeping track of whose turn it is"
  - "You want everyone to work toward one treat, parents included"

who_not_for:
  - "You want to pay an allowance through the app. Marblings counts points and marbles, and has no bank account or card"
  - "You want to approve each chore before it counts. Whoever did it logs it, and a wrong tap can be taken back for five minutes"
  - "Someone wants to join from an Android phone. Sharing goes through iCloud, so each person who joins on their own device needs an iPhone or iPad"
  - "You need a family calendar or a to-do list. Chores can have days, turns, and a reminder, and that's as far as the planning goes"
  - "You want an Apple Watch app, a Mac app of its own, or a web version"

value_points:
  - title: "They can see what they did"
    description: "Each marble has the color of whoever did the chore and a tiny picture of it inside: a food bowl, a laundry basket, a red vacuum. By Thursday the jar shows who has been busy. Tap any marble, and it says who it's from, what they did, and on which day."
  - title: "The same jar on everyone's phone"
    description: "Send each person a link, and whatever anyone does at home falls into the jar on all your iPhones and iPads. If you've had the app closed all day, the marbles you missed rain in when you open it. Sharing uses your own iCloud, so nobody signs up for anything."
  - title: "One reward for all of you"
    description: "Draw a line on the glass and decide what happens when the marbles get there. Everyone's marbles count toward it, the parents' too, and a big job such as cleaning the oven makes a bigger marble. The jar starts empty every Monday, and the count toward the reward carries on."
  - title: "The app remembers whose turn it is"
    description: "Mia feeds the dog today, Leo tomorrow. Set the days once, and the turns go around by themselves, with a reminder if you want one. When nobody volunteers, shake your phone and the jar picks someone, leaning toward whoever has done the least this week."

features:
  - title: "Two taps and a clink"
    description: "Tap the laundry basket, and the family's faces gather around it. Tap a face, and the basket shrinks into a glass marble that drops into the jar with a clink you can feel. Tilt the phone, and the marbles roll. A wrong tap can be taken back for five minutes."
  - title: "100 chores, each with its own picture"
    description: "From setting the table to shoveling snow, sorted into ten groups such as Kitchen, Laundry, Pets, and Outdoors. Each chore suggests points, an age, and how often to do it, and you can change all of it. Filter by age to find jobs for a four-year-old, or add your own chore with any of the pictures."
  - title: "A chore chart for the week"
    description: "A sheet of paper is taped to the wall beside the jar: chores down the side, Monday to Sunday across the top. Where a paper chart has a check mark, this one has the marble of whoever did it. Tap one of today's boxes to log a chore, or swipe back to earlier weeks."
  - title: "30 rewards, or one of your own"
    description: "Pizza night, movie night, swimming, a blanket fort, staying up late, extra screen time. Pick one or type in your own, then drag the line up or down on the glass. When the marbles reach it, everyone's phone celebrates."
  - title: "Days, turns, and reminders"
    description: "Trash on Tuesday, bathroom on Saturday. Any chore can come around on the days you choose, for one person, for several in turn, or for whoever has a minute. The week view shows who has what. If Leo swaps with Mia today, the order goes on as usual afterward."
  - title: "Shake the jar for a volunteer"
    description: "When a job is left and everyone looks at the ceiling, shake the phone. The jar tosses up one of you. Whoever has done less this week is a little likelier to be picked, and never more than three times as likely as anyone else."
  - title: "Tidy Party"
    description: "Ten minutes, everybody at once. The sun behind the jar wanes like a kitchen timer while the marbles pile up, so even a child who can't tell time sees how much is left. At the end they all pour into the week's jar. Handy when Grandma is on her way."
  - title: "Jars that stay on the shelf"
    description: "On Monday last week's jar gets a cork and goes up on the shelf, next to the weeks before it. Take one down to see who did what, give it a label, or share it as a picture, with or without names."
  - title: "A thank-you they can see"
    description: "Hold a marble to thank whoever earned it, and it glows in the jar on their phone too. One of Monday's awards, Much Appreciated, is for a chore that earned a thank-you."
  - title: "Widgets, Control Center, and Siri"
    description: "Put the jar on your Home Screen and log a chore right from the widget. Add a button to Control Center, or ask Siri whose turn it is to feed the pet. With Plus, more widgets show today's chores and your next reward, on the Lock Screen too."
  - title: "Every phone in its own language"
    description: "The app is in English and 33 more languages, and the built-in chores follow the phone they're on. For the same marble, one parent reads Vacuum, the other Staubsaugen, and Grandpa Imurointi."
  - title: "For small hands and different eyes"
    description: "Every marble color has its own swirl, so nobody has to tell red from green. VoiceOver reads the jar and the chart, text grows to the largest sizes, and Reduce Motion has a calmer version of every movement. On iPad and the iPhone Duo, the jar and the chores get more room."

how_it_works:
  heading: "The first marble drops before you've typed a word."
  intro: "A family of four is set up with about eight taps and four names, and there are marbles in the jar from the start."
  steps:
    - title: "Drop the first marble"
      detail: "Open the app and there's an empty jar with one marble hanging over it. Let it fall. That one is yours."
    - title: "Add the family"
      detail: "Type a name, and that person gets a clay animal, a marble color, and their first marble in the jar. There are 34 animals to choose from, and a nickname is fine."
    - title: "Pick your chores"
      detail: "Six common ones are already circled. Keep them or swap them now, and look through all 100, room by room, whenever you like."
    - title: "Decide what you're filling it for"
      detail: "Choose a reward, and a line appears on the glass. Move it closer for small kids or higher for a day trip."
    - title: "Invite the others"
      detail: "Send each person who has an iPhone or iPad their own link. They open it, and the family's marbles rain into the jar on their screen. Anyone without a device logs on yours."
    - title: "Tap when something's done"
      detail: "The chore, then who did it. On Monday the jar gets its cork, everyone who helped gets an award, and a new one starts."

example_insights:
  heading: "On Monday, everyone who helped gets an award."
  intro: "The jar gets its cork, and the marble an award was given for rises out of the pile while its owner steps up. An award says something true about one person and never compares two. There are 17, and these are six of them, in the app's own words."
  cards:
    - headline: "Does It All"
      body: "Took on all kinds of chores."
    - headline: "Kitchen Star"
      body: "Helped keep the kitchen going."
    - headline: "Pet Pal"
      body: "Took good care of a pet."
    - headline: "Green Thumb"
      body: "Looked after plants or the garden."
    - headline: "Early Bird"
      body: "Was helping before eight in the morning."
    - headline: "Big Marble"
      body: "Took on one of the big jobs."

comparison_table:
  intro: "A paper chart on the fridge is a fine way to start. This is what changes when it becomes a jar."
  competitors: ["Marblings", "A paper chart on the fridge"]
  rows:
    - feature: "Marking a chore as done"
      values: ["Two taps, a marble, and a clink", "A check mark or a sticker"]
    - feature: "Seeing it from work"
      values: ["The marble falls into the jar on your phone", "When you get home"]
    - feature: "Kids who can't read yet"
      values: ["Every chore has a picture", "If you draw them"]
    - feature: "Whose turn it is"
      values: ["Goes around by itself, or the jar picks", "Somebody has to remember"]
    - feature: "A reward for everyone"
      values: ["A line on the glass, and all your marbles count", "Count the stickers"]
    - feature: "A new week"
      values: ["An empty jar on Monday, and the old one on the shelf", "Print or draw a new chart"]

faq:
  - q: "What is Marblings?"
    a: "Marblings is a chore chart app for families on iPhone and iPad. Every chore somebody finishes becomes a glass marble in that person's color and drops into a jar the whole family shares. When the marbles reach the line you've drawn on the glass, you get the reward you picked together. On Monday the jar goes on a shelf and a new week begins."
  - q: "How does a marble jar reward system work at home?"
    a: "The same way it does in many classrooms: somebody helps, a marble goes into the jar, and when there are enough of them everyone gets a treat. At home you agree on the chores, on the reward, and on how full the jar has to be. In Marblings the jar is on your phone, each marble shows which chore it was for and who did it, and bigger jobs make bigger marbles."
  - q: "Is Marblings free? What does Plus add?"
    a: "The app is free to download, and the free version has no time limit. It covers a family of any size and any number of marbles, with 12 chores at a time, 3 of them on a schedule, one reward at a time, one Tidy Party a week, and your last four jars. Marblings Plus removes those limits and adds four more jar designs, more widgets, and a look back at your year in marbles. You can pay monthly, yearly after a free trial, or once with Forever, and the app can remind you two days before the trial ends. There are no ads in either version."
  - q: "Does everyone in the family have to pay for Plus?"
    a: "No. One person buys it, and the whole household has it. It reaches the others through the shared jar once Marblings has been opened on the phone that paid. All three ways to pay support Apple's Family Sharing as well."
  - q: "Do my kids need their own phone?"
    a: "No. The whole family can use one iPhone or iPad: tap the chore, then tap who did it. Everyone has their own animal, so even small children find themselves. If a child gets a device later, invite them then, and their marbles are all still there."
  - q: "How do I share the jar with my family over iCloud?"
    a: "Open Settings in Marblings and send each person a link. A link works once, for one person. Everyone who joins needs an iPhone or iPad with their own Apple Account and iCloud turned on. Whoever created the household sends the invitations and can stop sharing at any time, and everyone else can leave when they want."
  - q: "What ages is Marblings for?"
    a: "It's made for families with children of about 4 to 14. Each of the 100 chores suggests an age, from 4 up, and you can filter the catalog to find something a small child can do. Kids who can't read yet go by the pictures. Parents earn marbles too."
  - q: "Can we add our own chores?"
    a: "Yes. Make up a chore, choose any of the 100 pictures for it, and set how many points it's worth. You can also change the name, points, and picture of the built-in ones. In the free version your own chores count toward the 12 on your board."
  - q: "Can chores rotate between the kids?"
    a: "Yes. Choose the days a chore comes around and the people who take turns, and Marblings keeps track of who is next. You can swap for a single day without changing the order, and add a reminder. When a chore has no turn, shake the phone and the jar picks someone."
  - q: "Does Marblings rank the children?"
    a: "Each person's points for the week stand under their name, so you can see who has done how much. The reward belongs to everyone, though, because all the marbles count toward the same line. Monday's awards never compare people: each says something true about what that person did."
  - q: "Someone tapped the wrong person. Can I undo it?"
    a: "Yes. Tap Undo right after logging. It works for five minutes, for the latest chore, on the device that logged it."
  - q: "Somebody's marbles don't show up on my phone. What can I do?"
    a: "Check that both phones are online and that iCloud is on for Marblings in Settings, under your name, iCloud. Chores logged without a connection are sent once the phone is online again. If it still doesn't work, email support@lagerland.app with the version from the app's settings."
  - q: "Does Marblings work offline?"
    a: "Yes. The jar, the chart, and logging all work without a connection, and the others see your marbles once you're back online. You need a connection to send or open an invitation and to buy or restore Plus."
  - q: "Does Marblings collect data about my children?"
    a: "No. There's no account, no ads, no analytics, no tracking, and no code from other companies. Names, chores, and marbles stay on your devices and in your own iCloud, where we can't read them. A nickname is enough, and the app never asks for an age, a photo, an email address, or a location."
  - q: "What happens to our jars if I cancel Plus?"
    a: "Nothing is taken off your board or deleted. You keep what you have and can log as before, but you can't add chores, schedules, or rewards beyond the free limits, and the shelf shows your last four jars. The older ones are kept and come back with Plus. Cancel in Settings, under your name, Subscriptions."
  - q: "Which devices does Marblings run on?"
    a: "iPhone and iPad with iOS or iPadOS 26.2 or later, including the iPhone Duo, folded or open. There's no Apple Watch app, no Mac app of its own, and no Android or web version."
  - q: "Which languages is Marblings in?"
    a: "English and 33 more: Arabic, Catalan, Chinese (Simplified and Traditional), Croatian, Czech, Danish, Dutch, Finnish, French, German, Greek, Hebrew, Hindi, Hungarian, Indonesian, Italian, Japanese, Korean, Malay, Norwegian, Polish, Portuguese, Romanian, Russian, Slovak, Slovenian, Spanish, Swedish, Thai, Turkish, Ukrainian, and Vietnamese. The app follows each device's language, so two people in one family can use it in two languages."

privacy:
  tracking: false
  account_required: false
  data_collection: "none"
  app_privacy_label: "Marblings collects no data, which is the App Store privacy label “Data Not Collected.” Its privacy manifest declares no tracking and no collected data, and the app contains no code from other companies."
  notes:
    - "No account, no password, and no server of ours"
    - "Names, chores, and marbles are kept on your devices and, if you use iCloud, in your own iCloud"
    - "What your family writes is encrypted on your device before it goes to iCloud, and we can't read it"
    - "Only the people you invite can see your jar"
    - "No ads, no chat, no analytics, and no third-party code"
    - "The only permission it asks for is notifications, for reminders and Tidy Parties"
  policy_url: "/apps/marblings/privacy/"

founder:
  entity_type: "Organization"
  name: "Lagerland Apps"
  role: "Independent Apple studio · Finland"
  photo: "/assets/icons/lagerland-mark.png"
  heading: "The classroom marble jar, built for families."
  bio: "Teachers have used a marble jar for years: somebody helps, a marble goes in, and the whole class gets the treat. We built one for families. The jar has real physics, so every marble falls, rolls, and settles, and each of the 100 chores, 34 animals, and 30 rewards was modeled in 3D to look like clay. Logging stays at two taps, because nobody keeps up a chart that takes longer than the chore."
  support_email: "support@lagerland.app"
  response_time: "Support emails are answered personally, usually within a day."
  signals:
    - "100 chores, 34 animals, and 30 rewards, each with its own 3D picture"
    - "In English and 33 more languages"
    - "No ads, no analytics, and no third-party code in an app that children use"
    - "Paid for by Marblings Plus, never by ads or data"

support:
  email: "support@lagerland.app"
  url: "/apps/marblings/support/"

release:
  first_release: "2026-12-31"
  last_updated: "2026-12-31"
  version: "1.0"

related_apps: ["whileback", "taskful-day", "earnlock"]

show_body: true
about_heading: "What Marblings is: a chore chart you fill together"
last_updated: 2026-12-31
---

"Who took out the trash last?" In most homes nobody knows, and the person who asks usually ends up doing it. Marblings is a [chore chart app](#features) that answers with a marble. Whoever finishes a chore taps it, then taps their own animal, and a glass marble drops into the family's jar. It has their color, and the trash bag is in there, very small.

## A marble jar, like the one at school

Many children know the marble jar from their classroom. Somebody helps, a marble goes in, and when the jar is full the whole class gets a treat. Marblings brings it home. You draw a line on the glass and choose what you're filling it for: pizza night, a trip to the pool, a blanket fort in the living room. Everyone's marbles count, so a six-year-old who sets the table gets the family closer to pizza in the same way as the parent who cleans the oven.

## The jar is where you are

Families are rarely all at home at once. When the dog gets fed at four, the marble falls into the jar on your phone at the office. You send each person a link, and sharing goes through your own iCloud between iPhones and iPads. A child who doesn't have a phone uses yours, and one who can't read yet goes by the pictures.

## Whose turn it is

Chores can come around on the days you choose and go from one person to the next. If nobody has a turn and nobody volunteers, shake the phone, and the jar picks someone. When the whole place needs it, start a Tidy Party: ten minutes on the clock, everyone tidying at once, and all the marbles poured into the jar at the end.

## Free for the family, with Plus when you need more

The free version covers a family of any size and has no time limit. It has room for 12 chores, one reward, and one Tidy Party a week. Marblings Plus removes the limits for the whole household with one purchase, paid monthly, yearly after a free trial, or once. Nobody needs an account, and the app has no ads and collects no data; the [privacy policy](/apps/marblings/privacy/) has the details.

For the jobs that only come up every few weeks, such as the air filter or the flea treatment, [Whileback](/apps/whileback/) shows how long it's been. If screen time is a topic at yours too, [EarnLock](/apps/earnlock/) keeps distracting apps locked until you've earned them with steps. Both come from the same studio, Lagerland Apps in Finland.
