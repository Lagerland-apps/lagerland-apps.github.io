---
layout: journal
slug: fitting-a-whole-war-on-a-phone-screen
title: "Fitting a whole war on a phone screen: how Sabres & Rails is designed"
date: 2026-12-03
seo:
  title: "Designing a Civil War Strategy Game for iPhone and iPad"
  description: "How Sabres & Rails fits a whole war on a phone: a 25-territory map, month-by-month turns, one touch control per unit, and two players on one screen."
  keywords:
    - strategy game design mobile
    - turn based strategy with real time battles
    - civil war strategy game iphone
    - two player split screen game ipad
    - touch controls strategy game
    - pass and play war game
    - sabres and rails
lede: "A war is long, a phone screen is small, and a game often gets only a few spare minutes. Sabres & Rails had to work with all three. This post walks through the design: a map you can take one move at a time, battles with one control per unit, a way to skip the battles entirely, and a split screen for two."
quick_answer: "Sabres & Rails fits a whole Civil War on an iPhone or iPad by splitting it into two layers and letting you stop after any move. The first layer is a map of the United States in 25 territories, drawn from today's state borders and merged, where the Union and the Confederacy take turns month by month from January of the start year you pick: 1861, 1862, 1863, or 1864. The game saves after every move, so a war can be played in short sittings and picked up exactly where you left it. The second layer opens when armies meet in Arcade mode: a real-time battle on one of five battlefields, where each unit type has its own control. Hold to aim the cannons and let go to fire, drag to march the infantry and tap to fire a volley, and drag to steer the cavalry and tap to slash. Strategy mode skips the battlefield and works out each result on the map, and train robberies and fort assaults can be set to Automatic. Two players can share one device, taking turns on the map and fighting the same battle at once on a split screen."
faq:
  - q: "Can I stop a war halfway and come back later?"
    a: "Yes. Sabres & Rails saves after every move, so you can close it in the middle of a campaign and pick it up exactly where you left off. It plays offline, so a war can carry on across flights and train rides."
  - q: "Do I have to fight the battles in real time?"
    a: "No. Choose Strategy instead of Arcade at setup and the whole war plays on the map, with each battle's result worked out for you. Train robberies and fort assaults can be set to Automatic on their own, too."
  - q: "How do the touch controls work in battle?"
    a: "Tap a soldier, rider, or gun to command its group. Drag to move the cannons up and down, hold to fill the range gauge, and let go to fire. Drag to march the infantry and tap to fire a volley. Drag to steer the cavalry and gallop ahead, then tap to slash with the sabres. The first battle of a game starts with the controls on screen."
  - q: "How do two players share one iPhone or iPad?"
    a: "Set both sides to Player at setup. You take turns on the map, handing the device over when it says so. When your armies meet in Arcade mode, you both fight the same battle at the same time on a split screen, the Union on the left half and the Confederacy on the right, each with your own controls. There is no online play."
  - q: "Is the Sabres & Rails map historically accurate?"
    a: "It is a game's take on the war, not a historical simulation. The 25 territories are drawn from today's state borders and merged into game territories, and each start year follows that January's front line only roughly."
  - q: "How does Sabres & Rails teach new players?"
    a: "With a guided tutorial that is a short game of its own. Your Captain explains each step: moving an army, claiming a territory, fighting a battle, riding the rails, and the gold train. It never touches your saved war, and it is free from start to finish."
mentioned_apps:
  - sabres-and-rails
read_time: "5 min read"
excerpt: "The design of Sabres & Rails: a 25-territory map played month by month and saved after every move, real-time battles with one touch control per unit, Strategy mode and Automatic scenes for players who want to stay at the map table, a split screen for two players, and a tutorial that is a game of its own."
last_updated: 2026-12-03
---

[Sabres & Rails](/apps/sabres-and-rails/) started from one idea: when two armies meet on the map, you should be on the field with them, aiming the guns and timing the charge, and the map should live with whatever you managed there. Making that work on an iPhone meant solving a handful of problems at once. The table sums them up, and the sections below go through each.

## The problems, and what the game does about them

| The problem | What Sabres & Rails does |
|---|---|
| A war is long, and most sessions are short | Turns run month by month, one side at a time, and the game saves after every move |
| A continent is big, and the screen is small | 25 territories you can pinch to zoom and drag around, in landscape |
| Battles need precise control under a thumb | Each unit type gets its own control: hold and release, drag and tap |
| Not everyone wants action | Strategy mode plays the war on the map; trains and forts can be set to Automatic |
| Two people, one device | Turns on the map, then both players in the same battle on a split screen |
| War games can be hard to learn | A guided tutorial that is a short game of its own, and on-screen controls in your first battle |

## A war you can put down after any move

Every war starts in January of the year you pick, 1861, 1862, 1863, or 1864, with each side holding roughly what it held then. The Union and the Confederacy take turns month by month until one side has won. On your turn you move armies, claim neutral ground, attack the enemy, ride the railway, and spend the gold your trains bring in on new armies.

What makes a long war fit a phone is the save. The game saves after every move, so you can stop mid-campaign and pick it up exactly where you left off, and it plays offline, so a war can carry on across commutes and flights. The start years help too: starting in 1863 drops you into a later war with a different front line, without playing the first two years to get there.

The map is a game's take on the country. Its 25 territories are drawn from today's state borders and merged into game territories, and each start year follows that January's front line only roughly. [Why railroads mattered in the Civil War](/journal/why-railroads-mattered-in-the-civil-war/) covers the history behind the map's rail lines.

## One control per unit on the battlefield

In Arcade mode, armies that meet open a battle on that territory's battlefield. There are five: a river crossing, a bayou, a mountain pass, a prairie gully, and farmland. Each has its own ground. Water and drops swallow soldiers, mud and marsh slow them down, and your own guns can bring down the bridge you meant to cross.

Every side fields cannons, infantry, and cavalry, and each gets its own control:

- **Cannons.** Drag to move them up and down, hold a finger to fill the range gauge, and let go to fire. They have nine shots, and a ball can break a bridge.
- **Infantry.** Drag to march, tap to fire a volley.
- **Cavalry.** Drag to steer and gallop ahead, tap to slash with the sabres.

Tap a soldier, rider, or gun to take command of its group. A battle ends when one side has nothing left on the field or a commander calls the retreat, and the result goes back to the map. The first battle of every game starts with the controls on screen, so nobody has to remember them from a manual.

## Staying at the map table

Not everyone wants to fight in real time, and some people can't. Strategy mode plays the whole war on the map, with each battle's result worked out for you. Robbing an enemy gold train and storming a fort are action scenes of their own in Arcade mode, running along the roofs of a train against the clock or fighting across a fort's ramparts to its flag, and both can be set to Automatic at setup.

Strategy mode also matters for accessibility. VoiceOver reads the map, every territory and army, the menus, and the battle controls, but the real-time battlefield can't be played with it, so Strategy mode is how a VoiceOver user plays the whole war. Text grows with Dynamic Type, Reduce Motion is respected, and haptics and screen shake can be turned off in Settings.

## Two players, one screen

Hand a friend the other side. You take turns on the map and pass the device over when it says so. When your armies meet in Arcade mode, you both fight the same battle at the same time: the Union on the left half of the screen, the Confederacy on the right, each with your own controls. There is no online play. The game is built for two people sitting side by side.

Against the computer, you pick its rank: Corporal, Sergeant, or Captain. The rank sets how hard it plays on the map and how quickly its troops react in battle. Make both sides Computer and you can watch it play itself.

## Learning by playing

The guided tutorial is a short game of its own. Your Captain explains each step as it comes up: moving an army, claiming a territory, fighting a battle, riding the rails, and the gold train. It never touches your saved war, and it is free from start to finish.

The free part of the game follows the same thinking. Every war is free for its first three months of game time, in any start year and either mode, against the computer or a friend. When April of the start year comes, the war saves and waits, and one purchase, The Whole War, lets it march on to its end, along with every war after it.

## Where to go next

If you are comparing it with other map games, [Sabres & Rails vs RISK: Global Domination](/alternatives/risk-global-domination/) and [Sabres & Rails vs The Battle of Polytopia](/alternatives/polytopia/) go through the differences. For a wider look at the genre, see [offline turn-based strategy games for iPhone without ads](/journal/offline-strategy-games-iphone-no-ads/).
