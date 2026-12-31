---
lang: nl
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /nl/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Waarom webvideo zich op de iPhone anders gedraagt: volledig scherm, afspelen in de pagina en Beeld in beeld"
seo:
  title: "Beeld in beeld en volledig scherm: webvideo op de iPhone"
  description: "Waarom webvideo op de iPhone naar volledig scherm springt, niet met geluid start en de knoppen van een site kwijtraakt, en hoe Beeld in beeld werkt."
  keywords:
    - "beeld in beeld iphone"
    - "wat is beeld in beeld iphone"
    - "iphone video automatisch afspelen"
    - "video niet automatisch afspelen iphone"
    - "full screen video safari iphone"
    - "playsinline iphone"
lede: "Dezelfde videosite kan op de iPhone als een ander product aanvoelen. Video’s springen naar volledig scherm, willen niet met geluid starten of raken de eigen knoppen van de site kwijt zodra ze het scherm vullen. Dat komt door een paar regels in WebKit, de engine die browsers op de iPhone gebruiken, en wie die regels kent, begrijpt het vreemde gedrag."
quick_answer: "Video op websites gedraagt zich op de iPhone anders door regels in WebKit, de browserengine achter Safari en de meeste andere browsers op de iPhone. Een video speelt alleen in de pagina als de site hem markeert met het attribuut playsinline; zonder dat attribuut gaat het afspelen meteen naar volledig scherm. Een video mag alleen vanzelf starten als het geluid uit staat of als hij geen geluid heeft. En op de iPhone kan alleen het video-element zelf schermvullend worden, dus een site kan niet de hele speler met de eigen knoppen naar volledig scherm brengen, zoals op een iPad of Mac wel kan. Video op volledig scherm speelt daarom in de eigen speler van iOS, die de browser bedekt tot je het volledige scherm verlaat. Beeld in beeld verkleint de video tot een hoek van het scherm: tik in het videovenster op de knop om de video te verkleinen, bij apps en video’s die dat ondersteunen."
excerpt: "Afspelen in de pagina, automatisch afspelen zonder geluid, volledig scherm voor alleen de video en Beeld in beeld: de WebKit-regels achter de eigenaardigheden van webvideo op de iPhone, met bronnen van Apple en WebKit, en wat een videobrowser wel en niet kan veranderen."
faq:
  - q: "Waarom gaan sommige video’s op de iPhone meteen naar volledig scherm als ik op afspelen druk?"
    a: "Sinds iOS 10 laat WebKit een video alleen in de pagina spelen als de site het attribuut playsinline toevoegt. Een video zonder dat attribuut speelt op de iPhone nog altijd alleen op volledig scherm, dus als je op afspelen drukt, opent hij meteen schermvullend."
  - q: "Waarom start een video op een website op de iPhone niet vanzelf met geluid?"
    a: "WebKit laat een video alleen zonder tik starten als het geluid uit staat of als de bron geen audiospoor heeft. Een video met geluid wacht tot jij op afspelen drukt. Daarom starten veel sites zonder geluid en tonen ze een knop om het geluid aan te zetten."
  - q: "Waarom verdwijnen de eigen videoknoppen van een site op de iPhone bij volledig scherm?"
    a: "Op de iPhone laat Safari alleen het video-element schermvullend gaan, niet de speler van de site eromheen. WebKit-bug 206854, die nog open staat, volgt het verzoek om dat te veranderen. De eigen knoppen van de site, menu’s voor ondertiteling en knoppen om vooruit te springen blijven achter op de pagina, en iOS toont zijn eigen speler. Op iPad en Mac kunnen sites de hele speler schermvullend maken."
  - q: "Hoe gebruik ik Beeld in beeld voor een video op een website op de iPhone?"
    a: "Tik terwijl een video speelt in het videovenster op de knop om de video te verkleinen. De video krimpt tot een hoek van het scherm, zodat je andere apps kunt openen. Beweeg je vingers uit elkaar of naar elkaar toe om het venster groter of kleiner te maken, sleep het naar een andere hoek of sleep het van de rand af om het te verbergen, en tik in het kleine venster op de knop voor volledig scherm om terug te gaan. Het werkt met apps en video’s die het ondersteunen."
  - q: "Volgt elke browser op de iPhone deze regels?"
    a: "Browsers die op WebKit zijn gebouwd, waaronder Safari en de meeste browsers op de iPhone, volgen dezelfde regels voor video. Een browser kan wel veranderen wat er rondom gebeurt. OneHander opent een video die je start bijvoorbeeld in een eigen schermvullende speler, met de browserknoppen nog in beeld."
mentioned_apps:
  - onehander
read_time: "5 min lezen"
---

Video op websites volgt op de iPhone een paar regels van WebKit, de engine achter Safari en de meeste andere browsers op de iPhone. Elke regel verklaart gedrag dat op een bug lijkt.

| Wat je ziet | De regel erachter | Bron |
|---|---|---|
| Een video springt naar volledig scherm zodra je op afspelen drukt | Zonder het attribuut `playsinline` speelt video op de iPhone alleen op volledig scherm | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in het Engels) |
| Een video start vanzelf, maar zonder geluid | Automatisch afspelen zonder tik mag alleen bij video zonder geluid | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in het Engels) |
| De eigen knoppen van de site verdwijnen bij volledig scherm | Op de iPhone kan alleen het video-element schermvullend gaan, niet de speler van de site | [WebKit-bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (in het Engels) |
| De knoppen voor terug en tabbladen verdwijnen bij volledig scherm | De eigen speler van iOS ligt over de browser heen | |
| Een video speelt door in een klein venster | Beeld in beeld, gestart met de knop om de video te verkleinen | [Apple](https://support.apple.com/nl-nl/guide/iphone/iphcc3587b5d/ios) |

## In de pagina of op volledig scherm: de regel van playsinline

Voor iOS 10 speelde Safari op de iPhone video op websites altijd op volledig scherm af. In 2016 beschreef WebKit-engineer Jer Noble de verandering in [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (in het Engels): een video met het attribuut `playsinline` mag in de pagina spelen, terwijl een video zonder dat attribuut op de iPhone alleen op volledig scherm blijft afspelen.

Daarom gedragen twee sites zich zo verschillend. De ene markeert haar video’s voor afspelen in de pagina, dus die spelen in de pagina met de knoppen van de site. De andere doet dat niet, dus elke tik op afspelen gooit je naar volledig scherm. Beide volgen de regels; elke site heeft een eigen keuze gemaakt.

## Waarom automatisch afspelen zonder geluid begint

Hetzelfde artikel legde de regel voor automatisch afspelen vast. Een video mag zonder tik starten als de bron geen audiospoor heeft, of als hij is gemarkeerd als `muted`. Een video met geluid wacht op jou. Sites die beweging op de pagina willen, zoals voorvertoningen, banners en feeds, starten zonder geluid en bieden een knop om het geluid aan te zetten. Daarom speelt een voorvertoning geluidloos tot je erop tikt.

## Waarom de knoppen van een site verdwijnen bij volledig scherm

Op een Mac of iPad kan een site de hele speler schermvullend maken: de video plus de eigen knoppen om vooruit te springen, voor ondertiteling, voor de kwaliteit en voor de volgende aflevering. Op de iPhone laat Safari alleen het video-element zelf schermvullend gaan. Het verzoek om de Fullscreen API op de iPhone toe te voegen is [WebKit-bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (in het Engels), ingediend in januari 2020 en op 3 december 2026 nog open.

Gebruikt een site op de iPhone haar eigen knop voor volledig scherm, dan geeft de browser de kale video door aan de eigen speler van iOS. De eigen knoppen van de site blijven achter op de pagina. Je krijgt de knoppen van iOS, met de spoelbalk onder over het beeld, en de browser eromheen verdwijnt: de knoppen voor terug, de tabbladen en de adresbalk zijn verborgen tot je het volledige scherm verlaat.

## Waar Beeld in beeld past

Beeld in beeld is de manier van iOS om een video te laten doorspelen terwijl je iets anders doet. Volgens Apples [handleiding over Beeld in beeld](https://support.apple.com/nl-nl/guide/iphone/iphcc3587b5d/ios) tik je in het videovenster op de knop om de video te verkleinen; de video krimpt tot een hoek van het scherm, zodat je andere apps kunt openen. Beweeg je vingers uit elkaar of naar elkaar toe om het venster groter of kleiner te maken, sleep het naar een andere hoek, sleep het van de linker- of rechterrand af om het te verbergen, en tik in het kleine venster op de knop voor volledig scherm om terug te gaan. Apple schrijft: “Beeld in beeld werkt met ondersteunde apps en video’s.” Sommige sites bieden het dus niet aan.

## Wat een browser kan veranderen, en wat niet

Elke browser die op WebKit is gebouwd, speelt volgens deze regels. Wat een browser wel kan veranderen, is wat er rond de video gebeurt.

[OneHander](/nl/apps/onehander/), de videobrowser die we voor de iPhone maken, werkt binnen die regels. Tik je op afspelen bij een video, dan opent OneHander die schermvullend in de eigen speler in plaats van die van iOS, met 10 seconden terug en vooruit, afspelen en pauzeren, ‘Fit’ of ‘Fill’ en geluid uit naast ‘Back’, ‘Tabs’ en ‘Reload’. De eigen knop voor volledig scherm van een site opent dezelfde speler. Video’s die zonder geluid vanzelf starten en kleine voorvertoningen blijven op de pagina, zodat een stille banner niet je hele scherm overneemt. Een scrubber aan de rand van het scherm vervangt de spoelbalk onder over het beeld.

Sommige grenzen blijven. OneHander heeft zelf geen knop voor Beeld in beeld, omdat WebKit Beeld in beeld alleen start na een tik binnen de pagina; de speler van een site kan het wel starten. Spelers met DRM en spelers die hun video-element verbergen, kan OneHander niet bedienen. Werkt een site beter met de eigen speler, zet dan ‘Open Videos in Player’ uit in de instellingen.

Voor de praktische kant lees je [je iPhone met één hand bedienen bij video op websites](/nl/journal/watch-web-video-one-handed-iphone/). Is Beeld in beeld de functie die je het liefst wilt, dan behandelt onze vergelijking met [YubePiP](/nl/alternatives/yubepip/) een browser die daaromheen is gebouwd, en [OneHander en Video Lite](/nl/alternatives/video-lite/) vergelijkt twee videobrowsers.
