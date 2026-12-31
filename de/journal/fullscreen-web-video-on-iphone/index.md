---
lang: de
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /de/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Warum sich Web-Videos auf dem iPhone anders verhalten: Vollbild, Wiedergabe in der Seite und Bild-in-Bild"
seo:
  title: "iPhone-Videos im Vollbild: warum Web-Player anders sind"
  description: "iPhone-Videos im Vollbild: warum Web-Videos dorthin springen, nicht mit Ton starten und die Tasten der Website verlieren, und wie Bild-in-Bild geht."
  keywords:
    - iphone videos vollbild
    - safari video vollbild iphone
    - autoplay iphone safari
    - autoplay iphone videos
    - bild in bild safari iphone
    - playsinline iphone
    - web video player iphone
lede: "Dieselbe Video-Website kann sich auf dem iPhone wie ein anderes Produkt anfühlen. Videos springen ins Vollbild, starten nicht mit Ton oder verlieren die Tasten der Website, sobald sie den Bildschirm füllen. Dahinter stehen ein paar Regeln von WebKit, der Engine, die Browser auf dem iPhone nutzen. Kennst du sie, ergibt das seltsame Verhalten Sinn."
quick_answer: "Web-Videos verhalten sich auf dem iPhone anders, weil WebKit, die Browser-Engine hinter Safari und den meisten iPhone-Browsern, eigene Regeln hat. Ein Video läuft nur dann innerhalb der Seite, wenn die Website es mit dem Attribut playsinline kennzeichnet; ohne das Attribut geht die Wiedergabe direkt ins Vollbild. Von selbst starten darf ein Video nur, wenn es stumm geschaltet ist oder keinen Ton hat. Und auf dem iPhone kann nur das Videoelement selbst ins Vollbild gehen, eine Website kann also nicht wie auf iPad oder Mac ihren ganzen Player mit eigenen Tasten ins Vollbild nehmen. Vollbild-Videos laufen deshalb im eigenen Player von iOS, der den Browser verdeckt, bis du das Vollbild verlässt. Bild-in-Bild verkleinert das Video in eine Ecke des Bildschirms: Tippe im Videofenster auf die Taste „Video minimieren“, bei Apps und Videos, die das unterstützen."
excerpt: "Wiedergabe in der Seite, stummer Autostart, Vollbild nur für das Videoelement und Bild-in-Bild: die WebKit-Regeln hinter den Eigenheiten von Web-Videos auf dem iPhone, mit Quellen von Apple und WebKit, und was ein Video-Browser daran ändern kann und was nicht."
faq:
  - q: "Warum gehen manche Videos auf dem iPhone sofort ins Vollbild, wenn ich auf Wiedergabe tippe?"
    a: "Seit iOS 10 lässt WebKit ein Video nur dann innerhalb der Seite laufen, wenn die Website das Attribut playsinline setzt. Ein Video ohne dieses Attribut braucht auf dem iPhone für die Wiedergabe weiterhin das Vollbild, und so öffnet es sich nach dem Tipp auf Wiedergabe sofort im Vollbild."
  - q: "Warum startet ein Web-Video auf dem iPhone nicht automatisch mit Ton?"
    a: "WebKit erlaubt einem Video nur dann einen Start ohne Tipp, wenn es stumm geschaltet ist oder seine Quelle keine Tonspur hat. Ein Video mit Ton wartet, bis du auf Wiedergabe tippst. Deshalb starten viele Websites ihre Videos stumm und zeigen eine Taste, um den Ton einzuschalten."
  - q: "Warum verschwinden im Vollbild auf dem iPhone die Videotasten der Website?"
    a: "Auf dem iPhone lässt Safari nur das Videoelement ins Vollbild, nicht den Player der Website drumherum. Die Bitte, das zu ändern, steht im WebKit-Bug 206854, der noch offen ist. Die eigenen Tasten der Website, das Menü für Untertitel und die Tasten zum Überspringen bleiben auf der Seite zurück, und iOS zeigt stattdessen seinen eigenen Player. Auf iPad und Mac können Websites den ganzen Player ins Vollbild nehmen."
  - q: "Wie nutze ich Bild-in-Bild für ein Web-Video auf dem iPhone?"
    a: "Tippe während der Wiedergabe im Videofenster auf die Taste „Video minimieren“. Das Video schrumpft in eine Ecke des Bildschirms, und du kannst andere Apps öffnen. Zieh die Finger auf oder zusammen, um die Größe zu ändern, schieb es in eine andere Ecke oder über den Rand hinaus, um es auszublenden, und tippe auf „Vollbild wiederherstellen“, um zurückzukehren. Das funktioniert mit Apps und Videos, die es unterstützen."
  - q: "Halten sich alle Browser auf dem iPhone an diese Regeln?"
    a: "Browser auf Basis von WebKit, also Safari und die meisten Browser auf dem iPhone, folgen denselben Regeln für Videos. Was rundherum passiert, kann ein Browser trotzdem ändern. OneHander zum Beispiel öffnet ein Video, das du startest, im eigenen Vollbild-Player, und die Browsertasten bleiben auf dem Bildschirm."
mentioned_apps:
  - onehander
read_time: "5 Min. Lesezeit"
---

Web-Videos folgen auf dem iPhone ein paar Regeln von WebKit, der Engine hinter Safari und den meisten iPhone-Browsern. Jede davon erklärt ein Verhalten, das wie ein Fehler aussieht.

| Was du siehst | Die Regel dahinter | Quelle |
|---|---|---|
| Ein Video springt ins Vollbild, sobald du auf Wiedergabe tippst | Ohne das Attribut `playsinline` braucht ein Video auf dem iPhone das Vollbild | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} |
| Ein Video startet von selbst, aber stumm | Ein Start ohne Tipp ist nur für stumme oder tonlose Videos erlaubt | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} |
| Die Tasten der Website verschwinden im Vollbild | Auf dem iPhone kann nur das Videoelement ins Vollbild, nicht der Player der Website | [WebKit-Bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} |
| Zurück und Tabs verschwinden im Vollbild | Der eigene Player von iOS verdeckt den Browser | |
| Ein Video läuft in einem kleinen Fenster weiter | Bild-in-Bild, gestartet mit der Taste „Video minimieren“ | [Apple](https://support.apple.com/de-de/guide/iphone/iphcc3587b5d/ios) |

## In der Seite oder im Vollbild: die Regel playsinline

Vor iOS 10 spielte Safari auf dem iPhone Web-Videos im Vollbild ab. 2016 beschrieb der WebKit-Entwickler Jer Noble die Änderung im Beitrag [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (auf Englisch): Ein Video mit dem Attribut `playsinline` darf innerhalb der Seite laufen, ein Video ohne das Attribut braucht auf dem iPhone für die Wiedergabe weiterhin das Vollbild.

Deshalb verhalten sich zwei Websites so unterschiedlich. Die eine kennzeichnet ihre Videos für die Wiedergabe in der Seite, also laufen sie dort, mit den Tasten der Website. Die andere tut das nicht, also wirft dich jeder Tipp auf Wiedergabe ins Vollbild. Beide halten sich an die Regeln; jede Website hat nur anders entschieden.

## Warum Autoplay stumm startet

Derselbe Beitrag legte die Regel für den automatischen Start fest. Ein Video darf ohne Tipp starten, wenn seine Quelle keine Tonspur hat oder wenn es als `muted` gekennzeichnet ist. Ein Video mit Ton wartet auf dich. Websites, die Bewegung auf der Seite wollen, etwa Vorschauen, Banner und Feeds, starten stumm und bieten eine Taste für den Ton an. Deshalb läuft eine Vorschau ohne Ton, bis du darauf tippst.

## Warum die Tasten der Website im Vollbild verschwinden

Auf Mac oder iPad kann eine Website ihren ganzen Player ins Vollbild nehmen: das Video samt eigener Tasten zum Überspringen, für Untertitel, Qualität und die nächste Folge. Auf dem iPhone lässt Safari nur das Videoelement selbst ins Vollbild. Die Bitte, die Fullscreen API auf dem iPhone einzuführen, ist der [WebKit-Bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (auf Englisch), eingereicht im Januar 2020 und am 3. Dezember 2026 noch offen.

Tippst du auf dem iPhone auf die Vollbildtaste einer Website, übergibt der Browser deshalb das nackte Video an den eigenen Player von iOS. Die eigenen Tasten der Website bleiben auf der Seite zurück. Du bekommst die Bedienelemente von iOS, mit der Zeitleiste quer unter dem Bild, und der Browser drumherum verschwindet: Zurück, Tabs und die Adressleiste bleiben verborgen, bis du das Vollbild verlässt.

## Wo Bild-in-Bild dazugehört

Mit Bild-in-Bild läuft ein Video unter iOS weiter, während du etwas anderes tust. Apples [Anleitung zu Bild-in-Bild](https://support.apple.com/de-de/guide/iphone/iphcc3587b5d/ios) sagt: Tippe im Videofenster auf die Taste „Video minimieren“, dann schrumpft das Video in eine Ecke des Bildschirms, und du kannst andere Apps öffnen. Zieh die Finger auf oder zusammen, um die Größe zu ändern, schieb es in eine andere Ecke, schieb es über den linken oder rechten Rand hinaus, um es auszublenden, und tippe auf „Vollbild wiederherstellen“, um zurückzukehren. Laut Apple funktioniert die Funktion mit unterstützten Apps und Videos, manche Websites bieten sie also nicht an.

## Was ein Browser ändern kann und was nicht

Jeder Browser auf Basis von WebKit spielt nach diesen Regeln. Ändern kann er, was rund um das Video passiert.

[OneHander](/de/apps/onehander/), der Video-Browser, den wir fürs iPhone machen, arbeitet innerhalb dieser Regeln. Tippst du bei einem Video auf Wiedergabe, öffnet OneHander es im Vollbild im eigenen Player statt in dem von iOS, mit 10 Sekunden zurück und vor, Wiedergabe und Pause, Fit oder Fill und Stummschalten neben Back, Tabs und Reload. Auch die Vollbildtaste einer Website öffnet diesen Player. Stumm startende Videos und kleine Vorschauen bleiben auf der Seite, ein tonloses Banner übernimmt also nicht den Bildschirm. Ein Scrubber am Bildschirmrand ersetzt die Zeitleiste quer unter dem Bild.

Manche Grenzen bleiben. OneHander hat keine eigene Taste für Bild-in-Bild, weil WebKit Bild-in-Bild nur nach einem Tipp innerhalb der Seite startet; der Player einer Website kann es trotzdem starten. Player mit DRM und Player, die ihr Videoelement verbergen, lassen sich nicht steuern. Läuft eine Website mit ihrem eigenen Player besser, schalte in den Einstellungen „Open Videos in Player“ aus.

Die praktische Seite steht im Beitrag [Web-Videos auf dem iPhone mit einer Hand schauen](/de/journal/watch-web-video-one-handed-iphone/). Ist Bild-in-Bild die Funktion, die dir am wichtigsten ist, beschreibt unser Vergleich mit [YubePiP](/de/alternatives/yubepip/) einen Browser, der darum herum gebaut ist, und [OneHander und Video Lite](/de/alternatives/video-lite/) vergleicht zwei Video-Browser.
