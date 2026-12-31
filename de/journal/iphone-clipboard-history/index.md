---
lang: de
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /de/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Zwischenablage-Verlauf am iPhone: warum keine App deine Kopien im Hintergrund sichert und was hilft"
seo:
  title: "Zwischenablage-Verlauf am iPhone: warum es keinen gibt"
  description: "Zwischenablage am iPhone: nur eine Kopie, und keine App darf im Hintergrund mitschreiben. Warum, wie du „Einsetzen erlauben“ abschaltest und was hilft."
  keywords:
    - zwischenablage iphone verlauf
    - zwischenablage iphone finden
    - zwischenablage iphone anzeigen
    - einsetzen erlauben iphone
    - einsetzen erlauben ausschalten
    - aus anderen apps einsetzen
    - zwischenablage iphone mac
lede: "Du kopierst eine Telefonnummer, dann eine Adresse, und die Telefonnummer ist weg. Das iPhone hat keinen eingebauten Verlauf der Zwischenablage, und dass eine Zwischenablage-App nicht einfach im Hintergrund mitläuft und ihn für dich führt, liegt an zwei Regeln, die Apple mit Absicht so geschrieben hat. Dieser Beitrag erklärt beide Regeln, die Einstellung, die die Abfrage „Einsetzen erlauben“ beendet, und die vier Wege, auf denen eine App trotzdem sammeln kann, was du kopierst."
quick_answer: "Nein. Die Zwischenablage des iPhone hält immer nur eine Kopie, und jede neue Kopie ersetzt die vorherige; iOS 26 hat keine Ansicht, die frühere Kopien auflistet. Eine Zwischenablage-App kann die Lücke nicht schließen, indem sie im Hintergrund mitliest, und zwar aus zwei Gründen, die Apple dokumentiert: Eine App, die du verlässt, wandert in den Hintergrund und wird dann angehalten, sie läuft also nicht, wenn du kopierst. Und seit iOS 14 zeigt das System einen Hinweis, wenn eine App ungefragt liest, was eine andere App kopiert hat; seit iOS 16 fragt es vorher nach deiner Erlaubnis. Was stattdessen hilft: Öffne die Zwischenablage-App nach dem Kopieren, dann sichert sie deine neueste Kopie, und stell in den Einstellungen für diese App „Aus anderen Apps einsetzen“ auf „Erlauben“, dann fragt iOS nicht mehr nach. Auch über das Menü „Teilen“, eine Taste in einem Widget oder „Sichern“ in einer Zwischenablage-Tastatur landet eine Kopie in der App, ohne dass du sie öffnest. Auf dem Mac ist es anders: Spotlight zeigt seit macOS 26 den Verlauf der Zwischenablage, und Zwischenablage-Apps sichern dort jede Kopie im Hintergrund."
excerpt: "Warum das iPhone immer nur eine Kopie behält, die zwei Regeln von Apple, die Zwischenablage-Apps das Sichern im Hintergrund verbieten, die Einstellung „Aus anderen Apps einsetzen“ und vier Wege, wie du auf dem iPhone trotzdem einen Verlauf der Zwischenablage führst."
faq:
  - q: "Hat das iPhone einen Verlauf der Zwischenablage?"
    a: "Nein. Die Zwischenablage des iPhone hält immer nur eine Kopie, und jede neue Kopie ersetzt die vorherige. iOS 26 hat keine eingebaute Liste früherer Kopien. Für einen Verlauf brauchst du eine Zwischenablage-App, und auf dem iPhone sichert sie eine Kopie, wenn du sie öffnest oder ihr etwas schickst, weil iOS keiner App erlaubt, die Zwischenablage im Hintergrund zu lesen."
  - q: "Wie finde ich auf dem iPhone, was ich vorher kopiert habe?"
    a: "Dort liegt nur deine letzte Kopie: Tippe in ein Textfeld und wähle „Einsetzen“, dann siehst du sie. Alles, was du davor kopiert hast, wurde ersetzt, außer eine Zwischenablage-App hat es damals gesichert. Ab jetzt behält eine Zwischenablage-App jede Kopie, die sie sichert. Öffne sie also nach dem Kopieren, wenn du etwas später noch brauchst, oder stell sie so ein, dass sie ohne Nachfrage sichert."
  - q: "Warum fragt mein iPhone „Einsetzen erlauben“?"
    a: "Seit iOS 16 fragt iOS nach deiner Erlaubnis, wenn eine App liest, was eine andere App kopiert hat, außer du hast das Einsetzen selbst ausgelöst, etwa mit „Einsetzen“ oder einer Einsetzen-Taste des Systems. Apple hat das eingeführt, damit Apps deine Zwischenablage nicht heimlich lesen. Seit iOS 14 zeigte das System in diesem Fall einen Hinweis."
  - q: "Wie schalte ich die Abfrage „Einsetzen erlauben“ für eine App ab?"
    a: "Öffne die Einstellungen, such die App und stell „Aus anderen Apps einsetzen“ auf „Erlauben“. Zur Wahl stehen „Fragen“, „Ablehnen“ und „Erlauben“. Mit „Erlauben“ liest diese App ohne Nachfrage, was du in anderen Apps kopiert hast; „Ablehnen“ sperrt sie aus. Wähl „Erlauben“ nur für eine App, der du anvertraust, was du kopierst."
  - q: "Kann eine Zwischenablage-App auf dem iPhone meine Kopien im Hintergrund sichern?"
    a: "Nein. Verlässt du eine App, schiebt iOS sie in den Hintergrund und hält sie dann an, sie läuft also nicht, wenn du in einer anderen App kopierst. Und liest sie ohne dein Zutun, was eine andere App kopiert hat, löst das einen Hinweis oder eine Abfrage aus. Auf dem iPhone sichert eine Zwischenablage-App, wenn du sie öffnest oder ihr eine Kopie über das Menü „Teilen“, ein Widget oder ihre Tastatur übergibst. Auf dem Mac können Zwischenablage-Apps jede Kopie im Hintergrund sichern."
  - q: "Wie bekomme ich meine iPhone-Zwischenablage auf den Mac?"
    a: "Mit Apples universeller Zwischenablage setzt du deine letzte Kopie auf einem Mac oder iPad in der Nähe ein, das mit demselben Apple Account angemeldet ist. Dafür müssen WLAN, Bluetooth und Handoff eingeschaltet sein, und die Geräte dürfen höchstens 10 Meter voneinander entfernt sein. Die Kopie ist nur kurze Zeit verfügbar, und es ist immer nur eine. Willst du später auf einem anderen Gerät an einen Verlauf, nimm eine Zwischenablage-App, die synchronisiert, etwa Clippet über dein eigenes iCloud."
mentioned_apps:
  - clippet
read_time: "6 Min. Lesezeit"
---

Das iPhone hat keinen Verlauf der Zwischenablage. Seine Zwischenablage hält eine Kopie, und die nächste Kopie ersetzt sie. So hat Apple iOS gebaut, und zwei seiner Regeln verhindern auch, dass eine Zwischenablage-App im Hintergrund einen Verlauf für dich führt. Hier steht, was jede Regel bewirkt und was trotzdem funktioniert.

## Was die Zwischenablage des iPhone kann und was nicht

| Frage | Antwort unter iOS 26 | Quelle |
|---|---|---|
| Wie viele Kopien hält die Zwischenablage? | Eine. Eine neue Kopie ersetzt die alte | Apples [Dokumentation zu UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (auf Englisch) |
| Gibt es eine eingebaute Liste früherer Kopien? | Nein | |
| Kann ich meine iPhone-Kopie auf dem Mac einsetzen? | Ja, mit der universellen Zwischenablage, für kurze Zeit und bis 10 Meter Abstand | [Apple Support](https://support.apple.com/de-de/guide/iphone/iph220ea8dca/ios) |
| Kann eine App lesen, was ich in einer anderen App kopiert habe? | Nur mit Hinweis (iOS 14) oder deiner Erlaubnis (iOS 16), außer du hast das Einsetzen selbst ausgelöst | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"}, [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} |
| Kann eine Zwischenablage-App Kopien sichern, während sie geschlossen ist? | Nein | [Managing your app's life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} |
| Hat der Mac einen Verlauf der Zwischenablage? | Ja, in Spotlight seit macOS 26; macOS 27 behält ihn bis zu 7 Tage | [Apple Support](https://support.apple.com/de-de/guide/mac-help/mchl40d5b86b/mac) |

## Regel eins: Eine App, die du verlässt, hört auf zu laufen

Wechselst du von einer App weg, schiebt iOS sie in den Hintergrund und hält sie kurz danach an. Laut Apples [Dokumentation zum Lebenszyklus von Apps](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (auf Englisch) soll eine App im Hintergrund so wenig wie möglich tun, am besten gar nichts. Eine angehaltene App führt keinen Code aus. Sie kann also nicht bemerken, dass du in Safari oder Mail etwas kopiert hast.

Weiterlaufen dürfen Apps im Hintergrund nur für [bestimmte Zwecke](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"}, etwa um Audio abzuspielen oder für die Navigation den Standort zu verfolgen. Die Zwischenablage zu beobachten gehört nicht dazu. Auf dem iPhone sieht deshalb keine Zwischenablage-App deine Kopien, solange sie geschlossen ist, ganz gleich, wie sie gebaut ist.

## Regel zwei: Für die Kopie einer anderen App braucht eine App dein Okay

In deiner Zwischenablage liegt oft Privates: ein Passwort, eine Adresse, eine Nachricht, die du gleich abschicken wolltest. Apple hat den Zugriff in zwei Schritten eingeschränkt:

- **iOS 14** zeigt einen Hinweis, wenn eine App liest, was eine andere App kopiert hat, außer du hast das Einsetzen selbst verlangt. Ob du es so wolltest, entscheidet das System laut Apples [Seite zu UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (auf Englisch) an deinen Eingaben, etwa wenn du auf ein Bedienelement des Systems tippst oder Befehlstaste-V drückst.
- **iOS 16** geht weiter: Startet eine App das Einsetzen von sich aus, erscheint eine Abfrage, die zuerst deine Erlaubnis einholt. Apples [Seite zu UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (auf Englisch) beschreibt das, und mit der Einsetzen-Taste des Systems setzt eine App ein, ohne dass die Abfrage erscheint.

Diese Abfrage ist das „Einsetzen erlauben“, das du kennst. Sie schützt dich, und sie ist auch der Grund, warum eine Zwischenablage-App auf dem iPhone keine Kopien unbemerkt sichern kann, außer du erlaubst es ihr.

## Die Einstellung, die „Einsetzen erlauben“ beendet

Jede App, die die Zwischenablage liest, bekommt in den Einstellungen ihren eigenen Schalter: Öffne die Einstellungen, such die App und tippe auf **„Aus anderen Apps einsetzen“**. Zur Wahl stehen:

| Option | Was passiert |
|---|---|
| Fragen | iOS fragt jedes Mal, wenn die App liest, was eine andere App kopiert hat |
| Ablehnen | Die App kann die Kopien anderer Apps nicht lesen |
| Erlauben | Die App liest sie ohne Nachfrage |

Bei einer Zwischenablage-App, der du vertraust, sorgt „Erlauben“ dafür, dass sich das Sichern wie von selbst anfühlt: Du öffnest die App, und deine neueste Kopie ist schon drin. Gib „Erlauben“ nur Apps, denen du alles anvertrauen würdest, was du kopierst.

## Vier Wege zu einem Verlauf der Zwischenablage auf dem iPhone

Jeder der folgenden Wege funktioniert, weil du die App selbst öffnest oder ihr die Kopie selbst übergibst.

1. **Öffne die App nach dem Kopieren.** Die App sichert, was in der Zwischenablage liegt, sobald sie im Vordergrund ist. Steht „Aus anderen Apps einsetzen“ auf „Erlauben“, ist das schon alles.
2. **Nimm das Menü „Teilen“.** Teile einen Link, ein Foto oder eine Datei aus einer beliebigen App und wähl die Zwischenablage-App. Sie sichert das Objekt, ohne dass du es vorher kopierst.
3. **Tippe auf eine Taste im Widget.** Ein Widget auf dem Home-Bildschirm kann die App gerade so lange öffnen, dass sie die neueste Kopie sichert.
4. **Nutz eine Zwischenablage-Tastatur.** Eine eigene Tastatur kann deine gesicherten Clips anzeigen und in jede App tippen. Die meisten Zwischenablage-Tastaturen bitten dich, **„Vollen Zugriff erlauben“** einzuschalten, damit Tastatur und App Daten austauschen können; was dieser Schalter erlaubt, listet Apples [Anleitung zum offenen Zugriff für Tastaturen](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (auf Englisch) auf. In Passwortfeldern wechselt das iPhone immer zur Systemtastatur, eine eigene Tastatur sieht also nie, was du dort tippst.

Auf dem Mac brauchst du nichts davon. macOS lässt eine Zwischenablage-App in der Menüleiste weiterlaufen und jede Kopie sichern, sobald du sie machst, und macOS 26 kann selbst einen kurzen Verlauf in Spotlight behalten. Die Mac-Seite steht im Beitrag [So findest du den Verlauf der Zwischenablage auf dem Mac](/de/journal/mac-clipboard-history/).

## Wie Clippet innerhalb dieser Regeln arbeitet

[Clippet](/de/apps/clippet/) ist unsere Zwischenablage-App für iPhone, iPad und Mac, und sie ist um die Regeln oben herum gebaut:

- Auf iPhone und iPad sichert sie deine neueste Kopie jedes Mal, wenn du sie öffnest. Stell „Aus anderen Apps einsetzen“ auf „Erlauben“, dann fragt iOS nicht mehr nach.
- Die Taste **„Letzte Kopie einsetzen“** im Widget „Letzter Clip“ und die Taste **„Sichern“** in der Clippet-Tastatur sichern eine Kopie, ohne dass du die Mediathek öffnest, und über das Menü „Teilen“ schickst du aus jeder App alles an Clippet.
- Auf dem Mac sichert Clippet jede Kopie im Hintergrund, auch bei geschlossenem Fenster, und die iCloud-Synchronisierung bringt diese Clips über dein eigenes iCloud auf iPhone und iPad.

Clippet behält Text, Links, Bilder, Videos, PDFs, Audio, Dateien und Code, jeweils mit Vorschau, und die Kopie von letzter Woche findest du mit einer Suche. Kopien sichern, während die App geschlossen ist, kann Clippet auf dem iPhone nicht, weil das keine App kann.

Schwankst du zwischen mehreren Zwischenablage-Apps, sagen die Vergleiche mit [Paste](/de/alternatives/paste-app/), [Maccy](/de/alternatives/maccy/), [Pastebot](/de/alternatives/pastebot/) und [Raycast](/de/alternatives/raycast/), wann welche App die bessere Wahl ist. Und bevor du eine App alles behalten lässt, was du kopierst, lies, [was ein Zwischenablage-Manager mit Passwörtern und Kartennummern macht](/de/journal/clipboard-manager-passwords-privacy/).
