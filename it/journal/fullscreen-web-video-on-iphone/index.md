---
lang: it
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /it/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Perché su iPhone i video del web cambiano: schermo intero, riproduzione nella pagina e Picture in Picture"
seo:
  title: "Video a schermo intero su iPhone: perché i player cambiano"
  description: "Video a schermo intero su iPhone: perché partono a tutto schermo o senza audio, perché spariscono i controlli del sito e come funziona Picture in Picture."
  keywords:
    - "video a schermo intero su iphone"
    - "video schermo intero iphone"
    - "schermo intero safari iphone"
    - "picture in picture iphone"
    - "picture in picture safari iphone"
    - "safari autoplay video iphone"
lede: "Su iPhone lo stesso sito di video può sembrare un altro prodotto. I video saltano a schermo intero, non partono con l’audio o perdono i pulsanti del sito appena riempiono lo schermo. Tutto viene da alcune regole di WebKit, il motore usato dai browser per iPhone, e quando le conosci questi comportamenti strani hanno senso."
quick_answer: "Su iPhone i video del web si comportano in modo diverso per alcune regole di WebKit, il motore dietro Safari e la maggior parte dei browser per iPhone. Un video viene riprodotto dentro la pagina solo quando il sito lo segna con l’attributo playsinline; senza, la riproduzione passa subito a schermo intero. Un video può partire da solo soltanto quando è muto o non ha audio. E su iPhone può andare a schermo intero solo l’elemento video, quindi un sito non può portare a schermo intero tutto il suo player, con i suoi pulsanti, come fa su iPad o su Mac. Per questo i video a schermo intero vengono riprodotti nel player di iOS, che copre il browser finché non esci. Picture in Picture riduce il video in un angolo dello schermo: tocca il pulsante “Contrai video” nella finestra del video, con le app e i video che lo supportano."
excerpt: "Riproduzione nella pagina, riproduzione automatica senza audio, schermo intero riservato al video e Picture in Picture: le regole di WebKit dietro le stranezze dei video del web su iPhone, con le fonti di Apple e WebKit, e cosa può cambiare un browser per video e cosa no."
faq:
  - q: "Perché su iPhone alcuni video vanno a schermo intero appena premo play?"
    a: "Da iOS 10 WebKit lascia riprodurre un video dentro la pagina solo se il sito aggiunge l’attributo playsinline. Un video senza l’attributo richiede ancora lo schermo intero per la riproduzione su iPhone, quindi quando premi play si apre subito a schermo intero."
  - q: "Perché su iPhone un video del web non parte da solo con l’audio?"
    a: "WebKit consente a un video di partire senza un tocco solo quando è muto o la sua sorgente non ha una traccia audio. Un video con l’audio aspetta che tu prema play. Per questo molti siti fanno partire i video senza audio e mostrano un pulsante per attivarlo."
  - q: "Perché su iPhone i controlli video di un sito spariscono a schermo intero?"
    a: "Su iPhone Safari lascia andare a schermo intero solo l’elemento video, non il player del sito che lo contiene. Il bug 206854 di WebKit, ancora aperto, segue la richiesta di cambiare questa regola. I pulsanti personalizzati del sito, i menu dei sottotitoli e i controlli per saltare restano nella pagina, e al loro posto iOS mostra il suo player. Su iPad e Mac i siti possono portare a schermo intero tutto il player."
  - q: "Come si usa Picture in Picture con un video del web su iPhone?"
    a: "Mentre un video è in riproduzione, tocca il pulsante “Contrai video” nella finestra del video. Il video si riduce in un angolo dello schermo e puoi aprire altre app. Apri o chiudi due dita per ridimensionarlo, trascinalo in un altro angolo o fuori dal bordo per nasconderlo, e tocca “Ripristina schermo intero” per tornare indietro. Funziona con le app e i video supportati."
  - q: "Tutti i browser per iPhone seguono queste regole?"
    a: "I browser basati su WebKit, tra cui Safari e la maggior parte dei browser per iPhone, seguono le stesse regole sui video. Un browser può comunque cambiare quello che succede intorno. OneHander, per esempio, apre il video che avvii nel suo player a schermo intero, con i tasti del browser ancora sullo schermo."
mentioned_apps:
  - onehander
read_time: "4 min di lettura"
---

Su iPhone i video del web seguono alcune regole stabilite da WebKit, il motore dietro Safari e la maggior parte dei browser per iPhone. Ognuna spiega un comportamento che sembra un bug.

| Cosa vedi | La regola che lo spiega | Fonte |
|---|---|---|
| Un video passa a schermo intero appena premi play | Senza l’attributo `playsinline`, su iPhone il video richiede lo schermo intero | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in inglese) |
| Un video parte da solo, ma senza audio | La riproduzione automatica senza un tocco è consentita solo ai video muti o senza audio | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in inglese) |
| I pulsanti del sito spariscono a schermo intero | Su iPhone può andare a schermo intero solo l’elemento video, non il player del sito | [Bug 206854 di WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (in inglese) |
| I tasti indietro e delle schede spariscono a schermo intero | Il player di iOS copre il browser | |
| Un video continua in una piccola finestra | Picture in Picture, avviato dal pulsante “Contrai video” | [Apple](https://support.apple.com/it-it/guide/iphone/iphcc3587b5d/ios) |

## Nella pagina o a schermo intero: la regola di playsinline

Prima di iOS 10, Safari su iPhone riproduceva i video del web a schermo intero. Nel 2016 Jer Noble, ingegnere di WebKit, ha descritto il cambiamento nell’articolo [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in inglese): un video segnato con l’attributo `playsinline` può essere riprodotto dentro la pagina, mentre un video senza l’attributo continua a richiedere la modalità a schermo intero per la riproduzione su iPhone.

Per questo due siti si comportano in modo così diverso. Uno segna i suoi video per la riproduzione nella pagina, e li vedi lì, con i controlli del sito. L’altro no, e ogni tocco su play ti porta a schermo intero. Entrambi rispettano le regole: ogni sito ha fatto la sua scelta.

## Perché la riproduzione automatica parte senza audio

Lo stesso articolo ha fissato la regola sulla riproduzione automatica. Un video può partire senza un tocco se la sua sorgente non ha una traccia audio, o se è segnato come `muted`. Un video con l’audio aspetta te. I siti che vogliono movimento nella pagina, come anteprime, banner e feed, fanno partire i video senza audio e offrono un pulsante per attivarlo. Per questo un’anteprima resta muta finché non la tocchi.

## Perché i controlli del sito spariscono a schermo intero

Su un Mac o un iPad un sito può portare a schermo intero tutto il suo player: il video più i suoi pulsanti per saltare, i sottotitoli, la qualità e l’episodio successivo. Su iPhone Safari lascia andare a schermo intero solo l’elemento video. La richiesta di aggiungere la Fullscreen API su iPhone è il [bug 206854 di WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (in inglese), aperto a gennaio 2020 e ancora aperto il 3 dicembre 2026.

Così, quando su iPhone scatta il pulsante a schermo intero di un sito, il browser passa al player di iOS il video da solo. I controlli personalizzati del sito restano nella pagina. Al loro posto hai i controlli di iOS, con la barra di avanzamento che attraversa la parte bassa dell’immagine, e il browser intorno sparisce: i tasti indietro e delle schede e la barra degli indirizzi restano nascosti finché non esci dallo schermo intero.

## Dove si inserisce Picture in Picture

Picture in Picture è il modo di iOS per far continuare un video mentre fai altro. La [guida di Apple su Picture in Picture](https://support.apple.com/it-it/guide/iphone/iphcc3587b5d/ios) dice di toccare il pulsante “Contrai video” nella finestra del video: il video si riduce in un angolo dello schermo e puoi aprire altre app. Apri o chiudi due dita sulla finestra per ridimensionarla, trascinala in un altro angolo, trascinala fuori dal bordo sinistro o destro per nasconderla, e tocca “Ripristina schermo intero” per tornare indietro. Secondo Apple funziona con le app e i video supportati, quindi alcuni siti non lo offrono.

## Cosa può cambiare un browser, e cosa no

Ogni browser basato su WebKit rispetta queste regole. Quello che può cambiare è ciò che succede intorno al video.

[OneHander](/it/apps/onehander/), il browser per video che realizziamo per iPhone, lavora dentro queste regole. Quando tocchi play su un video, OneHander lo apre a schermo intero nel suo player invece che in quello di iOS, con indietro e avanti di 10 secondi, play e pausa, Fit/Fill e muto accanto a Back, Tabs e Reload. Anche il pulsante a schermo intero di un sito apre lo stesso player. La riproduzione automatica senza audio e le anteprime piccole restano nella pagina, così un banner muto non si prende lo schermo. Uno scrubber sul bordo dello schermo sostituisce la barra di avanzamento che attraversa la parte bassa dell’immagine.

Alcuni limiti restano. OneHander non ha un suo pulsante Picture in Picture, perché WebKit avvia Picture in Picture solo con un tocco dentro la pagina; il player di un sito può comunque avviarlo. I player che usano il DRM e quelli che nascondono il loro elemento video non si possono controllare. Se un sito funziona meglio con il suo player, disattiva “Open Videos in Player” nelle impostazioni.

Per il lato pratico, leggi [come guardare i video del web con una mano su iPhone](/it/journal/watch-web-video-one-handed-iphone/). Se Picture in Picture è la funzione che ti interessa di più, il confronto con [YubePiP](/it/alternatives/yubepip/) parla di un browser pensato proprio per Picture in Picture, e [OneHander e Video Lite](/it/alternatives/video-lite/) mette a confronto due browser per video.
