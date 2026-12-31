---
lang: fr
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /fr/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Un gestionnaire de presse-papiers est-il sûr ? Mots de passe, numéros de carte et ce qu’il garde"
seo:
  title: "Gestionnaire presse-papier : sûr pour vos mots de passe ?"
  description: "Un gestionnaire de presse-papiers garde ce que vous copiez, mots de passe compris s’il ne les ignore pas. Ce qui les protège et six points à vérifier."
  keywords:
    - "gestionnaire presse papier"
    - "gestionnaire presse papier sécurisé"
    - "historique presse papier mot de passe"
    - "presse papier mot de passe"
    - "copier numéro carte bancaire iphone"
    - "presse-papiers confidentialité iphone"
    - "nspasteboard concealed type"
lede: "Le rôle d’un gestionnaire de presse-papiers est de garder ce que vous copiez, et une partie de ce que vous copiez est un mot de passe ou un numéro de carte. Que ce soit sûr dépend de ce que l’app ignore, de l’endroit où elle garde le reste et de qui peut l’ouvrir. Cet article explique comment les gestionnaires de mots de passe marquent leurs copies, où ce marquage ne suffit pas et quels sont les six points à vérifier avant de laisser une app tout garder."
quick_answer: "Un gestionnaire de presse-papiers est aussi sûr que ce qu’il ignore, que l’endroit où il stocke vos copies et que les personnes qui peuvent l’ouvrir. Sur Mac, les gestionnaires de mots de passe marquent les mots de passe qu’ils copient d’un indicateur commun, documenté sur nspasteboard.org sous le nom org.nspasteboard.ConcealedType, et un gestionnaire de presse-papiers qui respecte la convention ignore toute copie qui le porte. L’indicateur ne fonctionne que s’il est posé : l’équipe de 1Password a confirmé sur son forum communautaire que les mots de passe copiés depuis son extension de navigateur ne le portent pas, si bien qu’un gestionnaire de presse-papiers peut les enregistrer. Avant de lui faire confiance, vérifiez six points : qu’il ignore les copies marquées, où il stocke et synchronise vos éléments, si son étiquette de confidentialité sur l’App Store indique une collecte de données, si vous pouvez le verrouiller, si les éléments sensibles peuvent se supprimer d’eux-mêmes et si ses sauvegardes contiennent des éléments sensibles. Ensuite, copiez vos mots de passe depuis l’app du gestionnaire de mots de passe plutôt que depuis une extension de navigateur, ou laissez le remplissage automatique les saisir pour qu’ils ne passent jamais par le presse-papiers."
excerpt: "Comment les gestionnaires de mots de passe marquent leurs copies comme confidentielles, pourquoi un mot de passe copié depuis une extension de navigateur peut quand même finir dans l’historique du presse-papiers, ce que fait le presse-papiers universel d’une copie, et six vérifications avant de confier mots de passe et numéros de carte à un gestionnaire de presse-papiers."
faq:
  - q: "Les gestionnaires de presse-papiers sont-ils sûrs ?"
    a: "Ils peuvent l’être. Un gestionnaire de presse-papiers garde tout ce que vous copiez : vérifiez donc ce qu’il ignore (les copies que les gestionnaires de mots de passe marquent comme confidentielles), où il stocke et synchronise vos éléments, s’il collecte des données, si vous pouvez le verrouiller et si les éléments sensibles peuvent se supprimer d’eux-mêmes. Une app qui stocke vos éléments sur vos appareils et dans votre propre iCloud, sans compte ni outil d’analyse, et qui ignore les copies marquées, maintient le risque proche de celui du presse-papiers lui-même."
  - q: "Les gestionnaires de presse-papiers enregistrent-ils les mots de passe ?"
    a: "Seulement si la copie n’est pas marquée. Les gestionnaires de mots de passe marquent les mots de passe qu’ils copient d’un indicateur documenté sur nspasteboard.org (org.nspasteboard.ConcealedType), et les gestionnaires de presse-papiers qui respectent la convention ignorent ces copies. Un mot de passe copié sans l’indicateur, par exemple depuis une extension de navigateur qui ne peut pas le poser, peut être enregistré comme n’importe quel autre texte."
  - q: "L’historique du presse-papiers de Spotlight sur Mac enregistre-t-il les mots de passe ?"
    a: "Le guide d’Apple ne dit pas quelles copies Spotlight laisse de côté. Il avertit que des informations sensibles peuvent apparaître dans le presse-papiers et permet d’effacer l’historique depuis Spotlight. Sur macOS 27, les Réglages Système permettent aussi de l’effacer et de choisir de le garder 30 minutes, 8 heures ou 7 jours."
  - q: "Est-il risqué de copier un numéro de carte bancaire sur iPhone ?"
    a: "La copie reste dans votre presse-papiers jusqu’à ce que vous copiiez autre chose, et le presse-papiers universel peut la coller pendant une courte durée sur vos appareils Apple proches. Toute app que vous autorisez à lire le presse-papiers peut la lire. Si un gestionnaire de presse-papiers l’enregistre, elle y reste jusqu’à ce que vous la supprimiez : choisissez-en un qui reconnaît les numéros de carte et propose de les supprimer, ou supprimez l’élément vous-même après l’avoir collé."
  - q: "Les autres apps peuvent-elles voir mon presse-papiers sur iPhone ?"
    a: "Pas à votre insu. Depuis iOS 14, le système affiche un avertissement quand une app lit ce qu’une autre app a copié sans que vous l’ayez demandé, et depuis iOS 16, il vous demande d’abord votre accord, sauf si vous avez réglé l’option Coller depuis d’autres apps de cette app sur Autoriser dans Réglages."
  - q: "Faut-il utiliser un gestionnaire de presse-papiers quand on a un gestionnaire de mots de passe ?"
    a: "Oui, si le gestionnaire de presse-papiers ignore les copies que votre gestionnaire de mots de passe marque comme confidentielles. Copiez vos mots de passe depuis l’app ou le menu du gestionnaire de mots de passe plutôt que depuis une extension de navigateur, ou laissez le remplissage automatique les saisir pour qu’ils n’atteignent jamais le presse-papiers. Gardez les mots de passe dans le gestionnaire de mots de passe : un gestionnaire de presse-papiers n’est pas fait pour les conserver."
mentioned_apps:
  - clippet
read_time: "6 min de lecture"
---

Un gestionnaire de presse-papiers est aussi sûr que ce qu’il ignore, que l’endroit où il garde le reste et que les personnes qui peuvent l’ouvrir. Le marqueur que les gestionnaires de mots de passe posent sur leurs copies fait l’essentiel du travail, mais il n’aide que lorsqu’il est présent.

## Six points à vérifier avant de faire confiance à un gestionnaire de presse-papiers

| Point à vérifier | Pourquoi c’est important | Une bonne réponse |
|---|---|---|
| Ignore-t-il les copies marquées ? | Les gestionnaires de mots de passe signalent les mots de passe qu’ils copient | Il ignore les copies marquées comme confidentielles, temporaires ou générées automatiquement, avant de les lire |
| Où stocke-t-il et synchronise-t-il les éléments ? | Votre historique garde la trace de tout ce que vous avez copié | Sur vos appareils, avec une synchronisation uniquement par votre propre iCloud, jamais par le serveur du développeur |
| Que dit son étiquette de confidentialité ? | Les outils d’analyse et les comptes envoient des données ailleurs | « Données non collectées » sur l’App Store, et aucun compte à créer |
| Pouvez-vous le verrouiller ? | Quiconque tient votre téléphone déverrouillé peut faire défiler votre historique | Un verrouillage par Face ID, Touch ID ou votre code |
| Les éléments sensibles peuvent-ils se supprimer d’eux-mêmes ? | Un numéro de carte n’a pas à rester des mois dans votre historique | Un minuteur par élément, ou une proposition de suppression quand un élément contient un numéro de carte |
| Que contiennent ses sauvegardes ? | Un fichier de sauvegarde peut être copié n’importe où | Les éléments sensibles en sont exclus, ou la sauvegarde est chiffrée |

## Comment les gestionnaires de mots de passe marquent une copie comme privée

Sur Mac, les apps s’accordent sur quelques étiquettes supplémentaires qu’elles peuvent joindre à ce qu’elles placent dans le presse-papiers. Elles sont documentées sur [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (en anglais) :

| Marqueur | Signification, d’après le site |
|---|---|
| `org.nspasteboard.ConcealedType` | Un contenu à traiter comme confidentiel |
| `org.nspasteboard.TransientType` | Un contenu qui ne restera qu’un instant dans le presse-papiers |
| `org.nspasteboard.AutoGeneratedType` | Un contenu généré par une application, que l’utilisateur n’avait pas l’intention de copier |

Un gestionnaire de mots de passe ajoute le premier marqueur quand vous copiez un mot de passe. Un gestionnaire de presse-papiers qui respecte la convention voit le marqueur et laisse la copie hors de votre historique. Le site adresse sa demande précisément à ces apps : les logiciels qui affichent un historique du contenu du presse-papiers.

Sur iPhone et iPad, les apps peuvent aussi fixer une date d’expiration à ce qu’elles copient, et choisir de ne pas envoyer une copie à vos autres appareils. La [documentation UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} d’Apple (en anglais) décrit ces deux options.

## Où le marquage ne suffit pas

Le marqueur est une politesse entre apps, et il ne fonctionne que si l’app qui copie le pose. L’équipe de 1Password a confirmé sur [son forum communautaire](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (en anglais) que les mots de passe copiés depuis son extension de navigateur ne sont pas marqués comme confidentiels, parce que les navigateurs donnent peu de contrôle sur le presse-papiers aux extensions, et en mai 2025 elle n’avait aucun correctif à annoncer. Elle conseillait de copier plutôt depuis Quick Access ou depuis l’app complète.

Un gestionnaire de presse-papiers ne peut pas distinguer un mot de passe non marqué d’un autre texte : il l’enregistre donc. Deux habitudes comblent la faille :

- Laissez le remplissage automatique ou le gestionnaire de mots de passe remplir le champ, pour que le mot de passe n’atteigne jamais le presse-papiers.
- Quand vous devez copier, copiez depuis l’app du gestionnaire de mots de passe.

## Où va une copie sans que vous le demandiez

Votre presse-papiers ne se trouve pas seulement sur l’appareil où vous avez copié. La [documentation UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} d’Apple indique que, lorsque l’appareil est connecté à iCloud, le presse-papiers transfère automatiquement son contenu aux appareils proches qui utilisent le même compte iCloud. C’est le [presse-papiers universel](https://support.apple.com/fr-fr/guide/iphone/iph220ea8dca/ios) : il demande le Wi-Fi, le Bluetooth et Handoff, fonctionne à moins de 10 mètres et garde la copie disponible pendant une courte durée.

Sur iPhone, une app qui lit la copie d’une autre app sans action de votre part déclenche un avertissement (iOS 14) ou vous demande votre accord (iOS 16). [L’iPhone a-t-il un historique du presse-papiers ?](/fr/journal/iphone-clipboard-history/) explique ces règles et le réglage Coller depuis d’autres apps.

Sur Mac, depuis macOS 26, Spotlight peut garder un historique du presse-papiers. Le [guide d’Apple](https://support.apple.com/fr-fr/guide/mac-help/mchl40d5b86b/mac) avertit que « des informations sensibles peuvent apparaître dans le presse-papiers », et sur macOS 27, les [réglages de Spotlight](https://support.apple.com/fr-fr/guide/mac-help/mchl54d95e8a/mac) permettent de le garder 30 minutes, 8 heures ou 7 jours, ou de l’effacer. [Comment voir l’historique du presse-papiers sur Mac](/fr/journal/mac-clipboard-history/) en fait le tour.

## Les numéros de carte, l’autre moitié du risque

Les gestionnaires de mots de passe marquent les mots de passe. Rien ne marque un numéro de carte que vous copiez depuis une app bancaire, un e-mail ou une note : un gestionnaire de presse-papiers le garde donc comme n’importe quel autre texte. Un gestionnaire de presse-papiers soigneux peut reconnaître le format d’un numéro de carte et proposer de supprimer l’élément au bout d’un court délai. Sans cela, supprimez l’élément vous-même une fois collé.

## Ce que fait Clippet

[Clippet](/fr/apps/clippet/), notre app de presse-papiers pour iPhone, iPad et Mac, a été conçue en tenant compte de ces vérifications :

- Copies marquées : les copies que les gestionnaires de mots de passe marquent comme privées sont ignorées avant toute lecture.
- Numéros de carte : un numéro de carte de paiement copié est signalé, avec une proposition de supprimer cet élément au bout de 30 minutes, ou d’un autre délai que vous choisissez. N’importe quel élément peut se supprimer de lui-même au bout de 15 minutes, d’une heure, d’un jour ou à une date donnée.
- Stockage : les éléments restent sur vos appareils et ne se synchronisent que par votre propre iCloud privé, que Lagerland Apps ne peut pas lire. La synchronisation iCloud peut être désactivée.
- Données : son étiquette sur l’App Store indique « Données non collectées », et l’app n’a ni compte, ni publicité, ni outil d’analyse, ni code tiers.
- Verrouillage : le verrouillage de l’app place Clippet derrière Face ID, Touch ID, Optic ID ou votre code, et quand il est activé, les widgets n’affichent aucun élément.
- Sauvegardes : les fichiers de sauvegarde ne sont pas chiffrés, c’est pourquoi les éléments contenant un numéro de carte n’y figurent pas.
- Liens : enregistrer un lien récupère son titre et son image sur le site concerné ; désactivez Récupérer les aperçus des liens, et Clippet ne contacte jamais ce site.

Clippet n’est ni un gestionnaire de mots de passe ni un coffre-fort chiffré, et il ne chiffre pas lui-même vos éléments. Une copie qu’un gestionnaire de mots de passe ne marque pas est enregistrée comme une autre : gardez vos mots de passe là où ils doivent être, et copiez-les depuis l’app du gestionnaire de mots de passe.

Pour comparer sa confidentialité avec celle d’autres apps de presse-papiers, voyez nos comparatifs avec [Paste](/fr/alternatives/paste-app/), [Maccy](/fr/alternatives/maccy/), [Pastebot](/fr/alternatives/pastebot/) et [Raycast](/fr/alternatives/raycast/).
