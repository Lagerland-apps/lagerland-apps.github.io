---
lang: fr
layout: journal
slug: fitting-a-whole-war-on-a-phone-screen
ref: /journal/fitting-a-whole-war-on-a-phone-screen/
permalink: /fr/journal/fitting-a-whole-war-on-a-phone-screen/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Faire tenir toute une guerre sur un écran de téléphone : la conception de Sabres & Rails"
seo:
  title: "Concevoir un jeu de stratégie pour iPhone : Sabres & Rails"
  description: "Comment Sabres & Rails fait tenir une guerre sur un téléphone : 25 territoires, des tours mensuels, une commande par unité et deux joueurs sur un écran."
  keywords:
    - "conception jeu de stratégie mobile"
    - "jeu de stratégie tour par tour avec batailles en temps réel"
    - "jeu de stratégie guerre de sécession ipad"
    - "jeu à deux en écran partagé ipad"
    - "commandes tactiles jeu de stratégie"
    - "jeu de guerre à deux sur un seul appareil"
    - "sabres and rails"
lede: "Une guerre est longue, un écran de téléphone est petit, et on ne consacre souvent à un jeu que quelques minutes libres. Sabres & Rails devait composer avec les trois. Cet article en parcourt la conception : une carte qui se joue un déplacement à la fois, des batailles avec une commande par unité, un moyen de passer entièrement les batailles et un écran partagé pour deux."
quick_answer: "Sabres & Rails fait tenir toute la guerre de Sécession sur un iPhone ou un iPad en la séparant en deux plans et en vous laissant vous arrêter après n’importe quel déplacement. Le premier plan est une carte des États-Unis en 25 territoires, tracés à partir des frontières actuelles des États puis regroupés, où l’Union et la Confédération jouent à tour de rôle, mois après mois, à partir de janvier de l’année de départ choisie : 1861, 1862, 1863 ou 1864. Le jeu enregistre la partie après chaque déplacement : une guerre peut donc se jouer par courtes sessions et reprendre exactement là où vous l’avez laissée. Le second plan s’ouvre quand des armées se rencontrent en mode Arcade : une bataille en temps réel sur l’un des cinq champs de bataille, où chaque type d’unité a sa propre commande. Maintenez le doigt appuyé pour viser avec les canons et relâchez pour tirer, faites glisser pour faire avancer l’infanterie et touchez pour tirer une salve, faites glisser pour diriger la cavalerie et touchez pour sabrer. Le mode Stratégie passe le champ de bataille et calcule chaque résultat sur la carte, et les attaques de train et les assauts de fort peuvent être réglés sur « Automatique ». Deux joueurs peuvent partager un appareil : ils jouent à tour de rôle sur la carte et livrent la même bataille en même temps sur un écran partagé."
excerpt: "La conception de Sabres & Rails : une carte de 25 territoires jouée mois après mois et enregistrée après chaque déplacement, des batailles en temps réel avec une commande tactile par unité, le mode Stratégie et les scènes en « Automatique » pour qui veut rester à la table des cartes, un écran partagé pour deux joueurs et un tutoriel qui est une partie à part entière."
faq:
  - q: "Puis-je interrompre une guerre en cours et la reprendre plus tard ?"
    a: "Oui. Sabres & Rails enregistre la partie après chaque déplacement : vous pouvez fermer le jeu en pleine campagne et reprendre exactement là où vous en étiez. Il fonctionne hors ligne, si bien qu’une guerre peut se poursuivre en avion ou en train."
  - q: "Faut-il livrer les batailles en temps réel ?"
    a: "Non. Choisissez Stratégie au lieu d’Arcade à la mise en place, et toute la guerre se joue sur la carte, avec le résultat de chaque bataille calculé pour vous. Les attaques de train et les assauts de fort peuvent aussi être réglés sur « Automatique », séparément."
  - q: "Comment fonctionnent les commandes tactiles en bataille ?"
    a: "Touchez un soldat, un cavalier ou un canon pour commander son groupe. Faites glisser pour déplacer les canons vers le haut ou le bas, maintenez le doigt appuyé pour remplir la jauge de portée et relâchez pour tirer. Faites glisser pour faire avancer l’infanterie et touchez pour tirer une salve. Faites glisser pour diriger la cavalerie et la lancer au galop, puis touchez pour sabrer. Lors de la première bataille d’une partie, les commandes s’affichent à l’écran."
  - q: "Comment deux joueurs partagent-ils un iPhone ou un iPad ?"
    a: "Réglez les deux camps sur « Humain » à la mise en place. Vous jouez à tour de rôle sur la carte et vous passez l’appareil quand le jeu vous le demande. Quand vos armées se rencontrent en mode Arcade, vous livrez tous les deux la même bataille au même moment sur un écran partagé, l’Union sur la moitié gauche et la Confédération sur la moitié droite, chacun avec ses propres commandes. Le jeu n’a pas de mode en ligne."
  - q: "La carte de Sabres & Rails est-elle historiquement exacte ?"
    a: "C’est une transposition de la guerre en jeu, pas une simulation historique. Les 25 territoires reprennent les frontières actuelles des États, regroupées en territoires de jeu, et chaque année de départ ne suit que de façon approximative la ligne de front de son mois de janvier."
  - q: "Comment Sabres & Rails apprend-il le jeu aux nouveaux joueurs ?"
    a: "Avec un tutoriel guidé qui est une courte partie à part. Votre capitaine explique chaque étape : déplacer une armée, occuper un territoire, livrer une bataille, prendre le train et le train de l’or. Le tutoriel ne touche jamais à votre guerre enregistrée, et il est gratuit de bout en bout."
mentioned_apps:
  - sabres-and-rails
read_time: "6 min de lecture"
---

[Sabres & Rails](/fr/apps/sabres-and-rails/) est parti d’une idée : quand deux armées se rencontrent sur la carte, vous devez être sur le terrain avec elles, à pointer les canons et à choisir le moment de la charge, et la carte doit garder la trace de ce que vous y avez obtenu. Faire fonctionner cela sur un iPhone imposait de résoudre plusieurs problèmes à la fois. Le tableau les résume, et les sections suivantes les reprennent un par un.

## Les problèmes, et ce que fait le jeu

| Le problème | Ce que fait Sabres & Rails |
|---|---|
| Une guerre est longue, et la plupart des sessions sont courtes | Les tours avancent mois après mois, un camp à la fois, et le jeu enregistre la partie après chaque déplacement |
| Un continent est grand, et l’écran est petit | 25 territoires que vous pouvez agrandir en pinçant et parcourir en faisant glisser, en paysage |
| Les batailles demandent un contrôle précis sous le pouce | Chaque type d’unité a sa propre commande : maintenir et relâcher, faire glisser et toucher |
| Tout le monde ne veut pas d’action | Le mode Stratégie joue la guerre sur la carte ; trains et forts peuvent être réglés sur « Automatique » |
| Deux personnes, un appareil | Des tours sur la carte, puis les deux joueurs dans la même bataille sur un écran partagé |
| Les jeux de guerre peuvent être difficiles à apprendre | Un tutoriel guidé qui est une courte partie à part, et les commandes affichées à l’écran lors de votre première bataille |

## Une guerre que vous pouvez poser après n’importe quel déplacement

Chaque guerre commence en janvier de l’année que vous choisissez, 1861, 1862, 1863 ou 1864, et chaque camp tient à peu près ce qu’il tenait à cette date. L’Union et la Confédération jouent à tour de rôle, mois après mois, jusqu’à ce qu’un camp l’emporte. À votre tour, vous déplacez vos armées, occupez le terrain neutre, attaquez l’ennemi, prenez le train et dépensez en nouvelles armées l’or que rapportent vos trains.

Ce qui fait tenir une longue guerre sur un téléphone, c’est l’enregistrement. Le jeu enregistre la partie après chaque déplacement : vous pouvez vous arrêter en pleine campagne et reprendre exactement là où vous en étiez, et il fonctionne hors ligne, si bien qu’une guerre peut se poursuivre au fil des trajets et des vols. Les années de départ aident aussi : commencer en 1863 vous place dans une guerre plus avancée, avec une autre ligne de front, sans jouer les deux premières années pour y arriver.

La carte est une transposition du pays en jeu. Ses 25 territoires reprennent les frontières actuelles des États, regroupées en territoires de jeu, et chaque année de départ ne suit que de façon approximative la ligne de front de son mois de janvier. [Le rôle des chemins de fer dans la guerre de Sécession](/fr/journal/why-railroads-mattered-in-the-civil-war/) raconte l’histoire derrière les voies ferrées de la carte.

## Une commande par unité sur le champ de bataille

En mode Arcade, les armées qui se rencontrent ouvrent une bataille sur le champ de bataille de ce territoire. Il y en a cinq : un passage de rivière, un bayou, un col de montagne, un ravin de la prairie, et des champs et des fermes. Chacun a son propre terrain. L’eau et les chutes engloutissent les soldats, la boue et le marais les ralentissent, et vos propres canons peuvent abattre le pont que vous comptiez franchir.

Chaque camp aligne des canons, de l’infanterie et de la cavalerie, et chacun a sa propre commande :

- Les canons. Faites glisser pour les déplacer vers le haut ou le bas, maintenez le doigt appuyé pour remplir la jauge de portée et relâchez pour tirer. Ils disposent de neuf tirs, et un boulet peut détruire un pont.
- L’infanterie. Faites glisser pour la faire avancer, touchez pour tirer une salve.
- La cavalerie. Faites glisser pour la diriger et la lancer au galop, touchez pour sabrer.

Touchez un soldat, un cavalier ou un canon pour prendre le commandement de son groupe. Une bataille se termine quand un camp n’a plus personne sur le champ de bataille ou qu’un commandant ordonne la retraite, et le résultat revient sur la carte. La première bataille de chaque partie commence avec les commandes affichées à l’écran : personne n’a à les retenir d’après un manuel.

## Rester à la table des cartes

Tout le monde ne veut pas se battre en temps réel, et certains ne le peuvent pas. Le mode Stratégie joue toute la guerre sur la carte, avec le résultat de chaque bataille calculé pour vous. Dévaliser un train de l’or ennemi et prendre un fort d’assaut sont des scènes d’action à part en mode Arcade, où l’on court sur les toits d’un train contre la montre ou se fraie un chemin sur les remparts d’un fort jusqu’à son drapeau, et les deux peuvent être réglées sur « Automatique » à la mise en place.

Le mode Stratégie compte aussi pour l’accessibilité. VoiceOver lit la carte, chaque territoire et chaque armée, les menus et les commandes de bataille, mais le champ de bataille en temps réel ne se joue pas avec lui : le mode Stratégie est donc la façon dont une personne qui utilise VoiceOver joue toute la guerre. Le texte suit la taille de police de l’appareil (Dynamic Type), « Réduire les animations » est respecté, et les vibrations comme les secousses de l’écran se désactivent dans les Réglages.

## Deux joueurs, un écran

Confiez l’autre camp à un ami. Vous jouez à tour de rôle sur la carte et vous passez l’appareil quand le jeu vous le demande. Quand vos armées se rencontrent en mode Arcade, vous livrez tous les deux la même bataille au même moment : l’Union sur la moitié gauche de l’écran, la Confédération sur la moitié droite, chacun avec ses propres commandes. Le jeu n’a pas de mode en ligne : il est fait pour deux personnes assises côte à côte.

Contre l’ordinateur, vous choisissez son grade : Caporal, Sergent ou Capitaine. Le grade règle la force de son jeu sur la carte et la vitesse de réaction de ses troupes en bataille. Réglez les deux camps sur « Ordinateur », et vous pouvez le regarder jouer contre lui-même.

## Apprendre en jouant

Le tutoriel guidé est une courte partie à part. Votre capitaine explique chaque étape au moment où elle se présente : déplacer une armée, occuper un territoire, livrer une bataille, prendre le train et le train de l’or. Le tutoriel ne touche jamais à votre guerre enregistrée, et il est gratuit de bout en bout.

La partie gratuite du jeu suit la même logique. Chaque guerre est gratuite pendant les trois premiers mois du calendrier du jeu, quelle que soit l’année de départ et dans les deux modes, contre l’ordinateur ou contre un ami. Quand arrive avril de l’année de départ, la guerre est enregistrée et vous attend, et un seul achat, « Toute la guerre », lui permet d’aller jusqu’à son terme, comme à toutes les guerres suivantes.

## Pour aller plus loin

Si vous le comparez à d’autres jeux sur carte, [Sabres & Rails ou RISK : Global Domination](/fr/alternatives/risk-global-domination/) et [Sabres & Rails ou The Battle of Polytopia](/fr/alternatives/polytopia/) passent les différences en revue. Pour un tour plus large du genre, voyez [les jeux de stratégie au tour par tour hors ligne sur iPhone, sans publicité](/fr/journal/offline-strategy-games-iphone-no-ads/).
