---
lang: nl
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /nl/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Is een klembordmanager veilig? Wachtwoorden, kaartnummers en wat een klembordgeschiedenis bewaart"
seo:
  title: "Veilige klembordmanager: wachtwoorden en kaartnummers"
  description: "Een klembordmanager bewaart wat je kopieert, ook wachtwoorden die hij niet overslaat. Hoe veilig dat is, waar het misgaat en zes dingen om te checken."
  keywords:
    - "klembord manager veilig"
    - "wachtwoord kopieren iphone"
    - "klembordgeschiedenis wissen"
    - "klembord macbook wissen"
    - "nspasteboard concealed type"
lede: "Een klembordmanager is er om te bewaren wat je kopieert, en soms kopieer je een wachtwoord of een kaartnummer. Of dat veilig is, hangt af van wat de app overslaat, waar de app de rest bewaart en wie de app kan openen. Dit artikel legt uit hoe wachtwoordmanagers hun kopieën markeren, waar die markering tekortschiet en welke zes dingen je controleert voordat je een app alles laat bewaren."
quick_answer: "Een klembordmanager is zo veilig als wat hij overslaat, waar hij je kopieën bewaart en wie hem kan openen. Wachtwoordmanagers op de Mac markeren de wachtwoorden die ze kopiëren met een gedeelde markering, op nspasteboard.org beschreven als org.nspasteboard.ConcealedType, en een klembordmanager die zich aan de afspraak houdt, slaat elke kopie met die markering over. De markering werkt alleen als ze is gezet: medewerkers van 1Password hebben op hun communityforum bevestigd dat wachtwoorden die je uit hun browserextensie kopieert die markering niet krijgen, dus een klembordmanager kan ze bewaren. Controleer zes dingen voordat je er een vertrouwt: of hij gemarkeerde kopieën overslaat, waar hij je knipsels bewaart en synchroniseert, of zijn privacylabel in de App Store zegt dat hij gegevens verzamelt, of je hem kunt vergrendelen, of gevoelige knipsels zichzelf kunnen verwijderen en of zijn back-ups gevoelige knipsels bevatten. Kopieer wachtwoorden daarna vanuit de app van de wachtwoordmanager in plaats van een browserextensie, of laat ‘Vul automatisch in’ ze invullen, zodat ze nooit op het klembord komen."
excerpt: "Hoe wachtwoordmanagers kopieën als vertrouwelijk markeren, waarom een wachtwoord uit een browserextensie toch in je klembordgeschiedenis kan belanden, wat het universele klembord met een kopie doet en zes checks voordat je een klembordmanager wachtwoorden en kaartnummers toevertrouwt."
faq:
  - q: "Is een klembordmanager veilig om te gebruiken?"
    a: "Dat kan. Een klembordmanager bewaart alles wat je kopieert, dus controleer wat hij overslaat (kopieën die wachtwoordmanagers als vertrouwelijk markeren), waar hij je knipsels bewaart en synchroniseert, of hij gegevens verzamelt, of je hem kunt vergrendelen en of gevoelige knipsels zichzelf kunnen verwijderen. Een app die knipsels op je apparaten en in je eigen iCloud bewaart, geen account of analysecode heeft en gemarkeerde kopieën overslaat, houdt het risico dicht bij dat van het klembord zelf."
  - q: "Bewaren klembordmanagers wachtwoorden?"
    a: "Alleen als de kopie niet gemarkeerd is. Wachtwoordmanagers markeren de wachtwoorden die ze kopiëren met een markering die op nspasteboard.org is beschreven (org.nspasteboard.ConcealedType), en klembordmanagers die zich aan de afspraak houden, slaan die kopieën over. Een wachtwoord dat zonder markering is gekopieerd, bijvoorbeeld uit een browserextensie die de markering niet kan zetten, kan worden bewaard zoals elke andere tekst."
  - q: "Bewaart de klembordgeschiedenis van Spotlight op de Mac wachtwoorden?"
    a: "De handleiding van Apple zegt niet welke kopieën Spotlight overslaat. Apple waarschuwt dat er gevoelige informatie op het klembord kan staan, en je kunt de geschiedenis wissen vanuit Spotlight. In macOS 27 kun je haar ook wissen in Systeeminstellingen, waar je ook kiest of die 30 minuten, 8 uur of 7 dagen beschikbaar blijft."
  - q: "Is het veilig om een creditcardnummer te kopiëren op de iPhone?"
    a: "De kopie blijft op je klembord tot je iets anders kopieert, en het universele klembord kan die korte tijd plakken op je Apple-apparaten in de buurt. Elke app die je toestemming geeft om het klembord te lezen, kan de kopie lezen. Bewaart een klembordmanager het nummer, dan blijft het daar staan tot je het verwijdert, dus gebruik er een die kaartnummers herkent en aanbiedt ze te verwijderen, of verwijder het knipsel zelf nadat je het hebt geplakt."
  - q: "Kunnen andere apps mijn klembord op de iPhone zien?"
    a: "Niet zonder dat je het merkt. Sinds iOS 14 toont het systeem een melding als een app zonder jouw actie iets leest dat een andere app heeft gekopieerd, en sinds iOS 16 vraagt het eerst om je toestemming, tenzij je ‘Plak uit andere apps’ voor die app in Instellingen op ‘Sta toe’ hebt gezet."
  - q: "Kan ik een klembordmanager gebruiken als ik al een wachtwoordmanager heb?"
    a: "Ja, als de klembordmanager de kopieën overslaat die je wachtwoordmanager als vertrouwelijk markeert. Kopieer wachtwoorden vanuit de eigen app of het menu van de wachtwoordmanager in plaats van een browserextensie, of laat ‘Vul automatisch in’ ze invullen, zodat ze nooit op het klembord komen. Bewaar wachtwoorden in de wachtwoordmanager: een klembordmanager is niet gemaakt om ze te bewaren."
mentioned_apps:
  - clippet
read_time: "5 min lezen"
---

Een klembordmanager is zo veilig als wat hij overslaat, waar hij de rest bewaart en wie hem kan openen. De markering die wachtwoordmanagers op hun kopieën zetten, doet het meeste werk, maar helpt alleen als ze er is.

## Zes dingen die je controleert voordat je een klembordmanager vertrouwt

| Check | Waarom het ertoe doet | Een goed antwoord |
|---|---|---|
| Slaat hij gemarkeerde kopieën over? | Wachtwoordmanagers markeren de wachtwoorden die ze kopiëren | Hij slaat kopieën die als vertrouwelijk, tijdelijk of automatisch gegenereerd zijn gemarkeerd over, voordat hij ze leest |
| Waar bewaart en synchroniseert hij knipsels? | Je geschiedenis is een overzicht van alles wat je hebt gekopieerd | Op je apparaten, en alleen gesynchroniseerd via je eigen iCloud, nooit via de server van de ontwikkelaar |
| Wat staat er in zijn privacylabel? | Analysecode en accounts sturen gegevens naar elders | ‘Er worden geen gegevens verzameld’ in de App Store, en geen account om aan te maken |
| Kun je hem vergrendelen? | Wie je ontgrendelde telefoon vasthoudt, kan door je geschiedenis scrollen | Een vergrendeling met Face ID, Touch ID of je toegangscode |
| Kunnen gevoelige knipsels zichzelf verwijderen? | Een kaartnummer hoort niet maandenlang in je geschiedenis te staan | Een timer per knipsel, of een aanbod om het knipsel te verwijderen als er een kaartnummer in staat |
| Wat komt er in zijn back-ups? | Een back-upbestand kan overal naartoe worden gekopieerd | Gevoelige knipsels blijven erbuiten, of de back-up is versleuteld |

## Hoe wachtwoordmanagers een kopie als privé markeren

Op de Mac hebben apps een paar extra labels afgesproken die ze kunnen meegeven aan wat ze op het klembord zetten. Ze staan beschreven op [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (in het Engels):

| Markering | Betekenis volgens de site |
|---|---|
| `org.nspasteboard.ConcealedType` | Inhoud die als vertrouwelijk moet worden behandeld |
| `org.nspasteboard.TransientType` | Inhoud die maar heel even op het klembord staat |
| `org.nspasteboard.AutoGeneratedType` | Inhoud die een app zelf heeft gegenereerd en die de gebruiker niet bewust heeft gekopieerd |

Een wachtwoordmanager zet de eerste markering als je een wachtwoord kopieert. Een klembordmanager die zich aan de afspraak houdt, ziet de markering en laat de kopie uit je geschiedenis. De site richt dat verzoek precies aan zulke apps: software die een geschiedenis van de klembordinhoud toont.

Op iPhone en iPad kunnen apps ook een vervaltijd instellen voor wat ze kopiëren, en ervoor kiezen een kopie niet naar je andere apparaten te laten gaan. Apples [documentatie over UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in het Engels) beschrijft beide opties.

## Waar de markering tekortschiet

De markering is een beleefdheid, en ze werkt alleen als de app die kopieert haar zet. Medewerkers van 1Password bevestigden op [hun communityforum](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (in het Engels) dat wachtwoorden die je uit hun browserextensie kopieert niet als verborgen worden gemarkeerd, omdat browsers extensies weinig controle over het klembord geven, en in mei 2025 hadden ze nog geen oplossing aan te kondigen. Hun advies was om in plaats daarvan te kopiëren vanuit Quick Access of de volledige app.

Een klembordmanager kan een ongemarkeerd wachtwoord niet onderscheiden van andere tekst, dus bewaart hij het. Twee gewoonten dichten dat gat:

- Laat ‘Vul automatisch in’ of de wachtwoordmanager het veld invullen, zodat het wachtwoord nooit op het klembord komt.
- Moet je toch kopiëren, kopieer dan vanuit de eigen app van de wachtwoordmanager.

## Waar een kopie uit zichzelf naartoe gaat

Je klembord staat niet alleen op het apparaat waarop je kopieerde. Volgens Apples [documentatie over UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in het Engels) gaat de inhoud van het klembord, als je bij iCloud bent ingelogd, automatisch naar apparaten in de buurt die hetzelfde iCloud-account gebruiken. Dat is het [universele klembord](https://support.apple.com/nl-nl/guide/iphone/iph220ea8dca/ios): het heeft wifi, Bluetooth en Handoff nodig, werkt binnen 10 meter en houdt de kopie korte tijd beschikbaar.

Op de iPhone levert een app die zonder jouw actie de kopie van een andere app leest een melding op (iOS 14) of een vraag om toestemming (iOS 16). [Klembord op je iPhone bekijken](/nl/journal/iphone-clipboard-history/) legt die regels uit, en ook de instelling ‘Plak uit andere apps’.

Op de Mac houdt Spotlight sinds macOS 26 een klembordgeschiedenis bij. Apples [handleiding](https://support.apple.com/nl-nl/guide/mac-help/mchl40d5b86b/mac) waarschuwt: “Het is mogelijk dat er gevoelige informatie op het klembord wordt weergegeven.” In macOS 27 houd je in de [instellingen van Spotlight](https://support.apple.com/nl-nl/guide/mac-help/mchl54d95e8a/mac) die geschiedenis 30 minuten, 8 uur of 7 dagen beschikbaar, of wis je haar. [Je klembordgeschiedenis bekijken op de Mac](/nl/journal/mac-clipboard-history/) behandelt dat uitgebreid.

## Kaartnummers zijn de andere helft van het risico

Wachtwoordmanagers markeren wachtwoorden. Niets markeert een kaartnummer dat je kopieert uit een bankapp, een e-mail of een notitie, dus een klembordmanager bewaart het zoals elke andere tekst. Een zorgvuldige klembordmanager kan het patroon van een kaartnummer herkennen en aanbieden het knipsel na korte tijd te verwijderen. Doet hij dat niet, verwijder het knipsel dan zelf zodra je het hebt geplakt.

## Wat Clippet doet

[Clippet](/nl/apps/clippet/), onze klembordapp voor iPhone, iPad en Mac, is met deze checks in gedachten gebouwd:

- Kopieën die wachtwoordmanagers als privé markeren, slaat Clippet over voordat er iets wordt gelezen.
- Bij een gekopieerd nummer van een betaalkaart biedt Clippet aan dat knipsel na 30 minuten te verwijderen, of op een ander moment dat je instelt. Elk knipsel kun je zichzelf laten verwijderen na 15 minuten, een uur, een dag of op een datum.
- Knipsels blijven op je apparaten en synchroniseren alleen via je eigen privé-iCloud, die Lagerland Apps niet kan lezen. iCloud-synchronisatie kun je uitzetten.
- Het privacylabel in de App Store zegt ‘Er worden geen gegevens verzameld’, en de app heeft geen account, reclame, analysecode of code van derden.
- Appvergrendeling zet Clippet achter Face ID, Touch ID, Optic ID of je toegangscode, en met Appvergrendeling aan tonen de widgets geen knipsels.
- Back-upbestanden zijn niet versleuteld, dus knipsels met een kaartnummer blijven erbuiten.
- Bewaar je een link, dan haalt Clippet de titel en afbeelding van die website op; zet ‘Haal linkvoorbeelden op’ uit en Clippet benadert die website nooit.

Clippet is geen wachtwoordmanager of versleutelde kluis en versleutelt je knipsels niet zelf. Een kopie die een wachtwoordmanager niet markeert, wordt bewaard zoals elke andere, dus bewaar wachtwoorden waar ze thuishoren en kopieer ze vanuit de app van de wachtwoordmanager.

Wil je de privacy van Clippet vergelijken met andere klembordapps, bekijk dan [Paste](/nl/alternatives/paste-app/), [Maccy](/nl/alternatives/maccy/), [Pastebot](/nl/alternatives/pastebot/) en [Raycast](/nl/alternatives/raycast/).
