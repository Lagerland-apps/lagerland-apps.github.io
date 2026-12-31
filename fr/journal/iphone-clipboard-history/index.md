---
lang: fr
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /fr/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "L’iPhone a-t-il un historique du presse-papiers ? Ce qui bloque les apps en arrière-plan et ce qui marche"
seo:
  title: "Historique presse-papier iPhone : pourquoi il manque"
  description: "L’iPhone ne garde qu’une copie à la fois, et iOS interdit aux apps d’enregistrer en arrière-plan. Le réglage Coller depuis d’autres apps et ce qui marche."
  keywords:
    - "historique presse papier iphone"
    - "voir historique presse papier iphone"
    - "où est le presse papier iphone"
    - "comment retrouver ce que j’ai copié sur iphone"
    - "autoriser à coller iphone"
    - "coller depuis d’autres apps iphone"
    - "presse-papiers universel iphone mac"
lede: "Copiez un numéro de téléphone, puis une adresse : le numéro a disparu. L’iPhone n’a pas d’historique du presse-papiers intégré, et si une app de presse-papiers ne peut pas simplement fonctionner en arrière-plan pour en tenir un, c’est à cause de deux règles qu’Apple a écrites exprès. Cet article explique ces deux règles, le réglage qui fait disparaître la demande « Autoriser à coller » et les quatre façons dont une app peut malgré tout recueillir ce que vous copiez."
quick_answer: "Non. Le presse-papiers de l’iPhone ne contient qu’une copie à la fois, et chaque nouvelle copie remplace la précédente ; iOS 26 n’a aucun écran qui liste les copies antérieures. Une app de presse-papiers ne peut pas combler ce manque en surveillant en arrière-plan, pour deux raisons documentées par Apple : une app que vous quittez passe en arrière-plan puis est suspendue, si bien qu’elle ne fonctionne pas au moment où vous copiez, et depuis iOS 14 le système vous prévient quand une app lit ce qu’une autre app a copié sans que vous l’ayez demandé, puis depuis iOS 16 il vous demande d’abord votre accord. Ce qui fonctionne à la place : ouvrez l’app de presse-papiers après avoir copié, et elle enregistre votre dernière copie ; réglez son option Coller depuis d’autres apps sur Autoriser dans Réglages, et iOS cesse de demander. Envoyer un élément par le menu Partager, toucher un bouton de widget ou toucher Enregistrer dans un clavier de presse-papiers enregistre aussi une copie sans passer par l’app. Le Mac fonctionne autrement : depuis macOS 26, Spotlight peut afficher l’historique du presse-papiers, et les apps de presse-papiers pour Mac enregistrent chaque copie en arrière-plan."
excerpt: "Pourquoi l’iPhone ne garde qu’une copie à la fois, les deux règles d’Apple qui empêchent les apps de presse-papiers d’enregistrer en arrière-plan, le réglage Coller depuis d’autres apps et les quatre façons de tenir malgré tout un historique du presse-papiers sur iPhone."
faq:
  - q: "L’iPhone a-t-il un historique du presse-papiers ?"
    a: "Non. Le presse-papiers de l’iPhone ne contient qu’une copie à la fois, et chaque nouvelle copie remplace la précédente. iOS 26 n’a aucune liste intégrée des copies antérieures. Pour garder un historique, il faut une app de presse-papiers, et sur iPhone cette app enregistre une copie quand vous l’ouvrez ou quand vous lui envoyez quelque chose, car iOS ne laisse pas les apps lire le presse-papiers en arrière-plan."
  - q: "Comment retrouver ce que j’ai copié plus tôt sur mon iPhone ?"
    a: "Seule votre dernière copie s’y trouve : touchez un champ de texte et choisissez Coller pour la voir. Tout ce que vous avez copié avant a été remplacé, sauf si une app de presse-papiers l’a enregistré sur le moment. Par la suite, une app de presse-papiers garde chaque copie qu’elle enregistre : ouvrez-la donc après avoir copié quelque chose dont vous aurez besoin plus tard, ou réglez-la pour qu’elle enregistre sans demander."
  - q: "Pourquoi mon iPhone me demande-t-il d’autoriser le collage ?"
    a: "Depuis iOS 16, iOS vous demande votre accord quand une app lit ce qu’une autre app a copié, sauf si c’est vous qui avez lancé le collage, par exemple en touchant Coller ou un bouton de collage du système. Apple l’a ajouté pour que les apps ne puissent pas lire votre presse-papiers en silence. Depuis iOS 14, le système affichait déjà un avertissement dans ce cas."
  - q: "Comment faire disparaître la demande « Autoriser à coller » pour une app ?"
    a: "Ouvrez Réglages, trouvez l’app et réglez Coller depuis d’autres apps sur Autoriser. Les options sont Demander, Refuser et Autoriser. Autoriser laisse cette app lire ce que vous avez copié dans d’autres apps sans vous demander à chaque fois ; Refuser l’en empêche. Ne choisissez Autoriser que pour une app à qui vous confiez ce que vous copiez."
  - q: "Une app de presse-papiers peut-elle enregistrer mes copies en arrière-plan sur iPhone ?"
    a: "Non. Quand vous quittez une app, iOS la fait passer en arrière-plan puis la suspend : elle ne fonctionne donc pas quand vous copiez dans une autre app, et lire la copie d’une autre app sans action de votre part déclenche un avertissement ou une demande. Sur iPhone, une app de presse-papiers enregistre quand vous l’ouvrez, ou quand vous lui transmettez une copie par le menu Partager, un widget ou son clavier. Sur Mac, les apps de presse-papiers peuvent enregistrer chaque copie en arrière-plan."
  - q: "Comment retrouver le presse-papiers de mon iPhone sur mon Mac ?"
    a: "Le presse-papiers universel d’Apple colle votre dernière copie sur un Mac ou un iPad proche connecté au même compte Apple, avec le Wi-Fi, le Bluetooth et Handoff activés et des appareils à moins de 10 mètres l’un de l’autre. Il ne garde la copie que pendant une courte durée et ne transporte qu’un élément. Pour un historique que vous retrouverez plus tard sur un autre appareil, utilisez une app de presse-papiers qui se synchronise, comme Clippet via votre propre iCloud."
mentioned_apps:
  - clippet
read_time: "6 min de lecture"
---

L’iPhone n’a pas d’historique du presse-papiers. Son presse-papiers contient une copie, et la copie suivante la remplace. iOS a été conçu ainsi, et deux de ses règles empêchent aussi une app de presse-papiers de tenir cet historique pour vous en arrière-plan. Voici ce que fait chaque règle, et ce qui fonctionne malgré tout.

## Ce que le presse-papiers de l’iPhone fait, et ce qu’il ne fait pas

| Question | Réponse sur iOS 26 | Source |
|---|---|---|
| Combien de copies le presse-papiers contient-il ? | Une seule. Une nouvelle copie remplace l’ancienne | La [documentation UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} d’Apple (en anglais) |
| Existe-t-il une liste intégrée des copies antérieures ? | Non | |
| Puis-je coller sur mon Mac ce que j’ai copié sur l’iPhone ? | Oui, avec le presse-papiers universel, pendant une courte durée, à moins de 10 mètres | [Assistance Apple](https://support.apple.com/fr-fr/guide/iphone/iph220ea8dca/ios) |
| Une app peut-elle lire ce que j’ai copié dans une autre app ? | Seulement avec un avertissement (iOS 14) ou votre accord (iOS 16), sauf si c’est vous qui lancez le collage | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"}, [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (en anglais) |
| Une app de presse-papiers peut-elle enregistrer des copies quand elle est fermée ? | Non | [Managing your app’s life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en anglais) |
| Le Mac a-t-il un historique du presse-papiers ? | Oui, dans Spotlight depuis macOS 26 ; macOS 27 permet de le garder jusqu’à 7 jours | [Assistance Apple](https://support.apple.com/fr-fr/guide/mac-help/mchl40d5b86b/mac) |

## Première règle : une app que vous quittez cesse de fonctionner

Quand vous passez à une autre app, iOS fait passer la précédente en arrière-plan et, peu après, la suspend. La [documentation d’Apple sur le cycle de vie des apps](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en anglais) demande à une app en arrière-plan d’en faire le moins possible, et de préférence rien. Une app suspendue n’exécute aucun code : elle ne peut donc pas remarquer que vous avez copié quelque chose dans Safari ou dans Mail.

iOS ne laisse les apps continuer à fonctionner en arrière-plan que pour [des usages précis](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (en anglais), comme la lecture audio ou la localisation pour la navigation. Surveiller le presse-papiers n’en fait pas partie. Sur iPhone, aucune app de presse-papiers ne voit donc vos copies quand elle est fermée, quelle que soit sa conception.

## Deuxième règle : lire la copie d’une autre app demande votre accord

Votre presse-papiers contient souvent des données privées : un mot de passe, une adresse, un message que vous alliez envoyer. Apple en a restreint l’accès en deux temps :

- **iOS 14** affiche un avertissement quand une app lit ce qu’une autre app a copié, sauf si vous avez demandé le collage. D’après la [page UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} d’Apple, le système juge que vous l’avez voulu à partir de vos interactions, par exemple un toucher sur une commande fournie par le système ou la combinaison Commande + V.
- **iOS 16** va plus loin : un collage que l’app lance d’elle-même déclenche une alerte qui vous demande d’abord votre accord. La [page UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} d’Apple la décrit, et le bouton de collage du système permet de coller sans cette demande.

Cette alerte est la question « Autoriser à coller » que vous voyez s’afficher. Elle vous protège, et c’est aussi pour cela qu’une app de presse-papiers ne peut pas enregistrer vos copies en silence sur iPhone, sauf si vous l’y autorisez.

## Le réglage qui fait disparaître la demande « Autoriser à coller »

Chaque app qui lit le presse-papiers a son propre réglage : ouvrez Réglages, trouvez l’app et cherchez **Coller depuis d’autres apps**. Les options sont les suivantes :

| Option | Ce qui se passe |
|---|---|
| Demander | iOS demande à chaque fois que l’app lit ce qu’une autre app a copié |
| Refuser | L’app ne peut pas lire les copies des autres apps |
| Autoriser | L’app les lit sans demander |

Pour une app de presse-papiers à laquelle vous faites confiance, Autoriser est le réglage qui rend l’enregistrement presque automatique : ouvrez l’app, et votre dernière copie s’y trouve déjà. N’accordez Autoriser qu’aux apps à qui vous confieriez tout ce que vous copiez.

## Quatre façons de tenir malgré tout un historique du presse-papiers sur iPhone

Chaque méthode ci-dessous fonctionne parce que c’est vous qui ouvrez l’app ou lui transmettez la copie.

1. **Ouvrez l’app après avoir copié.** L’app enregistre ce qui se trouve dans le presse-papiers quand elle passe au premier plan. Avec Coller depuis d’autres apps réglé sur Autoriser, il n’en faut pas plus.
2. **Passez par le menu Partager.** Partagez un lien, une photo ou un fichier depuis n’importe quelle app et choisissez l’app de presse-papiers : elle enregistre l’élément sans que vous ayez à le copier d’abord.
3. **Touchez un bouton de widget.** Un widget de l’écran d’accueil peut ouvrir l’app juste le temps d’enregistrer la dernière copie.
4. **Utilisez un clavier de presse-papiers.** Un clavier personnalisé peut afficher vos éléments enregistrés et les saisir dans n’importe quelle app. La plupart de ces claviers vous demandent d’activer **Autoriser l’accès complet**, qui permet au clavier et à son app de partager des données ; le [guide d’Apple sur l’accès complet des claviers personnalisés](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (en anglais) liste ce que ce réglage permet. Les champs de mot de passe repassent toujours au clavier du système : un clavier personnalisé ne voit donc jamais ce que vous y tapez.

Sur Mac, rien de tout cela n’est nécessaire. macOS laisse une app de presse-papiers fonctionner depuis la barre des menus et enregistrer chaque copie au moment où vous la faites, et depuis macOS 26, Spotlight peut garder de lui-même un court historique. [Comment voir l’historique du presse-papiers sur Mac](/fr/journal/mac-clipboard-history/) traite du côté Mac.

## Comment Clippet fonctionne avec ces règles

[Clippet](/fr/apps/clippet/) est notre app de presse-papiers pour iPhone, iPad et Mac, conçue autour des règles ci-dessus :

- Sur iPhone et iPad, Clippet enregistre votre dernière copie à chaque ouverture. Réglez Coller depuis d’autres apps sur Autoriser, et iOS cesse de demander.
- Le bouton Coller la dernière copie du widget Dernier élément et le bouton Enregistrer du clavier Clippet enregistrent une copie sans ouvrir la bibliothèque, et le menu Partager envoie n’importe quel élément à Clippet depuis n’importe quelle app.
- Sur Mac, il enregistre chaque copie en arrière-plan, même fenêtre fermée, et la synchronisation iCloud amène ces éléments sur votre iPhone et votre iPad via votre propre iCloud.

Il garde textes, liens, images, vidéos, PDF, audio, fichiers et code, chacun avec un aperçu, et la copie de la semaine dernière se retrouve d’une simple recherche. Il ne peut pas enregistrer de copies sur iPhone quand il est fermé, parce qu’aucune app ne le peut.

Si vous hésitez entre plusieurs apps de presse-papiers, nos comparatifs avec [Paste](/fr/alternatives/paste-app/), [Maccy](/fr/alternatives/maccy/), [Pastebot](/fr/alternatives/pastebot/) et [Raycast](/fr/alternatives/raycast/) disent dans quel cas chacune est le meilleur choix. Et avant de laisser une app garder tout ce que vous copiez, lisez [ce qu’un gestionnaire de presse-papiers fait de vos mots de passe et de vos numéros de carte](/fr/journal/clipboard-manager-passwords-privacy/).
