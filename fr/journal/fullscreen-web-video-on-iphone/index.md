---
lang: fr
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /fr/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Pourquoi la vidéo web change sur iPhone : plein écran, lecture dans la page et Image dans l’image"
seo:
  title: "Vidéo plein écran sur iPhone : les règles de WebKit"
  description: "Pourquoi une vidéo web passe en plein écran sur iPhone, démarre sans le son et perd les commandes du site, et comment marche Image dans l’image."
  keywords:
    - "vidéo plein écran iphone safari"
    - "pourquoi la vidéo se met en plein écran iphone"
    - "lecteur vidéo web iphone"
    - "lecture automatique vidéo iphone"
    - "image dans l’image safari iphone"
    - "playsinline iphone"
lede: "Le même site vidéo peut sembler un autre produit sur iPhone. Les vidéos passent en plein écran, refusent de démarrer avec le son, ou perdent les boutons du site dès qu’elles remplissent l’écran. Tout cela vient de quelques règles de WebKit, le moteur qu’utilisent les navigateurs de l’iPhone, et une fois ces règles connues, ces comportements étranges s’expliquent."
quick_answer: "Les vidéos web se comportent autrement sur iPhone à cause des règles de WebKit, le moteur de navigateur de Safari et de la plupart des navigateurs de l’iPhone. Une vidéo ne se lit dans la page que si le site lui ajoute l’attribut playsinline ; sans lui, la lecture passe directement en plein écran. Une vidéo ne peut démarrer seule que si elle est en sourdine ou sans son. Et sur iPhone, seul l’élément vidéo lui-même peut passer en plein écran : un site ne peut donc pas y emmener tout son lecteur, avec ses boutons personnalisés, comme il le fait sur iPad ou sur Mac. La vidéo plein écran est donc lue dans le lecteur d’iOS lui-même, qui recouvre le navigateur jusqu’à ce que vous quittiez le plein écran. Image dans l’image réduit la vidéo dans un coin de l’écran : touchez le bouton Minimiser la vidéo dans la fenêtre de la vidéo, pour les apps et les vidéos qui le prennent en charge."
excerpt: "Lecture dans la page, lecture automatique sans le son, plein écran réservé à la vidéo et Image dans l’image : les règles de WebKit derrière les bizarreries de la vidéo web sur iPhone, sources d’Apple et de WebKit à l’appui, et ce qu’un navigateur vidéo peut changer ou non."
faq:
  - q: "Pourquoi certaines vidéos passent-elles en plein écran dès que je touche lecture sur iPhone ?"
    a: "Depuis iOS 10, WebKit ne laisse une vidéo se lire dans la page que si le site ajoute l’attribut playsinline. Une vidéo qui ne l’a pas exige toujours le plein écran pour sa lecture sur iPhone : toucher lecture l’ouvre donc aussitôt en plein écran."
  - q: "Pourquoi une vidéo web ne démarre-t-elle pas seule avec le son sur iPhone ?"
    a: "WebKit n’autorise une vidéo à démarrer sans toucher que si elle est en sourdine ou si sa source n’a pas de piste audio. Une vidéo avec du son attend que vous touchiez lecture. C’est pourquoi beaucoup de sites démarrent sans le son et affichent un bouton pour l’activer."
  - q: "Pourquoi les commandes vidéo d’un site disparaissent-elles en plein écran sur iPhone ?"
    a: "Sur iPhone, Safari ne laisse passer en plein écran que l’élément vidéo, pas le lecteur du site qui l’entoure. Le bogue WebKit 206854, toujours ouvert, suit la demande de changer cela. Les boutons personnalisés du site, ses menus de sous-titres et ses commandes de saut restent sur la page, et iOS affiche son propre lecteur à la place. Sur iPad et sur Mac, les sites peuvent passer tout leur lecteur en plein écran."
  - q: "Comment utiliser Image dans l’image pour une vidéo web sur iPhone ?"
    a: "Pendant la lecture, touchez le bouton Minimiser la vidéo dans la fenêtre de la vidéo. La vidéo se réduit dans un coin de l’écran pour que vous puissiez ouvrir d’autres apps. Pincez pour la redimensionner, faites-la glisser vers un autre coin, ou faites-la glisser hors du bord pour la masquer, et touchez le bouton Revenir en plein écran pour revenir. La fonction marche avec les apps et les vidéos qui la prennent en charge."
  - q: "Tous les navigateurs de l’iPhone suivent-ils ces règles ?"
    a: "Les navigateurs construits sur WebKit, ce qui comprend Safari et la plupart des navigateurs de l’iPhone, suivent les mêmes règles vidéo. Un navigateur peut quand même changer ce qui se passe autour. OneHander, par exemple, ouvre une vidéo que vous lancez dans son propre lecteur plein écran, avec les touches du navigateur toujours à l’écran."
mentioned_apps:
  - onehander
read_time: "5 min de lecture"
---

Sur iPhone, la vidéo web suit quelques règles fixées par WebKit, le moteur de Safari et de la plupart des navigateurs de l’iPhone. Chacune explique un comportement qui ressemble à un bogue.

| Ce que vous voyez | La règle derrière | Source |
|---|---|---|
| Une vidéo passe en plein écran dès que vous touchez lecture | Sans l’attribut `playsinline`, la vidéo exige le plein écran sur iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en anglais) |
| Une vidéo démarre seule, mais sans le son | La lecture automatique sans toucher n’est permise que pour une vidéo en sourdine ou sans son | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} |
| Les boutons du site disparaissent en plein écran | Sur iPhone, seul l’élément vidéo peut passer en plein écran, pas le lecteur du site | [Bogue WebKit 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en anglais) |
| Les boutons retour et onglets disparaissent en plein écran | Le lecteur d’iOS recouvre le navigateur | |
| Une vidéo continue dans une petite fenêtre | Image dans l’image, lancée depuis le bouton Minimiser la vidéo | [Apple](https://support.apple.com/fr-fr/guide/iphone/iphcc3587b5d/ios) |

## Dans la page ou en plein écran : la règle playsinline

Avant iOS 10, Safari sur iPhone lisait la vidéo web en plein écran. En 2016, Jer Noble, ingénieur de WebKit, a décrit le changement dans [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en anglais) : une vidéo marquée de l’attribut `playsinline` peut se lire dans la page, tandis qu’une vidéo qui ne l’a pas continue d’exiger le plein écran pour sa lecture sur iPhone.

C’est pour cela que deux sites se comportent si différemment. L’un marque ses vidéos pour la lecture dans la page : elles se lisent dans la page, avec les commandes du site. L’autre ne le fait pas, et chaque toucher sur lecture vous envoie en plein écran. Les deux respectent les règles ; chaque site a fait son propre choix.

## Pourquoi la lecture automatique démarre sans le son

Le même billet a fixé la règle de la lecture automatique. Une vidéo peut démarrer sans toucher si sa source n’a pas de piste audio, ou si elle est marquée `muted`. Une vidéo avec du son vous attend. Les sites qui veulent du mouvement sur la page, comme des aperçus, des bannières ou des fils, démarrent sans le son et proposent un bouton pour l’activer. C’est pourquoi un aperçu se lit en silence jusqu’à ce que vous le touchiez.

## Pourquoi les commandes d’un site disparaissent en plein écran

Sur Mac ou sur iPad, un site peut passer tout son lecteur en plein écran : la vidéo plus ses propres boutons pour sauter un passage, choisir les sous-titres ou la qualité, et passer à l’épisode suivant. Sur iPhone, Safari ne laisse passer en plein écran que l’élément vidéo lui-même. La demande d’ajouter l’API Fullscreen sur iPhone est le [bogue WebKit 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en anglais), signalé en janvier 2020 et toujours ouvert le 3 décembre 2026.

Quand le bouton plein écran d’un site s’exécute sur iPhone, le navigateur remet donc la vidéo seule au lecteur d’iOS. Les commandes personnalisées du site restent sur la page. Vous obtenez à la place les commandes d’iOS, avec la barre de lecture en travers du bas de l’image, et le navigateur autour disparaît : les boutons retour et onglets et la barre d’adresse restent masqués jusqu’à ce que vous quittiez le plein écran.

## La place d’Image dans l’image

Image dans l’image est la façon dont iOS laisse une vidéo continuer pendant que vous faites autre chose. Le [guide d’Apple sur Image dans l’image](https://support.apple.com/fr-fr/guide/iphone/iphcc3587b5d/ios) indique de toucher le bouton Minimiser la vidéo dans la fenêtre de la vidéo ; la vidéo se réduit dans un coin de l’écran pour que vous puissiez ouvrir d’autres apps. Pincez pour la redimensionner, faites-la glisser vers un autre coin, faites-la glisser hors du bord gauche ou droit pour la masquer, et touchez le bouton Revenir en plein écran pour revenir. Apple précise que la fonction marche avec les apps et les vidéos prises en charge : certains sites ne la proposent donc pas.

## Ce qu’un navigateur peut changer, et ce qu’il ne peut pas

Tout navigateur construit sur WebKit suit ces règles. Ce qu’il peut changer, c’est ce qui se passe autour de la vidéo.

[OneHander](/fr/apps/onehander/), le navigateur vidéo que nous développons pour iPhone, fonctionne dans le cadre de ces règles. Quand vous touchez le bouton de lecture d’une vidéo, OneHander l’ouvre en plein écran dans son propre lecteur plutôt que dans celui d’iOS, avec le recul et l’avance de 10 secondes, la lecture et la pause, Fit ou Fill et la coupure du son, à côté de Back, Tabs et Reload. Le bouton plein écran d’un site ouvre le même lecteur. La lecture automatique sans le son et les petits aperçus restent sur la page : une bannière silencieuse ne prend donc pas tout l’écran. Une réglette sur le bord de l’écran remplace la barre de lecture en travers du bas de l’image.

Certaines limites demeurent. OneHander n’a pas de bouton Image dans l’image à lui, car WebKit ne lance Image dans l’image qu’à partir d’un toucher dans la page ; le lecteur d’un site peut toujours le lancer. Les lecteurs qui utilisent des DRM, et ceux qui masquent leur élément vidéo, ne peuvent pas être pilotés. Si un site fonctionne mieux avec son propre lecteur, désactivez Open Videos in Player dans les réglages.

Pour le côté pratique, lisez [comment regarder une vidéo web d’une seule main sur iPhone](/fr/journal/watch-web-video-one-handed-iphone/). Si Image dans l’image est la fonction qui compte le plus pour vous, notre comparatif avec [YubePiP](/fr/alternatives/yubepip/) présente un navigateur construit autour d’elle, et [OneHander et Video Lite](/fr/alternatives/video-lite/) compare deux navigateurs vidéo.
