---
layout: app
slug: doesitfit
name: "Does It Fit?"
tagline: "Save the size of any space or thing at home, then check in the store whether a product fits."

# ── UNLISTED: PRE-LAUNCH ──────────────────────────────────────────────────────
# Does It Fit? is not released yet. `status` is deliberately NOT "live": every
# listing on this site filters on `where: "status", "live"` (home, /apps/,
# llms.txt, llms-full.txt, ai-index.json, ai-sitemap.xml, footer,
# you-might-like, /lagerland-apps/, the /for/ hubs, the language hubs), so this
# page exists at its URL and appears nowhere else. `sitemap: false` keeps it
# out of sitemap.xml and `noindex: true` keeps it out of search results.
#
# The URLs are needed before release: the app's Settings and App Store
# Connect's Privacy Policy URL point to /apps/doesitfit/privacy/, its Support
# URL is /apps/doesitfit/support/, and App Review opens them.
#
# Facts: ~/Downloads/doesitfit/APP_BLUEPRINT.md (§1 to §8, §10). Most §10 claims
# are still "needs device test" (owner decision 2026-11-28: write them now, the
# pages stay unlisted, and re-check §10 before launch; ISSUES.md I-0479).
# House rules from §8 for every language: camera sizes are always "estimates",
# never a precision figure; Snap & Measure and Measure on Photo are iPhone Pro
# (LiDAR) only and for Things only; no OCR or label scanning; no sync or
# sharing; Fit Check doesn't try turning a product. "Does It Fit?", Eagly and
# Pro are never translated. Store name: "Does It Fit? Measure".
# Prices stay out of the prose until the three Pro products are approved (a
# token for a product the catalog doesn't list would print literally); the
# plan cards below hide themselves until then.
# Screenshots: the 8 captioned App Store slides (2026-11-28), 990 px WebP, light
# mode; per-language sets for de fr es it pt nl ja ko id es-mx pt-br.
#
# ON LAUNCH: follow ~/Downloads/githubcode/DOESITFIT-LAUNCH.md (outside the repo).
status: upcoming
sitemap: false
noindex: true
# Pre-launch only: MASTER.md marks iPhone as pending (⏳); the catalog lists live platforms only.
# Ignored once the catalog has it (_includes/app-facts.html). Delete on launch.
prelaunch_platforms: ["iOS"]
# ──────────────────────────────────────────────────────────────────────────────

quick_answer: "Does It Fit? is a measuring app for iPhone that answers one question in the store: will this fit at home? You save the size of a space once, such as a TV niche, a mirror wall, or the gap for the washer, with its maximum width, height, and depth, an optional minimum, and safety margins. You can also save things you own, like a shelf board or a lamp shade. When you find a product, you type its size, and the app stamps Fits, Tight Fit, or Does Not Fit and shows how much each side is over or under. For a thing, it tells you whether a replacement is the same size. You can type sizes or measure them with the iPhone camera, and every camera reading is an estimate you can correct before saving. Store Mode lists your favorite spaces first and has large number fields. The app works offline, needs no account, and collects no data. It's free for 3 spaces, 3 things, and 10 fit checks; Pro removes the limits, monthly, yearly, or with a one-time Lifetime Unlock."
category: utilities

app_store_url: "https://apps.apple.com/app/id6835022404"

price:
  model: freemium
price_tier: "Pro"
price_override: "Free to start · Pro removes the limits"

pricing_note: "Every feature is in the free version. Pro lifts the limits on spaces, things, fit checks, and saved products. Monthly and Yearly renew until you cancel in Settings; Lifetime Unlock is paid once."

plans_footnote: "Prices in USD; the App Store shows your local price at checkout. There is no free trial, because the free version has no time limit: you can use every feature, the camera measures included, before you decide. Pro is not shared through Family Sharing. Monthly and Yearly renew automatically until you cancel them in Settings. Lifetime Unlock is a one-time purchase and never renews. Restore Purchases is in the app's Settings."

plans:
  - name: "Free"
    price: "{P_ZERO}"
    summary: "Every feature, with no time limit and no account."
    features:
      - "3 spaces and 3 things"
      - "10 fit checks and 5 saved products"
      - "Measure with the camera, a card, or by hand"
      - "Minimum sizes, safety margins, and Fit Policy"
      - "Store Mode, favorites, and Siri"
      - "Works offline, collects no data"
  - name: "Pro · Monthly"
    price: "{P_MONTHLY}/mo"
    kind: monthly
    summary: "No limits, billed monthly."
    features:
      - "Unlimited spaces and things"
      - "Unlimited fit checks and replacement checks"
      - "Unlimited saved products"
      - "Cancel anytime in Settings"
  - name: "Pro · Yearly"
    price: "{P_YEARLY}/yr"
    kind: yearly
    summary: "The same Pro, billed once a year."
    features:
      - "Everything in Pro · Monthly"
      - "One payment a year"
      - "Cancel anytime in Settings"
  - name: "Lifetime Unlock"
    price: "{P_LIFETIME} once"
    kind: lifetime
    highlight: true
    highlight_label: "Pay once"
    summary: "Pro for good, with one payment."
    features:
      - "Everything in Pro"
      - "One-time purchase, never renews"
      - "Restore it on a new iPhone from Settings"

icon: "/assets/icons/doesitfit.png"
og_image: "/assets/og/doesitfit.png"

seo:
  title: "Does It Fit?: Check If Furniture Fits Before You Buy"
  description: "Save the size of any space at home, then type a product's size in the store and get Fits, Tight Fit, or Does Not Fit, side by side. Offline iPhone app."
  keywords:
    - "will it fit app"
    - "check if furniture fits"
    - "measure space app iphone"
    - "furniture size checker"
    - "save room measurements iphone"
    - "measure with iphone camera"
    - "does it fit app"

hero:
  pre_headline: "Measuring app for iPhone"
  headline: "Measure it once. Know in the store if it fits."
  secondary: "Save the size of the spaces and things at home. In the shop, type the product's size and get a straight answer."
  subheadline: "Does It Fit? keeps the TV niche, the mirror wall, and the washer gap on your phone, with their limits and safety margins. Type a product's width, height, and depth, and the app stamps Fits, Tight Fit, or Does Not Fit, with how much each side is over or under."
  cta_label: "Save your first space free"
  cta_subline: "Free for 3 spaces, 3 things, and 10 fit checks · works offline · no account · no data collected"
  alt: "Does It Fit? app icon: Eagly, a cartoon eagle, peeking over a ruler on a blue blueprint grid"

screenshots:
  - src: "/assets/screenshots/doesitfit/1.webp"
    alt: "Fit Check in Does It Fit?: a 55-inch TV checked against a saved TV niche and stamped Fits, with the margin on each side"
  - src: "/assets/screenshots/doesitfit/2.webp"
    alt: "A product stamped Does Not Fit: the inspection report shows which sides fit and by how much the depth is too large"
  - src: "/assets/screenshots/doesitfit/3.webp"
    alt: "The Spaces list in Does It Fit?: a TV niche, a hallway mirror wall, and a washer nook, each with its width, height, and depth"
  - src: "/assets/screenshots/doesitfit/4.webp"
    alt: "Store Mode in Does It Fit?: choose a saved space, type the size from the product's tag, and tap Check"
  - src: "/assets/screenshots/doesitfit/5.webp"
    alt: "Find a Replacement: a new sofa compared with the one you have, stamped Close Match, with the difference on each side"
  - src: "/assets/screenshots/doesitfit/6.webp"
    alt: "Snap & Measure on an iPhone with LiDAR: a moving box measured with the camera, its sizes given as estimates"
  - src: "/assets/screenshots/doesitfit/7.webp"
    alt: "The Things list in Does It Fit?: a sofa, a bookshelf, a washing machine, and a moving box, each with its size"
  - src: "/assets/screenshots/doesitfit/8.webp"
    alt: "An illustrated home plan with a fit stamp on each space: Does It Fit? keeps your sizes on your iPhone, needs no account, works offline, and doesn't track you"

who_for:
  - "You're shopping for a mirror, a TV, a rug, a shelf, or an appliance and keep asking yourself whether it will fit"
  - "You live in a small apartment, where every inch of wall, hallway, and counter counts"
  - "You need a new shelf board, lamp shade, or storage bin that's the same size as the old one"
  - "You shop together and want the sizes on your phone in the store, not on a scrap of paper at home"
  - "You want the answer to leave room for the baseboard, the door swing, or air around the dryer"

who_not_for:
  - "You need exact measurements. Camera readings are estimates, so check a tight fit with a tape measure"
  - "You want sizes read off a product label or a web link. You type product sizes by hand"
  - "You want your spaces on an iPad or a second phone, or shared with someone. Your data stays on one iPhone"
  - "You want a room scan or a floor plan. The camera measures one line or one box at a time"
  - "You want to know whether a sofa fits if you turn it. Fit Check compares each side with the same side of the space"

value_points:
  - title: "A straight answer, side by side"
    description: "Type a product's width, height, and depth, and the inspection report lines each one up against your space: too large by 1.5 inches, a tight fit with half an inch to spare, or fine. The stamp on top says Fits, Tight Fit, or Does Not Fit, and it reads without color too, as solid, dashed, or hatched."
  - title: "Limits that match real life"
    description: "A space has a maximum size, and it can have a minimum, so a mirror that's too small for the wall gets flagged as well. Safety margins keep room for the baseboard or air around an appliance, and the Fit Policy sets how early a Tight Fit warning appears."
  - title: "Built for the store aisle"
    description: "Store Mode opens with your favorites first. Pick a space, type the product's size into extra-large fields while you stand next to it, and get one big stamp with the breakdown. Save the result to compare it with the next one."
  - title: "Replacements in the right size"
    description: "Save the things you own, like a shelf board, a lamp shade, or a bin. When it needs replacing, type the new one's size: Same Size, Close Match, or Different Size, side by side. It even notices when a 30 × 80 board is an 80 × 30 one turned around."

features:
  - title: "Spaces"
    description: "Save a spot with its maximum width, height, and depth, a category (mirror, furniture, appliance, shelf, TV, rug, storage, wall decor, or your own), a room, a photo, and notes such as “socket on the left”. Search and filter by room and category once you have several."
  - title: "Fit Check and the inspection log"
    description: "Check a product against a space and see every side's margin. A side the space limits but you left empty makes the answer Incomplete, never a false yes. Save the products you're considering in the space's inspection log; when you change the space, every saved product is checked again."
  - title: "Store Mode"
    description: "A screen for the shop: favorites at the top, large number fields, a bar above the keyboard to step between sides, and one result stamp. Pick a thing instead of a space and it compares a replacement."
  - title: "Things and Replacement Match"
    description: "Save objects you own with their size, tags, a photo, and notes. Find a Replacement tells you whether a new one is the same size, slightly bigger or smaller, or a different size, side by side. Check Against a Space shows whether a thing you own fits one of your spaces, converting between inches and centimeters."
  - title: "Measure with the camera, on any iPhone"
    description: "No tape measure? Measure one side by placing two points with the camera, or measure width, height, and depth in one go with Measure as Box, without LiDAR. Every reading comes with a High, Medium, or Low confidence rating, and you can correct the number before you save it."
  - title: "Snap & Measure on iPhone Pro"
    description: "On iPhone Pro models with LiDAR, take one photo of a box-shaped thing standing on a floor or table and get its width, height, and depth as an estimate. The photo is saved with the thing, so you can measure a missed edge on it later, even offline in the store."
  - title: "Measure with a Card"
    description: "Lay a bank card or an A4 sheet flat on the side you want to measure, take a photo or pick one from your library, and draw the line. It works on every iPhone, one flat side at a time, and the result is an estimate."
  - title: "See It in My Room"
    description: "From a fit check result or a thing, stand a see-through box of the product's size in your room through the camera, then walk around it. It shows the sizes you typed, so you get a feel for how big it really is."

how_it_works:
  heading: "From the wall at home to the shelf in the store."
  intro: "You measure a space once. After that, every product you're curious about takes a few seconds to check."
  steps:
    - title: "Save a space"
      detail: "Name it, pick a category and a room, and enter its maximum width, height, and depth. Add a minimum, safety margins, a photo, or notes if you need them."
    - title: "Measure or type the sizes"
      detail: "Type the sizes from your tape measure, or measure with the iPhone camera, Measure as Box, or a card in a photo, and correct any reading before you save it."
    - title: "Check the product"
      detail: "In the store, open Store Mode or the space, type the product's width, height, and depth from its tag, and read the stamp: Fits, Tight Fit, or Does Not Fit, side by side."
    - title: "Keep the ones you like"
      detail: "Save the products you're considering to the space's inspection log and compare them later, or favorite the space so it's first in line next time."

faq:
  - q: "What does Does It Fit? do?"
    a: "Does It Fit? saves the size of the spaces in your home, like a TV niche, a mirror wall, or the gap for the washer, and of things you own, like a shelf board or a lamp shade. When you find a product, you type its width, height, and depth, and the app tells you whether it Fits, is a Tight Fit, or Does Not Fit, with how much each side is over or under. For a thing, it tells you whether a replacement is the same size."
  - q: "Is Does It Fit? free?"
    a: "Yes, the download is free, and every feature is in the free version with no time limit: 3 spaces, 3 things, 10 fit checks, and 5 saved products. Pro makes all of them unlimited. You can pay for Pro monthly or yearly, or once with Lifetime Unlock. There is no free trial and no account."
  - q: "How accurate are the camera measurements?"
    a: "They're estimates, good for a quick check, and the app says so. Every camera reading shows a High, Medium, or Low confidence rating with what lowered it, such as dim light or a shiny surface, and you can correct the number before saving it. For a tight fit, check with a tape measure."
  - q: "Do I need an iPhone with LiDAR?"
    a: "No. Measuring a line with the camera, Measure as Box, and Measure with a Card work on every iPhone that runs the app. Only Snap & Measure, which sizes a box-shaped thing from one photo, and measuring later on that photo need an iPhone Pro with LiDAR."
  - q: "What do Fits, Tight Fit, and Does Not Fit mean?"
    a: "Fits means every side is within the space's limits with room to spare. Tight Fit means a side is within the limit but close to it; the Fit Policy (Exact, Relaxed, or Strict) sets how close. Does Not Fit means at least one side is too large, or too small if the space has a minimum. Safety margins are taken off the maximum before comparing. If you leave out a side the space limits, the answer is Incomplete."
  - q: "Can it read the size from a product label or a website?"
    a: "No. You type the product's sizes yourself, which takes a few seconds in Store Mode's large fields. The app doesn't scan labels or read links."
  - q: "Does Does It Fit? work offline?"
    a: "Yes. Everything works without a connection, including the camera measures and Store Mode, so a store with no signal is fine. Only buying and restoring Pro go through the App Store."
  - q: "Does Does It Fit? collect any data?"
    a: "No. The app has no account, no analytics, no advertising, and no third-party code, and it never contacts a server. Your spaces, things, photos, and measurements stay on your iPhone. The camera is used only for measuring and the photos you take, and those photos are never added to your photo library."
  - q: "Can I move my spaces to a new iPhone?"
    a: "Your data isn't synced through iCloud. It moves to a new iPhone with an iPhone backup or when you transfer from your old phone. Pro comes back with Restore Purchases in Settings."
  - q: "How do I restore Pro?"
    a: "Open Settings from the gear on Home and tap Restore Purchases. The app tells you whether a purchase was found for your Apple Account. Subscribers can change or cancel the plan there under Manage Subscription."
  - q: "Which devices does Does It Fit? run on?"
    a: "iPhone with iOS 18 or later. The camera measures need a phone that supports ARKit, which every iPhone that runs iOS 18 does. There is no iPad, Mac, Apple Watch, or Android version."
  - q: "Does it work in inches and centimeters?"
    a: "Yes. A new install starts in inches in the United States and in centimeters in most other countries, and you can switch in Settings. Each space and thing keeps the unit it was saved in, and Check Against a Space converts between the two."
  - q: "Which languages is Does It Fit? in?"
    a: "English and 18 more languages, including German, French, Spanish, Italian, Portuguese, Dutch, Japanese, Korean, Swedish, Thai, Indonesian, and Vietnamese. It follows your iPhone's language."
  - q: "Who is Eagly?"
    a: "Eagly is the app's eagle. He shows you around on first launch, coaches you while you measure with the camera (hold still, more light, a bit closer), and reacts to your results."
  - q: "Is Does It Fit? accessible?"
    a: "Text grows with Dynamic Type, and layouts rearrange at the largest sizes. Results read without color, as solid, dashed, or hatched. Every animation has a Reduce Motion version. VoiceOver reads the cards, rows, size fields, and results, including Eagly's notes."

privacy:
  tracking: false
  account_required: false
  data_collection: "none"
  app_privacy_label: "Does It Fit? collects no data, which is the App Store privacy label “Data Not Collected.” The app does no tracking, includes no advertising or analytics SDKs, and its privacy manifest declares no tracking and no collected data."
  notes:
    - "No account, and the app makes no network connections of its own"
    - "Spaces, things, photos, and measurements are stored only on your iPhone, with complete file protection"
    - "The camera measures on the device; photos you take stay with that space or thing and are never added to your photo library"
    - "No analytics, advertising, or third-party SDKs"
    - "Apple handles the purchases; Settings has Delete All Data"
  policy_url: "/apps/doesitfit/privacy/"

founder:
  entity_type: "Organization"
  name: "Lagerland Apps"
  role: "Independent Apple studio · Finland"
  photo: "/assets/icons/lagerland-mark.png"
  bio: "Does It Fit? is built for one moment: you find the right mirror in a shop, and nobody wrote down the size of the wall at home. Every choice follows from it. A space is measured once and kept, the answer names each side and how far off it is, the in-store screen works with one hand, and every camera reading admits it is an estimate."
  support_email: "support@lagerland.app"
  response_time: "Support emails are answered personally, usually within a day."
  signals:
    - "No ads, analytics, or third-party SDKs, and no network connections of its own"
    - "Paid for by Pro, never by ads or data"
    - "Dynamic Type, Reduce Motion, and results that read without color"

support:
  email: "support@lagerland.app"
  url: "/apps/doesitfit/support/"

release:
  first_release: "2026-11-28"
  last_updated: "2026-11-28"
  version: "1.0"

related_apps: ["onehander", "mediakit", "allpaid"]

show_body: true
about_heading: "What Does It Fit? is: your home's sizes, in your pocket"
last_updated: 2026-11-28
---

Does It Fit? is a measuring app for iPhone built around two kinds of records. A **space** is somewhere a product has to fit: the niche for the TV, the wall for a mirror, the gap next to the sink. A **thing** is something you already own and may need to replace: a shelf board, a lamp shade, a storage bin.

## Measure once

A space keeps its maximum width, height, and depth, and an optional minimum for when too small is a problem too. Safety margins hold back room for the baseboard, a door that has to swing past, or air around a dryer, and the Fit Policy decides how early a Tight Fit warning appears. Add a photo and a note, like “socket on the left”, and you'll remember the details in the store.

You can type sizes from a tape measure or take them with the camera. Place two points to measure one side, or use Measure as Box to get width, height, and depth in one go on any iPhone. On an iPhone Pro with LiDAR, Snap & Measure sizes a box-shaped thing from one photo. Measure with a Card reads a side from a photo with a bank card or an A4 sheet lying on it. Each reading is an estimate with a confidence rating, and you can fix the number before it's saved. While you measure, Eagly, the app's eagle, tells you when to hold still, add light, or move closer.

## Check anywhere

In the store, open Store Mode, pick the space, and type the size from the product's tag. One stamp gives the answer, Fits, Tight Fit, or Does Not Fit, and the report underneath shows each side, so you know whether a dresser is too wide by half an inch or by a foot. Pick a thing instead, and the same screen tells you whether a replacement is the Same Size, a Close Match, or a Different Size. Save the products you like to the space's inspection log and compare them before you buy. See It in My Room stands a see-through box of the product's size in your room through the camera.

## How it's paid for

Does It Fit? is a free download with every feature included: 3 spaces, 3 things, 10 fit checks, and 5 saved products, with no time limit. Pro makes them unlimited, monthly, yearly, or once with Lifetime Unlock. The app works offline, needs no account, and collects no data; the [privacy policy](/apps/doesitfit/privacy/) has the details.

[OneHander](/apps/onehander/) and [MediaKit](/apps/mediakit/) are other single-purpose iPhone tools from the same studio.
