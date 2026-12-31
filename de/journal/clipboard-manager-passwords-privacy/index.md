---
lang: de
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /de/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Ist ein Zwischenablage-Manager sicher? Passwörter, Kartennummern und was ein Verlauf der Zwischenablage behält"
seo:
  title: "Zwischenablage-Manager sicher? Passwörter und Karten"
  description: "Zwischenablage-Manager sichern, was du kopierst, auch Passwörter, wenn sie sie nicht auslassen. Wie das klappt, wo es versagt und sechs Prüfpunkte."
  keywords:
    - zwischenablage manager sicher
    - zwischenablage sicherheit
    - zwischenablage passwörter
    - speichert die zwischenablage passwörter
    - zwischenablage datenschutz iphone
    - kreditkartennummer kopieren sicher
    - nspasteboard concealed type
lede: "Ein Zwischenablage-Manager hat nur eine Aufgabe: zu behalten, was du kopierst. Und manches davon ist ein Passwort oder eine Kartennummer. Ob das sicher ist, hängt davon ab, was die App überspringt, wo sie den Rest ablegt und wer sie öffnen kann. Dieser Beitrag erklärt, wie Passwort-Manager ihre Kopien markieren, wo diese Markierung nicht reicht und welche sechs Punkte du prüfen solltest, bevor du eine App alles behalten lässt."
quick_answer: "Ein Zwischenablage-Manager ist so sicher wie das, was er überspringt, der Ort, an dem er deine Kopien speichert, und die Frage, wer ihn öffnen kann. Passwort-Manager auf dem Mac versehen kopierte Passwörter mit einer gemeinsamen Markierung, die auf nspasteboard.org als org.nspasteboard.ConcealedType dokumentiert ist, und ein ordentlicher Zwischenablage-Manager lässt jede Kopie aus, die sie trägt. Die Markierung wirkt nur, wenn sie gesetzt ist: Mitarbeitende von 1Password haben im Community-Forum bestätigt, dass Passwörter aus der Browsererweiterung sie nicht tragen, ein Zwischenablage-Manager kann sie also sichern. Bevor du einem vertraust, prüf sechs Dinge: ob er markierte Kopien überspringt, wo er deine Clips speichert und synchronisiert, ob sein Datenschutzetikett im App Store eine Datenerfassung angibt, ob du ihn sperren kannst, ob sich heikle Clips selbst löschen können und ob seine Backups heikle Clips enthalten. Kopiere Passwörter dann aus der App des Passwort-Managers statt aus einer Browsererweiterung, oder lass sie automatisch ausfüllen, dann landen sie nie in der Zwischenablage."
excerpt: "Wie Passwort-Manager Kopien als vertraulich markieren, warum ein Passwort aus einer Browsererweiterung trotzdem im Verlauf der Zwischenablage landen kann, was die universelle Zwischenablage mit einer Kopie macht und sechs Punkte, die du prüfen solltest, bevor du einem Zwischenablage-Manager Passwörter und Kartennummern anvertraust."
faq:
  - q: "Ist ein Zwischenablage-Manager sicher?"
    a: "Er kann es sein. Ein Zwischenablage-Manager behält alles, was du kopierst. Prüf deshalb, was er überspringt (Kopien, die Passwort-Manager als vertraulich markieren), wo er deine Clips speichert und synchronisiert, ob er Daten erfasst, ob du ihn sperren kannst und ob sich heikle Clips selbst löschen können. Speichert eine App die Clips auf deinen Geräten und in deinem eigenen iCloud, hat sie weder Konto noch Analyse-Tools und überspringt sie markierte Kopien, ist das Risiko kaum größer als bei der Zwischenablage selbst."
  - q: "Speichern Zwischenablage-Manager Passwörter?"
    a: "Nur wenn die Kopie nicht markiert ist. Passwort-Manager versehen kopierte Passwörter mit einer Markierung, die auf nspasteboard.org dokumentiert ist (org.nspasteboard.ConcealedType), und ordentliche Zwischenablage-Manager lassen solche Kopien aus. Ein Passwort ohne diese Markierung, etwa aus einer Browsererweiterung, die sie nicht setzen kann, wird wie jeder andere Text gesichert."
  - q: "Speichert der Verlauf der Zwischenablage in Spotlight auf dem Mac Passwörter?"
    a: "Apples Anleitung sagt nicht, welche Kopien Spotlight auslässt. Sie warnt, dass in der Zwischenablage sensible Daten angezeigt werden können, und du kannst den Verlauf in Spotlight löschen. Unter macOS 27 kannst du ihn auch in den Systemeinstellungen löschen und dort festlegen, ob er 30 Minuten, 8 Stunden oder 7 Tage verfügbar bleibt."
  - q: "Ist es sicher, eine Kreditkartennummer auf dem iPhone zu kopieren?"
    a: "Die Kopie bleibt in deiner Zwischenablage, bis du etwas anderes kopierst, und die universelle Zwischenablage kann sie für kurze Zeit auf deinen Apple-Geräten in der Nähe einsetzen. Jede App, der du das Lesen der Zwischenablage erlaubst, kann sie lesen. Sichert ein Zwischenablage-Manager sie, bleibt sie dort, bis du sie löschst. Nimm also einen, der Kartennummern erkennt und anbietet, sie zu löschen, oder lösch den Clip selbst, sobald du ihn eingesetzt hast."
  - q: "Können andere Apps auf dem iPhone meine Zwischenablage sehen?"
    a: "Nicht ohne dein Wissen. Seit iOS 14 zeigt das System einen Hinweis, wenn eine App ungefragt liest, was eine andere App kopiert hat, und seit iOS 16 fragt es vorher nach deiner Erlaubnis, außer du hast für diese App in den Einstellungen „Aus anderen Apps einsetzen“ auf „Erlauben“ gestellt."
  - q: "Sollte ich einen Zwischenablage-Manager nutzen, wenn ich einen Passwort-Manager habe?"
    a: "Ja, wenn der Zwischenablage-Manager die Kopien überspringt, die dein Passwort-Manager als vertraulich markiert. Kopiere Passwörter aus der App oder dem Menü des Passwort-Managers statt aus einer Browsererweiterung, oder lass sie automatisch ausfüllen, dann erreichen sie die Zwischenablage nie. Passwörter gehören in den Passwort-Manager: Ein Zwischenablage-Manager ist nicht dafür gemacht, sie aufzubewahren."
mentioned_apps:
  - clippet
read_time: "6 Min. Lesezeit"
---

Ein Zwischenablage-Manager ist so sicher wie das, was er überspringt, der Ort, an dem er den Rest behält, und die Frage, wer ihn öffnen kann. Den Großteil der Arbeit erledigt die Markierung, die Passwort-Manager an ihre Kopien hängen, aber sie hilft nur, wenn sie da ist.

## Sechs Punkte, die du vorher prüfen solltest

| Prüfpunkt | Warum er zählt | So sieht eine gute Antwort aus |
|---|---|---|
| Überspringt er markierte Kopien? | Passwort-Manager markieren die Passwörter, die sie kopieren | Er lässt Kopien aus, die als vertraulich, flüchtig oder automatisch erzeugt markiert sind, bevor er sie liest |
| Wo speichert und synchronisiert er Clips? | Dein Verlauf ist ein Protokoll von allem, was du kopiert hast | Auf deinen Geräten und nur über dein eigenes iCloud synchronisiert, nie über den Server des Entwicklers |
| Was steht im Datenschutzetikett? | Analyse-Tools und Konten schicken Daten woandershin | „Keine Daten erfasst“ im App Store, und kein Konto anzulegen |
| Kannst du ihn sperren? | Jeder, der dein entsperrtes Handy in der Hand hält, kann durch deinen Verlauf scrollen | Eine Sperre mit Face ID, Touch ID oder deinem Code |
| Können sich heikle Clips selbst löschen? | Eine Kartennummer sollte nicht monatelang im Verlauf liegen | Ein Timer pro Clip oder das Angebot, einen Clip mit Kartennummer zu löschen |
| Was landet in seinen Backups? | Eine Backup-Datei kann überallhin kopiert werden | Heikle Clips bleiben draußen, oder das Backup ist verschlüsselt |

## Wie Passwort-Manager eine Kopie als privat markieren

Auf dem Mac haben sich Apps auf ein paar zusätzliche Kennzeichen geeinigt, die sie an alles hängen können, was sie in die Zwischenablage legen. Dokumentiert sind sie auf [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (auf Englisch):

| Markierung | Bedeutung laut der Website |
|---|---|
| `org.nspasteboard.ConcealedType` | Inhalt, der als vertraulich behandelt werden soll |
| `org.nspasteboard.TransientType` | Inhalt, der nur kurz in der Zwischenablage liegt |
| `org.nspasteboard.AutoGeneratedType` | Inhalt, den eine App erzeugt hat und den du gar nicht kopieren wolltest |

Kopierst du ein Passwort, hängt ein Passwort-Manager die erste Markierung an. Ein Zwischenablage-Manager, der sich an die Vereinbarung hält, sieht sie und lässt die Kopie aus deinem Verlauf heraus. Die Website richtet ihre Bitte genau an diese Apps: Programme, die einen Verlauf der Zwischenablage anzeigen.

Auf iPhone und iPad können Apps außerdem ein Ablaufdatum für das festlegen, was sie kopieren, und eine Kopie von deinen anderen Geräten fernhalten. Apples [Dokumentation zu UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (auf Englisch) beschreibt beide Möglichkeiten.

## Wo die Markierung nicht reicht

Die Markierung ist eine Gefälligkeit, und sie wirkt nur, wenn die kopierende App sie setzt. Mitarbeitende von 1Password haben im [Community-Forum](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (auf Englisch) bestätigt, dass Passwörter, die du aus der Browsererweiterung kopierst, nicht als vertraulich markiert sind, weil Browser ihren Erweiterungen kaum Kontrolle über die Zwischenablage geben. Im Mai 2025 konnten sie keine Lösung ankündigen. Ihr Rat: aus Quick Access oder der vollständigen App kopieren.

Ein Zwischenablage-Manager kann ein unmarkiertes Passwort nicht von anderem Text unterscheiden, also sichert er es. Zwei Gewohnheiten schließen die Lücke:

- Lass das Feld automatisch oder vom Passwort-Manager ausfüllen, dann erreicht das Passwort die Zwischenablage nie.
- Musst du kopieren, kopiere aus der App des Passwort-Managers.

## Wohin eine Kopie von selbst wandert

Deine Zwischenablage gibt es nicht nur auf dem Gerät, auf dem du kopiert hast. Laut Apples [Dokumentation zu UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (auf Englisch) überträgt die Zwischenablage ihren Inhalt automatisch auf Geräte in der Nähe, die dasselbe iCloud-Konto nutzen, wenn du bei iCloud angemeldet bist. Das ist die [universelle Zwischenablage](https://support.apple.com/de-de/guide/iphone/iph220ea8dca/ios): Sie braucht WLAN, Bluetooth und Handoff, funktioniert bis 10 Meter Abstand und hält die Kopie kurze Zeit verfügbar.

Liest auf dem iPhone eine App ohne dein Zutun, was eine andere App kopiert hat, löst das einen Hinweis aus (iOS 14) oder fragt nach deiner Erlaubnis (iOS 16). [Hat das iPhone einen Verlauf der Zwischenablage?](/de/journal/iphone-clipboard-history/) erklärt diese Regeln und die Einstellung „Aus anderen Apps einsetzen“.

Auf dem Mac führt Spotlight seit macOS 26 einen Verlauf der Zwischenablage. Apples [Anleitung](https://support.apple.com/de-de/guide/mac-help/mchl40d5b86b/mac) warnt: „In der Zwischenablage können sensible Daten angezeigt werden.“ Unter macOS 27 legst du in den [Einstellungen für Spotlight](https://support.apple.com/de-de/guide/mac-help/mchl54d95e8a/mac) fest, ob der Verlauf 30 Minuten, 8 Stunden oder 7 Tage verfügbar bleibt, oder löschst ihn. [So findest du den Verlauf der Zwischenablage auf dem Mac](/de/journal/mac-clipboard-history/) erklärt das ausführlich.

## Kartennummern sind die andere Hälfte des Risikos

Passwort-Manager markieren Passwörter. Eine Kartennummer, die du aus einer Banking-App, einer E-Mail oder einer Notiz kopierst, markiert niemand, also behält ein Zwischenablage-Manager sie wie jeden anderen Text. Ein sorgfältiger Zwischenablage-Manager kann das Muster einer Kartennummer erkennen und anbieten, den Clip nach kurzer Zeit zu löschen. Kann er das nicht, lösch den Clip selbst, sobald du ihn eingesetzt hast.

## Was Clippet macht

[Clippet](/de/apps/clippet/), unsere Zwischenablage-App für iPhone, iPad und Mac, ist mit diesen Prüfpunkten im Kopf entstanden:

- **Markierte Kopien:** Kopien, die Passwort-Manager als privat markieren, überspringt Clippet, bevor etwas gelesen wird.
- **Kartennummern:** Eine kopierte Zahlungskartennummer wird markiert, und Clippet bietet an, diesen Clip nach 30 Minuten oder zu einer anderen Zeit deiner Wahl zu löschen. Jeder Clip kann sich nach 15 Minuten, einer Stunde, einem Tag oder an einem Datum selbst löschen.
- **Speicherort:** Die Clips bleiben auf deinen Geräten und werden nur über dein eigenes, privates iCloud synchronisiert, das Lagerland Apps nicht lesen kann. Die iCloud-Synchronisierung lässt sich ausschalten.
- **Daten:** Das Etikett im App Store lautet „Keine Daten erfasst“, und die App hat kein Konto, keine Werbung, keine Analyse-Tools und keinen Code von Drittanbietern.
- **Sperre:** Die App-Sperre schützt Clippet mit Face ID, Touch ID, Optic ID oder deinem Code, und ist sie an, zeigen die Widgets keine Clips.
- **Backups:** Backup-Dateien sind nicht verschlüsselt, deshalb bleiben Clips mit einer Kartennummer draußen.
- **Links:** Sicherst du einen Link, holt Clippet Titel und Bild von dieser Website; schalte „Link-Vorschauen laden“ aus, dann nimmt Clippet nie Kontakt zu ihr auf.

Clippet ist weder ein Passwort-Manager noch ein verschlüsselter Tresor, und es verschlüsselt deine Clips nicht selbst. Eine Kopie, die ein Passwort-Manager nicht markiert, wird wie jede andere gesichert. Lass Passwörter also, wo sie hingehören, und kopiere sie aus der App des Passwort-Managers.

Wie Clippet beim Datenschutz neben anderen Zwischenablage-Apps abschneidet, zeigen die Vergleiche mit [Paste](/de/alternatives/paste-app/), [Maccy](/de/alternatives/maccy/), [Pastebot](/de/alternatives/pastebot/) und [Raycast](/de/alternatives/raycast/).
