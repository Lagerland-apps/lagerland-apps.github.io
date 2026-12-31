---
lang: nl
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /nl/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Klembord op je iPhone bekijken: waarom er geen geschiedenis is en wat wel werkt"
seo:
  title: "Klembord op iPhone bekijken: waarom er geen geschiedenis is"
  description: "Je klembord op de iPhone bekijken: er staat één kopie in, en iOS laat geen app op de achtergrond bewaren. Waarom, ‘Sta plakken toe’ en wat wel werkt."
  keywords:
    - "klembord iphone bekijken"
    - "klembord iphone terughalen"
    - "klembord iphone openen"
    - "klembordgeschiedenis iphone"
    - "sta plakken toe"
    - "sta plakken toe melding"
lede: "Kopieer een telefoonnummer, kopieer daarna een adres, en het telefoonnummer is weg. De iPhone heeft geen ingebouwde klembordgeschiedenis, en dat een klembordapp er niet gewoon op de achtergrond een voor je bijhoudt, komt door twee regels die Apple bewust zo heeft gemaakt. Dit artikel legt beide regels uit, de instelling waarmee de vraag ‘Sta plakken toe’ verdwijnt, en de vier manieren waarop een app toch kan verzamelen wat je kopieert."
quick_answer: "Op je iPhone zie je alleen je laatste kopie: het klembord bevat één kopie tegelijk, elke nieuwe kopie vervangt de vorige, en iOS 26 heeft geen scherm met eerdere kopieën. Een klembordapp kan dat niet oplossen door op de achtergrond mee te kijken, om twee redenen die Apple documenteert. Een app die je verlaat, gaat naar de achtergrond en wordt daarna stilgezet, dus die draait niet als je kopieert. En sinds iOS 14 toont het systeem een melding als een app zonder jouw actie iets leest dat een andere app heeft gekopieerd; sinds iOS 16 vraagt het eerst om je toestemming. Wat wel werkt: open de klembordapp nadat je iets hebt gekopieerd, dan bewaart die je nieuwste kopie, en zet ‘Plak uit andere apps’ voor die app in Instellingen op ‘Sta toe’, zodat iOS het niet meer vraagt. Iets via het deelmenu naar de app sturen, op een widgetknop tikken of op de bewaarknop van een klembordtoetsenbord tikken bewaart ook een kopie, zonder dat je de app opent. Een Mac werkt anders: Spotlight toont je klembordgeschiedenis sinds macOS 26, en klembordapps op de Mac bewaren elke kopie op de achtergrond."
excerpt: "Waarom de iPhone één kopie tegelijk bewaart, de twee regels van Apple die klembordapps verhinderen om op de achtergrond te bewaren, de instelling ‘Plak uit andere apps’ en de vier manieren om op de iPhone toch een klembordgeschiedenis op te bouwen."
faq:
  - q: "Heeft de iPhone een klembordgeschiedenis?"
    a: "Nee. Het klembord van de iPhone bevat één kopie tegelijk, en elke nieuwe kopie vervangt de vorige. iOS 26 heeft geen ingebouwde lijst met eerdere kopieën. Voor een geschiedenis heb je een klembordapp nodig, en op de iPhone bewaart die app een kopie als je de app opent of er iets naartoe stuurt, omdat iOS apps het klembord niet op de achtergrond laat lezen."
  - q: "Hoe zie ik wat ik eerder op mijn iPhone heb gekopieerd?"
    a: "Alleen je laatste kopie staat er nog: tik in een tekstveld en kies ‘Plak’ om die te zien. Wat je daarvoor kopieerde, is vervangen, tenzij een klembordapp het op dat moment heeft bewaard. Vanaf dan houdt een klembordapp elke kopie bij die het bewaart, dus open de app nadat je iets hebt gekopieerd dat je later nog nodig hebt, of stel de app in om te bewaren zonder te vragen."
  - q: "Waarom krijg ik op mijn iPhone de vraag ‘Sta plakken toe’?"
    a: "Sinds iOS 16 vraagt iOS om je toestemming als een app iets leest dat een andere app heeft gekopieerd, tenzij je het plakken zelf begon, bijvoorbeeld door op ‘Plak’ of op een plakknop van het systeem te tikken. Apple heeft dat toegevoegd zodat apps je klembord niet ongemerkt kunnen lezen. Sinds iOS 14 toonde het systeem al een melding als dat gebeurde."
  - q: "Hoe zet ik de vraag ‘Sta plakken toe’ uit voor één app?"
    a: "Open Instellingen, zoek de app op en zet ‘Plak uit andere apps’ op ‘Sta toe’. De opties zijn ‘Vraag’, ‘Weiger’ en ‘Sta toe’. Met ‘Sta toe’ leest die app wat je in andere apps kopieerde zonder het elke keer te vragen; ‘Weiger’ blokkeert het. Kies ‘Sta toe’ alleen voor een app die je vertrouwt met alles wat je kopieert."
  - q: "Kan een klembordapp op de iPhone mijn kopieën op de achtergrond bewaren?"
    a: "Nee. Als je een app verlaat, zet iOS die naar de achtergrond en daarna stil, dus de app draait niet terwijl je in een andere app kopieert, en de kopie van een andere app lezen zonder jouw actie levert een melding of een vraag op. Op de iPhone bewaart een klembordapp als je die opent, of als je er een kopie naartoe stuurt via het deelmenu, een widget of het toetsenbord van de app. Op een Mac kunnen klembordapps elke kopie op de achtergrond bewaren."
  - q: "Hoe krijg ik het klembord van mijn iPhone op mijn Mac?"
    a: "Met het universele klembord van Apple plak je je laatste kopie op een Mac of iPad in de buurt die met dezelfde Apple Account is ingelogd, met wifi, Bluetooth en Handoff aan en de apparaten binnen 10 meter van elkaar. De kopie blijft maar korte tijd beschikbaar, en het gaat om één item. Wil je een geschiedenis die je later op een ander apparaat terugvindt, gebruik dan een klembordapp die synchroniseert, zoals Clippet via je eigen iCloud."
mentioned_apps:
  - clippet
read_time: "6 min lezen"
---

De iPhone heeft geen klembordgeschiedenis. Het klembord bevat één kopie, en de volgende kopie vervangt die. Zo is iOS ontworpen, en twee regels van iOS zorgen er ook voor dat een klembordapp niet op de achtergrond een geschiedenis voor je kan bijhouden. Hieronder staat wat elke regel doet en wat nog wel werkt.

## Wat het klembord van de iPhone wel en niet kan

| Vraag | Antwoord in iOS 26 | Bron |
|---|---|---|
| Hoeveel kopieën bevat het klembord? | Eén. Een nieuwe kopie vervangt de oude | Apples [documentatie over UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in het Engels) |
| Is er een ingebouwde lijst met eerdere kopieën? | Nee | |
| Kan ik een kopie van mijn iPhone op mijn Mac plakken? | Ja, met het universele klembord, korte tijd en binnen 10 meter | [Apple Support](https://support.apple.com/nl-nl/guide/iphone/iph220ea8dca/ios) |
| Kan een app lezen wat ik in een andere app heb gekopieerd? | Alleen met een melding (iOS 14) of met jouw toestemming (iOS 16), tenzij je het plakken zelf begon | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} en [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (in het Engels) |
| Kan een klembordapp kopieën bewaren terwijl de app dicht is? | Nee | Apples [documentatie over de levenscyclus van apps](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (in het Engels) |
| Heeft de Mac een klembordgeschiedenis? | Ja, in Spotlight sinds macOS 26; macOS 27 bewaart die tot 7 dagen | [Apple Support](https://support.apple.com/nl-nl/guide/mac-help/mchl40d5b86b/mac) |

## Regel één: een app die je verlaat, stopt met draaien

Als je van een app naar een andere overschakelt, zet iOS de eerste app naar de achtergrond en kort daarna stil. Volgens Apples [documentatie over de levenscyclus van apps](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (in het Engels) moet een app op de achtergrond zo weinig mogelijk doen, en het liefst niets. Een stilgezette app voert geen code uit, dus die merkt niet dat je iets in Safari of Mail hebt gekopieerd.

iOS laat apps alleen voor [vastgelegde doelen](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (in het Engels) op de achtergrond doordraaien, zoals audio afspelen of je locatie volgen voor navigatie. Het klembord in de gaten houden hoort daar niet bij. Op de iPhone ziet dus geen enkele klembordapp je kopieën terwijl de app dicht is, hoe die ook gebouwd is.

## Regel twee: de kopie van een andere app lezen vraagt om jouw instemming

Op je klembord staat vaak iets persoonlijks: een wachtwoord, een adres, een bericht dat je net wilde versturen. Apple heeft de toegang in twee stappen beperkt:

- iOS 14 toont een melding als een app iets leest dat een andere app heeft gekopieerd, tenzij jij om het plakken vroeg. Volgens Apples [pagina over UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in het Engels) leidt het systeem dat af uit wat je doet, zoals op een knop van het systeem tikken of op Command-V drukken.
- iOS 16 gaat verder: plakt een app uit zichzelf, dan verschijnt er eerst een melding die om je toestemming vraagt. Apples [pagina over UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (in het Engels) beschrijft dat, en de plakknop van het systeem is de manier om zonder die vraag te plakken.

Die melding is de vraag ‘Sta plakken toe’ die je op je scherm ziet. Ze beschermt je, en ze is ook de reden dat een klembordapp op de iPhone niet ongemerkt kopieën kan bewaren, tenzij jij dat toestaat.

## De instelling waarmee ‘Sta plakken toe’ verdwijnt

Elke app die het klembord leest, krijgt in Instellingen een eigen schakelaar: open Instellingen, zoek de app op en kijk bij ‘Plak uit andere apps’. De opties zijn:

| Optie | Wat er gebeurt |
|---|---|
| Vraag | iOS vraagt het elke keer dat de app iets leest dat een andere app heeft gekopieerd |
| Weiger | De app kan kopieën van andere apps niet lezen |
| Sta toe | De app leest ze zonder het te vragen |

Bij een klembordapp die je vertrouwt, voelt bewaren met ‘Sta toe’ alsof het vanzelf gaat: open de app en je nieuwste kopie staat er al in. Geef ‘Sta toe’ alleen aan apps die je alles toevertrouwt wat je kopieert.

## Vier manieren om op de iPhone toch een klembordgeschiedenis bij te houden

Elke methode hieronder werkt omdat jij de app opent of de kopie zelf aanreikt.

1. Open de app nadat je iets hebt gekopieerd. De app bewaart wat er op het klembord staat zodra die op de voorgrond komt. Staat ‘Plak uit andere apps’ op ‘Sta toe’, dan is dat alles wat je hoeft te doen.
2. Gebruik het deelmenu. Deel een link, foto of bestand vanuit een willekeurige app en kies de klembordapp; die bewaart het item zonder dat je het eerst kopieert.
3. Tik op een widgetknop. Een widget op het beginscherm kan de app net lang genoeg openen om de nieuwste kopie te bewaren.
4. Gebruik een klembordtoetsenbord. Een eigen toetsenbord kan je bewaarde kopieën tonen en in elke app intypen. De meeste klembordtoetsenborden vragen je om ‘Geef volledige toegang’ aan te zetten, waarmee het toetsenbord en de bijbehorende app gegevens kunnen delen; Apples [uitleg over volledige toegang voor eigen toetsenborden](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (in het Engels) somt op wat die schakelaar toestaat. In wachtwoordvelden schakelt iOS altijd over op het systeemtoetsenbord, dus een eigen toetsenbord ziet nooit wat je daar typt.

Op de Mac is dit allemaal niet nodig. macOS laat een klembordapp vanuit de menubalk doordraaien en elke kopie bewaren zodra je die maakt, en macOS 26 kan zelf een korte geschiedenis bijhouden in Spotlight. Over de Mac gaat [je klembordgeschiedenis bekijken op de Mac](/nl/journal/mac-clipboard-history/).

## Hoe Clippet binnen deze regels werkt

[Clippet](/nl/apps/clippet/) is onze klembordapp voor iPhone, iPad en Mac, en de app is rond de regels hierboven gebouwd:

- Op iPhone en iPad bewaart Clippet je nieuwste kopie telkens als je de app opent. Zet ‘Plak uit andere apps’ op ‘Sta toe’ en iOS vraagt er niet meer naar.
- De knop ‘Plak laatste kopie’ van de widget Laatste knipsel en de knop ‘Bewaar’ van het Clippet-toetsenbord bewaren een kopie zonder dat je de bibliotheek opent, en via het deelmenu stuur je alles vanuit elke app naar Clippet.
- Op de Mac bewaart Clippet elke kopie op de achtergrond, ook als het venster dicht is, en iCloud-synchronisatie brengt die knipsels via je eigen iCloud naar je iPhone en iPad.

Clippet bewaart tekst, links, afbeeldingen, video’s, pdf’s, audio, bestanden en code, elk met een voorvertoning, en de kopie van vorige week vind je met één zoekopdracht terug. Op de iPhone kan Clippet geen kopieën bewaren terwijl de app dicht is, omdat geen enkele app dat kan.

Kies je tussen klembordapps, dan staat in de vergelijkingen met [Paste](/nl/alternatives/paste-app/), [Maccy](/nl/alternatives/maccy/), [Pastebot](/nl/alternatives/pastebot/) en [Raycast](/nl/alternatives/raycast/) wanneer welke app de betere keuze is. En voordat je een app alles laat bewaren wat je kopieert, lees je [wat een klembordmanager doet met wachtwoorden en kaartnummers](/nl/journal/clipboard-manager-passwords-privacy/).
