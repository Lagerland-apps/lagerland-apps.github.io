---
layout: app
slug: whileback
name: "Whileback"
tagline: "See how long it's been since you last did it, for the things that come up every few weeks."

# ── UNLISTED: PRE-LAUNCH ──────────────────────────────────────────────────────
# Whileback is not released yet. `status` is deliberately NOT "live": every
# listing on this site filters on `where: "status", "live"` (home, /apps/,
# llms.txt, llms-full.txt, ai-index.json, ai-sitemap.xml, footer,
# you-might-like, /lagerland-apps/, the /for/ hubs, the language hubs), so this
# page exists at its URL and appears nowhere else. `sitemap: false` keeps it
# out of sitemap.xml and `noindex: true` keeps it out of search results.
#
# The URLs are needed before release: the app's paywall and App Store
# Connect's Privacy Policy URL point to /apps/whileback/privacy/, its Support
# URL is /apps/whileback/support/, and App Review opens them.
#
# Facts: ~/Downloads/sincewhen/APP_BLUEPRINT.md (§1 to §8, §10; verified
# 2026-12-05). House rules for every language, from the blueprint and the
# app's copy rules (docs/appstore/metadata.md):
# - Never claim streaks, scores, goals or a to-do list; "expected" dates are
#   estimates from past logs. Never use the words streak (except to say there
#   are none), missed, failed or should about the user.
# - Never market reminders or the Medication starter for medication safety.
# - Free plan = 3 events, archived ones included. Pro = unlimited events,
#   iCloud sync, logging with Siri. Asking Siri "When did I last…" is free.
# - No restore or import from a backup file (v1.1). No Mac, Watch or Android.
# - Seven Home Screen widgets on iPhone, eight on iPad; log buttons on Timer and
#   Four Timers only; the Lock Screen widget has no log button.
# - Don't quote the app's onboarding headline (it repeats a competitor's line).
# - "Whileback" and "Whileback Pro" are never translated.
# - App languages: the UI is translated into 32 languages besides English
#   (SW-32, in development on 2026-12-06; owner decision 2026-12-06: the pages
#   may say so). Re-check before launch (ISSUES.md).
# Prices stay out of the prose until the three Pro products are approved (a
# token for a product the catalog doesn't list would print literally); the
# plan cards below hide themselves until then.
# Screenshots: the 6 C-moments App Store slides (updated 2026-12-07, app UI localized per language), 990 px WebP;
# per-language sets for de fr es it pt nl ja ko id es-mx pt-br zh pl tr ru ar.
#
# ON LAUNCH: follow ~/Downloads/githubcode/WHILEBACK-LAUNCH.md (outside the repo).
status: upcoming
sitemap: false
noindex: true
# Pre-launch only: the catalog lists live platforms only. Ignored once the
# catalog has them (_includes/app-facts.html). Delete on launch.
prelaunch_platforms: ["iOS", "iPadOS"]
# ──────────────────────────────────────────────────────────────────────────────

quick_answer: "Whileback is a last-done log for iPhone and iPad. It tells you how long it's been since you last did the things that come up every few weeks: watering the plants, changing the sheets, a flea treatment, an oil change, or a haircut. Each thing gets a tile with a kitchen-timer dial, and one tap logs it, with Undo. After three logs, Whileback works out how often you usually do it and when it's next expected, so you never set a schedule. It keeps no streaks or scores; when something runs past its usual time, the tile says “A little overdue” and waits. Insights lists what's coming up today and tomorrow. You can log from Home Screen widgets or a reminder, and ask Siri when you last did something. There's no account and no tracking, and the app collects no data. It's free for 3 events; Whileback Pro adds unlimited events, iCloud sync between iPhone and iPad, and logging with Siri, paid monthly, yearly, or once."
category: productivity

app_store_url: "https://apps.apple.com/app/id6842517371"

price:
  model: freemium
price_tier: "Pro"
price_override: "Free for 3 events · Pro removes the limit"

pricing_note: "The free plan has every feature except iCloud sync and logging with Siri, for up to 3 events. Pro removes the limit and adds both. Monthly and Yearly renew until you cancel; Lifetime is paid once."

plans_footnote: "Prices in USD; the App Store shows your local price at checkout. There is no free trial, because the free plan has no time limit: you can use every free feature with up to 3 events before you decide. Monthly and Yearly renew automatically until you cancel them in Settings, and you can share them with your family through Family Sharing. Lifetime is a one-time purchase that never renews and isn't shared through Family Sharing. Restore purchases is on the Whileback Pro screen. If Pro ends, every event stays and you can keep logging it."

plans:
  - name: "Free"
    price: "{P_ZERO}"
    summary: "Everything except sync and Siri logging, with no time limit and no account."
    features:
      - "Up to 3 events, archived ones included"
      - "One-tap logging, past dates, and notes"
      - "Learned rhythm, calendar, charts, and Insights"
      - "Reminders and all the widgets, log buttons included"
      - "Ask Siri when you last did something"
      - "Backup to iCloud Drive, export as JSON or CSV"
  - name: "Pro · Monthly"
    price: "{P_MONTHLY}/mo"
    kind: monthly
    summary: "No limit, billed monthly."
    features:
      - "Unlimited events"
      - "iCloud sync between iPhone and iPad"
      - "Log with Siri and Shortcuts"
      - "Family Sharing, cancel anytime"
  - name: "Pro · Yearly"
    price: "{P_YEARLY}/yr"
    kind: yearly
    summary: "The same Pro, billed once a year."
    features:
      - "Everything in Pro · Monthly"
      - "One payment a year"
      - "Family Sharing, cancel anytime"
  - name: "Lifetime"
    price: "{P_LIFETIME} once"
    kind: lifetime
    highlight: true
    highlight_label: "Pay once"
    summary: "Pro for good, with one payment."
    features:
      - "Everything in Pro"
      - "One-time purchase, never renews"
      - "Restore it on a new device"

icon: "/assets/icons/whileback.png"
og_image: "/assets/og/whileback.png"

seo:
  title: "Whileback: When Did I Last? Log for iPhone and iPad"
  description: "See how long it's been since you watered the plants or changed the sheets. One tap logs it, and Whileback learns how often you usually do it."
  keywords:
    - "when did i last app"
    - "last time i did it app"
    - "last done log"
    - "how long since app iphone"
    - "household chore log iphone"
    - "track when you last did something"
    - "oil change and flea treatment log"
    - "chore tracker without streaks"

hero:
  pre_headline: "Last-done log for iPhone and iPad"
  headline: "Tap when it's done. See how long it's been."
  secondary: "For the things that come up every few weeks: the plants, the sheets, the flea treatment, the oil change."
  subheadline: "Every chore gets its own kitchen-timer dial. One tap logs it and the hand winds back to twelve. After a few logs, Whileback knows how often you usually do it and when it's due again, and nothing turns red when life gets in the way."
  cta_label: "Start with three events free"
  cta_subline: "Free for 3 events · no account · no tracking · iPhone and iPad"
  alt: "Whileback app icon: a kitchen-timer dial on cream paper with a burnt-orange hand"

screenshots:
  - src: "/assets/screenshots/whileback/1.webp"
    alt: "Whileback's Home screen: timer tiles for watering the plants, a flea treatment, the sheets, and a haircut, each showing how many days it's been"
  - src: "/assets/screenshots/whileback/2.webp"
    alt: "An event's details in Whileback: a dial for watering the plants, usually every 7 days, expected tomorrow, with 26 logs"
  - src: "/assets/screenshots/whileback/3.webp"
    alt: "The log sheet in Whileback: log an oil change now, yesterday, or on a custom date and time, with an optional note"
  - src: "/assets/screenshots/whileback/4.webp"
    alt: "Whileback's Insights tab: what's expected today and tomorrow, what's a little overdue, and what was recently done"
  - src: "/assets/screenshots/whileback/5.webp"
    alt: "Whileback widgets on the iPhone Home Screen: Four Timers with log buttons and Paper Tape with a track for each event"
  - src: "/assets/screenshots/whileback/6.webp"
    alt: "Whileback's Home screen in dark mode, in espresso brown with orange accents"

who_for:
  - "You keep wondering when you last changed the sheets, replaced the air filter, or descaled the coffee machine"
  - "You have a pet and want to know when the last flea treatment was without digging through receipts"
  - "You look after a car or a houseful of plants and want the last oil change or watering in one place"
  - "You've given up on habit apps because one busy week broke a streak and the guilt took over"
  - "You'd like light personal records: the last haircut, the last dentist visit, the last call to a friend"

who_not_for:
  - "You want streaks, goals, or a daily target. Whileback shows how much time has passed and keeps no score"
  - "You need a to-do list or a calendar with due dates you set. Expected dates are estimates from your own past logs"
  - "You need medication reminders you can rely on. A reminder is one silent alert at 10:00 on the expected day"
  - "You want to import a backup file. You can export everything, but the app can't read a file back in"
  - "You want it on a Mac, an Apple Watch, or Android, or want to share your events with another person"

value_points:
  - title: "How long it's been, at a glance"
    description: "Every event is a tile with a kitchen-timer dial and a readout: 6 DAYS, 37 MIN, or Just now. The dial's arc fills as the usual gap comes around again, so the plants that need water tomorrow look different from the sheets you changed yesterday."
  - title: "It learns each thing's rhythm"
    description: "After three logs, Whileback works out how often you usually do something, such as Usually every 7 days, and the day it's next expected. Recent gaps count more, and the six months you forgot about don't throw it off. Prefer a fixed rhythm? Set it yourself for any event."
  - title: "Time as information, never a score"
    description: "Whileback keeps no streaks. When something runs past its usual time, its tile says “A little overdue” in warm rust and waits until you get to it. Reminders are optional, arrive once at 10:00 on the expected day, and make no sound."
  - title: "Log it from wherever you are"
    description: "Tap a tile, tap Log it on a reminder, or tap a widget button on your Home Screen without opening the app. Ask Siri “When did I last water the plants in Whileback?” for free, and with Pro, log by voice too."

features:
  - title: "Timer tiles and one-tap logging"
    description: "Tap a tile to log it now. The hand winds back to twelve, a haptic confirms it, and Undo stays up for five seconds in case you tapped the wrong one. Touch and hold a tile to log yesterday, pick a date, view its insights, edit, pin, or archive it."
  - title: "Log any past date"
    description: "Forgot to log it? Choose Now, Yesterday, or Custom with any date and time, and add a note if you like. The sheet stays open, so you can enter several past dates in a row when you start. Edit or delete any log later."
  - title: "Details, calendar, and charts"
    description: "Open an event for a large live dial with total logs, usual rhythm, last logged, and when it's expected. A month calendar marks every day you did it and the expected day. After a few logs, charts show the days between each time and how often you did it each month."
  - title: "Insights and the Logs tab"
    description: "Insights lists what's expected today and tomorrow, what's a little overdue, and what you did recently, with your logs this month and the event you logged most. The Logs tab is a diary of everything you've logged, day by day."
  - title: "Widgets with log buttons"
    description: "Seven Home Screen widgets on iPhone and eight on iPad, from a single Timer to Paper Tape, a track for each event with a mark for every day you logged it, and a Year Register. Timer and Four Timers have log buttons. A Lock Screen widget shows one event's dial."
  - title: "Reminders on the expected day"
    description: "Turn on a reminder for any event, and on its expected day a notification at 10:00 says it's usually about now. Log it right from the notification or open the details. There's no sound or badge, and it never repeats once the day has passed."
  - title: "Siri and Shortcuts"
    description: "Ask “When did I last water the plants in Whileback?” and Siri answers. The answer can feed your own shortcuts, and an Open Event action jumps straight to an event. With Whileback Pro, log an event by voice, with an optional date and note."
  - title: "Backup, export, and sync"
    description: "Whileback keeps a backup file in your iCloud Drive that you can open in the Files app, and exports every event and log as JSON or CSV, free. With Pro, iCloud sync keeps the same events on your iPhone and iPad through your own iCloud."
  - title: "Categories, pins, and search"
    description: "Start from 12 ready-made events such as Water plants, Oil change, or Haircut. Give each one an emoji and one of eight colors, group them into categories, pin the ones you check most, sort by what's coming up or drag your own order, and archive what's out of season."
  - title: "Made for iPhone, iPad, and iPhone Duo"
    description: "On iPad, a sidebar, a wider grid, details and history side by side, and keyboard shortcuts for New Event, Search, and each tab. The unfolded iPhone Duo gets the same side-by-side layout. Light and dark mode are both designed, with Dynamic Type and VoiceOver throughout."

how_it_works:
  heading: "From the first tap to a rhythm of its own."
  intro: "Whileback asks for no schedule. You log things when you do them, and the app learns the rest."
  steps:
    - title: "Pick what to track"
      detail: "Choose up to three ready-made events, like Water plants, Change sheets, or Flea treatment, or start with an empty Home and add your own with an emoji and a color."
    - title: "Tap when you do it"
      detail: "One tap on the tile logs it now. If you did it earlier, pick the day and time instead, and add a note."
    - title: "Let it learn"
      detail: "After three logs, the event shows how often you usually do it and when it's next expected. Turn on a reminder if you'd like a heads-up that day."
    - title: "Glance from anywhere"
      detail: "Check Insights for what's coming up, put a widget on your Home Screen, or ask Siri when you last did it."

faq:
  - q: "What does Whileback do?"
    a: "Whileback tracks how long it's been since you last did something. You add the things that come up every few weeks, like watering the plants, a flea treatment, or an oil change, and tap a tile each time you do one. The tile shows the time since, and after a few logs the app shows how often you usually do it and when it's next expected."
  - q: "Is Whileback free?"
    a: "Yes, the download is free, and the free plan has no time limit. It covers up to 3 events, archived ones included, with one-tap logging, the learned rhythm, calendar, charts, Insights, reminders, all the widgets, backup, and export. Whileback Pro adds unlimited events, iCloud sync between your devices, and logging with Siri, paid monthly, yearly, or once. There is no free trial and no account."
  - q: "Is Whileback a habit tracker?"
    a: "No. It has no streaks, goals, scores, or daily targets, and it never counts what you didn't do. It's for things without a fixed date, where you want to know how long it's been. When something runs past its usual time, the tile reads “A little overdue” and waits until you get to it."
  - q: "How does Whileback know how often I do something?"
    a: "From the gaps between your logs. Once an event has three logs, Whileback works out a typical interval, gives recent gaps more weight, and ignores outliers such as a six-month gap you forgot to log. Until then it says “Still learning your rhythm.” You can also set a fixed rhythm yourself for any event."
  - q: "Can I log something I did in the past?"
    a: "Yes. Choose Yesterday, or Custom with any date and time, and add an optional note. The log sheet stays open, so you can enter several past dates in a row. You can edit or delete any log later from the event's History or the Logs tab."
  - q: "How do reminders work?"
    a: "Reminders are off until you turn one on for an event. On that event's expected day, a notification at 10:00 says it's usually about now, with a Log it button that logs it without opening the app. Reminders make no sound, add no badge, and don't repeat after the day passes. Notification permission is asked only when you turn on your first reminder."
  - q: "Which widgets does Whileback have?"
    a: "Seven Home Screen widgets on iPhone and eight on iPad: Timer, Four Timers, Log Grid, Event Grid, Paper Tape, Year Register, Emoji Calendar, and, on iPad only, Year Console. Timer and Four Timers have log buttons, and every widget is free. There are also Lock Screen sizes of Timer, which show one event without a log button."
  - q: "Does Whileback sync between iPhone and iPad?"
    a: "Yes, with Whileback Pro. iCloud sync is off by default; when you turn it on, your events and logs sync through your own private iCloud, which needs an iCloud account on each device. Everything is saved on the device first, so the app keeps working when iCloud is unavailable."
  - q: "Can I back up or export my data?"
    a: "Yes, both free. Whileback saves a backup file to iCloud Drive, in a Whileback folder you can open in the Files app, after changes and when you leave the app; Back up now saves one on demand. You can also export every event and log as a JSON file, or every log as a CSV spreadsheet. The app can't import a backup file."
  - q: "Does Whileback collect any data?"
    a: "No. There's no account, no analytics, no advertising, and no third-party code, and the app makes no network connections of its own. Your events stay on your device, in your own iCloud Drive backup, and in your own private iCloud if you turn on sync. Lagerland Apps can't read any of it."
  - q: "What happens to my events if Pro ends?"
    a: "Nothing is locked, hidden, or deleted. Every event stays and you can keep logging it, and iCloud sync stops. Adding events beyond the free 3 needs Pro again. Restore purchases is on the Whileback Pro screen."
  - q: "Which devices does Whileback run on?"
    a: "iPhone and iPad with iOS or iPadOS 26.5 or later, including the iPhone Duo, folded or open. On iPad you get a sidebar and keyboard shortcuts. There's no Mac, Apple Watch, or Android version."
  - q: "Which languages is Whileback in?"
    a: "English and 32 more, including German, French, Spanish, Italian, Portuguese, Dutch, Japanese, Korean, and Chinese. The app follows your device's language."
  - q: "Is Whileback accessible?"
    a: "Yes. Text follows Dynamic Type up to the accessibility sizes, and tiles turn into single-column rows when it's large. VoiceOver reads each tile as one element with how long it's been and when it's expected, and the charts have audio graphs. Reduce Motion, Increase Contrast, and Reduce Transparency are supported, and status is never shown by color alone."

privacy:
  tracking: false
  account_required: false
  data_collection: "none"
  app_privacy_label: "Whileback collects no data, which is the App Store privacy label “Data Not Collected.” The app does no tracking, includes no advertising or analytics SDKs, and its privacy manifests declare no tracking and no collected data."
  notes:
    - "No account, and the app makes no network connections of its own"
    - "Events and logs are stored on your device, and in your own private iCloud only if you turn on sync"
    - "The automatic backup is a file in your own iCloud Drive that Lagerland Apps can't read"
    - "No analytics, advertising, crash reporting, or third-party SDKs"
    - "Apple handles purchases; reminders are local notifications"
  policy_url: "/apps/whileback/privacy/"

founder:
  entity_type: "Organization"
  name: "Lagerland Apps"
  role: "Independent Apple studio · Finland"
  photo: "/assets/icons/lagerland-mark.png"
  bio: "Whileback is built for the chores that never get a date in the calendar: the sheets, the air filter, the flea treatment. Every choice follows from that. The app learns each thing's rhythm instead of asking for a schedule, it shows time without judging it, and logging takes one tap from wherever you are."
  support_email: "support@lagerland.app"
  response_time: "Support emails are answered personally, usually within a day."
  signals:
    - "No ads, analytics, or third-party SDKs, and no network connections of its own"
    - "Paid for by Whileback Pro, never by ads or data"
    - "Dynamic Type, VoiceOver, audio graphs, and status that never relies on color alone"

support:
  email: "support@lagerland.app"
  url: "/apps/whileback/support/"

release:
  first_release: "2026-12-06"
  last_updated: "2026-12-06"
  version: "1.0"

related_apps: ["soon", "taskful-day", "pawza"]

show_body: true
about_heading: "What Whileback is: a timer that counts up from the last time"
last_updated: 2026-12-06
---

Whileback keeps track of the things that have no date in the calendar. The plants need water every week or so, the sheets every couple of weeks, the dog's flea treatment once a month, and the car's oil change twice a year. Nobody schedules these, so the usual way to remember is a guess. Whileback replaces the guess with a dial.

## One tap, and the dial starts again

Each thing you track is an event with its own tile on Home: a name, an emoji, one of eight colors, and a kitchen-timer dial that shows how long it's been. When you water the plants, tap the tile. The hand winds back to twelve, and Undo stays up for five seconds. If you watered them on Sunday and only remember now, pick Sunday on the log sheet and add a note.

## A rhythm it learns from you

After three logs, Whileback works out how often you usually do each thing and shows it as Usually every 7 days, with the day it's next expected. The dial's arc fills toward that day, Insights lists what's coming up today and tomorrow, and an optional reminder arrives at 10:00 on the expected day. When you're past the usual time, the tile reads “A little overdue” and keeps waiting.

## Log it without opening the app

Widgets put the dials on your Home Screen, and Timer and Four Timers have a log button. A reminder has Log it in the notification. Siri answers “When did I last change the sheets in Whileback?”, and with Whileback Pro it logs by voice too. On iPad, the sidebar, keyboard shortcuts, and side-by-side history make longer lists easy to read.

## How it's paid for

Whileback is a free download with every feature except iCloud sync and logging with Siri, for up to 3 events. Whileback Pro removes the limit and adds both, monthly, yearly, or once with Lifetime. The app needs no account and collects no data; the [privacy policy](/apps/whileback/privacy/) has the details.

[Soon.](/apps/soon/) counts down to the dates ahead, and [Taskful Day](/apps/taskful-day/) plans the day without guilt. Both come from the same studio.
