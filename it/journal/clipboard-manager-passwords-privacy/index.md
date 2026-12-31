---
lang: it
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /it/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Un gestore di appunti è sicuro? Password, numeri di carta e cosa conserva una cronologia degli appunti"
seo:
  title: "Password copiata negli appunti: un gestore è sicuro?"
  description: "Una password copiata negli appunti resta nella cronologia di un gestore che non la esclude. Come funziona l’esclusione, dove non basta e cosa controllare."
  keywords:
    - "password copiata negli appunti"
    - "non è sicuro copiare il numero di carta di credito"
    - "come copiare e incollare una password"
    - "appunti privacy"
    - "gestore appunti"
    - "clipboard manager"
lede: "Il compito di un gestore di appunti è conservare ciò che copi, e una parte di ciò che copi è una password o un numero di carta. Che sia sicuro dipende da cosa l’app esclude, da dove conserva il resto e da chi può aprirla. Qui trovi come i gestori di password contrassegnano le loro copie, dove quel contrassegno non basta e sei cose da controllare prima di lasciare che un’app conservi tutto."
quick_answer: "La sicurezza di un gestore di appunti dipende da ciò che esclude, da dove conserva le tue copie e da chi può aprirlo. Sul Mac i gestori di password contrassegnano le password che copiano con un indicatore condiviso, documentato su nspasteboard.org come org.nspasteboard.ConcealedType, e un gestore di appunti fatto bene salta ogni copia che lo porta. L’indicatore funziona solo quando qualcuno lo imposta: lo staff di 1Password ha confermato nel forum della sua community che le password copiate dall’estensione per il browser non lo portano, quindi un gestore di appunti può salvarle. Prima di fidarti, controlla sei cose: che salti le copie contrassegnate, dove conserva e sincronizza i tuoi elementi, se la sua etichetta sulla privacy di App Store dice che raccoglie dati, se puoi bloccarlo, se puoi far eliminare da soli gli elementi sensibili e se i suoi backup contengono elementi sensibili. Poi copia le password dall’app del gestore di password invece che da un’estensione per il browser, oppure lascia che a compilarle sia l’inserimento automatico, così non passano mai dagli appunti."
excerpt: "Come i gestori di password contrassegnano le copie come riservate, perché una password copiata da un’estensione per il browser può finire comunque nella cronologia degli appunti, cosa fanno gli “Appunti condivisi” con una copia e sei controlli prima di affidare password e numeri di carta a un gestore di appunti."
faq:
  - q: "I gestori di appunti sono sicuri?"
    a: "Possono esserlo. Un gestore di appunti conserva tutto ciò che copi, quindi controlla cosa esclude (le copie che i gestori di password contrassegnano come riservate), dove conserva e sincronizza i tuoi elementi, se raccoglie dati, se puoi bloccarlo e se gli elementi sensibili possono eliminarsi da soli. Un’app che conserva gli elementi sui tuoi dispositivi e nel tuo iCloud, senza account né strumenti di analisi, e che salta le copie contrassegnate, tiene il rischio vicino a quello degli appunti stessi."
  - q: "I gestori di appunti salvano le password?"
    a: "Solo se la copia non è contrassegnata. I gestori di password contrassegnano le password che copiano con un indicatore documentato su nspasteboard.org (org.nspasteboard.ConcealedType), e i gestori di appunti fatti bene saltano quelle copie. Una password copiata senza l’indicatore, per esempio da un’estensione per il browser che non può impostarlo, può essere salvata come qualsiasi altro testo."
  - q: "La cronologia degli appunti di Spotlight sul Mac salva le password?"
    a: "La guida di Apple non dice quali copie Spotlight lascia fuori. Avverte che negli appunti potrebbero esserci informazioni sensibili e ti permette di cancellare la cronologia da Spotlight. Su macOS 27 puoi cancellarla anche da Impostazioni di Sistema, dove scegli se conservarla per 30 minuti, 8 ore o 7 giorni."
  - q: "È sicuro copiare il numero della carta di credito su iPhone?"
    a: "La copia resta negli appunti finché non copi qualcos’altro, e gli “Appunti condivisi” possono incollarla per poco tempo sui tuoi dispositivi Apple vicini. Qualsiasi app a cui permetti di leggere gli appunti può leggerla. Se la salva un gestore di appunti, resta lì finché non la elimini: usane uno che riconosce i numeri di carta e propone di eliminarli, oppure elimina tu l’elemento dopo averlo incollato."
  - q: "Le altre app possono vedere i miei appunti su iPhone?"
    a: "Non a tua insaputa. Da iOS 14 il sistema mostra un avviso quando un’app legge qualcosa copiato da un’altra app senza una tua richiesta, e da iOS 16 ti chiede prima il permesso, a meno che tu non abbia impostato “Incolla da altre app” su Consenti per quell’app in Impostazioni."
  - q: "Conviene usare un gestore di appunti se uso un gestore di password?"
    a: "Sì, se il gestore di appunti salta le copie che il tuo gestore di password contrassegna come riservate. Copia le password dall’app o dal menu del gestore di password invece che da un’estensione per il browser, oppure lascia che a compilarle sia l’inserimento automatico, così non arrivano mai negli appunti. Tieni le password nel gestore di password: un gestore di appunti non è fatto per custodirle."
mentioned_apps:
  - clippet
read_time: "5 min di lettura"
---

La sicurezza di un gestore di appunti dipende da ciò che esclude, da dove conserva il resto e da chi può aprirlo. Gran parte del lavoro la fa il contrassegno che i gestori di password mettono sulle loro copie, ma serve solo quando c’è.

## Sei cose da controllare prima di fidarti di un gestore di appunti

| Controllo | Perché conta | Una buona risposta |
|---|---|---|
| Salta le copie contrassegnate? | I gestori di password contrassegnano le password che copiano | Salta le copie contrassegnate come riservate, temporanee o generate automaticamente, prima di leggerle |
| Dove conserva e sincronizza gli elementi? | La tua cronologia è un registro di tutto ciò che hai copiato | Sui tuoi dispositivi, con la sincronizzazione solo attraverso il tuo iCloud, mai sul server dello sviluppatore |
| Cosa dice la sua etichetta sulla privacy? | Strumenti di analisi e account mandano dati altrove | “Dati non raccolti” su App Store, e nessun account da creare |
| Puoi bloccarlo? | Chiunque abbia in mano il tuo telefono sbloccato può scorrere la tua cronologia | Un blocco con Face ID, Touch ID o il codice |
| Gli elementi sensibili possono eliminarsi da soli? | Un numero di carta non dovrebbe restare per mesi nella cronologia | Un timer per ogni elemento, o la proposta di eliminare l’elemento quando contiene un numero di carta |
| Cosa finisce nei suoi backup? | Un file di backup si può copiare ovunque | Elementi sensibili esclusi, oppure backup cifrato |

## Come i gestori di password contrassegnano una copia come privata

Sul Mac le app si sono accordate su alcune etichette in più da aggiungere a ciò che mettono negli appunti. Sono documentate su [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (in inglese):

| Contrassegno | Significato, secondo il sito |
|---|---|
| `org.nspasteboard.ConcealedType` | Contenuto da trattare come riservato |
| `org.nspasteboard.TransientType` | Contenuto che resterà negli appunti solo per un istante |
| `org.nspasteboard.AutoGeneratedType` | Contenuto generato da un’app, che chi usa il Mac non aveva intenzione di copiare |

Quando copi una password, il gestore di password aggiunge il primo contrassegno. Un gestore di appunti che rispetta questa convenzione vede il contrassegno e lascia la copia fuori dalla tua cronologia. Il sito rivolge la sua richiesta proprio a queste app: i programmi che mostrano una cronologia del contenuto degli appunti.

Su iPhone e iPad le app possono anche impostare una scadenza su ciò che copiano, e scegliere di non far arrivare una copia sui tuoi altri dispositivi. La [documentazione di Apple su UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in inglese) descrive entrambe le opzioni.

## Dove il contrassegno non basta

Il contrassegno è una cortesia, e funziona solo quando lo imposta l’app che copia. Lo staff di 1Password ha confermato nel [forum della sua community](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (in inglese) che le password copiate dalla sua estensione per il browser non sono contrassegnate come nascoste, perché i browser danno alle estensioni pochi controlli sugli appunti, e a maggio 2025 non aveva una soluzione da annunciare. Il consiglio era di copiare da Quick Access o dall’app completa.

Un gestore di appunti non sa distinguere una password non contrassegnata da qualsiasi altro testo, quindi la salva. Due abitudini chiudono il buco:

- Lascia che a compilare il campo sia l’inserimento automatico o il gestore di password, così la password non arriva mai negli appunti.
- Quando devi per forza copiare, copia dall’app del gestore di password.

## Dove va una copia da sola

I tuoi appunti non stanno solo sul dispositivo su cui hai copiato. La [documentazione di Apple su UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in inglese) spiega che, quando hai eseguito l’accesso a iCloud, gli appunti trasferiscono automaticamente il loro contenuto ai dispositivi vicini che usano lo stesso account iCloud. Sono gli [“Appunti condivisi”](https://support.apple.com/it-it/guide/iphone/iph220ea8dca/ios): servono Wi-Fi, Bluetooth e Handoff, funzionano entro 10 metri e tengono la copia disponibile per poco tempo.

Su iPhone, un’app che legge la copia di un’altra app senza un tuo gesto fa comparire un avviso (iOS 14) o ti chiede il permesso (iOS 16). [iPhone ha una cronologia degli appunti?](/it/journal/iphone-clipboard-history/) spiega queste regole e l’opzione “Incolla da altre app”.

Sul Mac, Spotlight conserva una cronologia degli appunti da macOS 26. La [guida di Apple](https://support.apple.com/it-it/guide/mac-help/mchl40d5b86b/mac) avverte: “Negli appunti potrebbero essere presenti informazioni sensibili”, e su macOS 27 le [impostazioni di Spotlight](https://support.apple.com/it-it/guide/mac-help/mchl54d95e8a/mac) ti permettono di conservarla per 30 minuti, 8 ore o 7 giorni, oppure di cancellarla. [Come vedere la cronologia degli appunti sul Mac](/it/journal/mac-clipboard-history/) la spiega per intero.

## I numeri di carta sono l’altra metà del rischio

I gestori di password contrassegnano le password. Nessuno contrassegna un numero di carta che copi da un’app della banca, da un’email o da una nota, quindi un gestore di appunti lo conserva come qualsiasi altro testo. Un gestore di appunti fatto con cura può riconoscere lo schema di un numero di carta e proporre di eliminare l’elemento dopo poco tempo. Se non lo fa, elimina tu l’elemento dopo averlo incollato.

## Cosa fa Clippet

[Clippet](/it/apps/clippet/), la nostra app per gli appunti per iPhone, iPad e Mac, è stata progettata con questi controlli in mente:

- Le copie che i gestori di password contrassegnano come private vengono saltate prima che se ne legga qualsiasi cosa.
- Un numero di carta di pagamento copiato viene segnalato, con la proposta di eliminare quell’elemento dopo 30 minuti o dopo un altro intervallo che imposti tu. Qualsiasi elemento può eliminarsi da solo dopo 15 minuti, un’ora, un giorno o in una data.
- Gli elementi restano sui tuoi dispositivi e si sincronizzano solo attraverso il tuo iCloud privato, che Lagerland Apps non può leggere. La Sincronizzazione iCloud si può disattivare.
- L’etichetta di Clippet su App Store dice “Dati non raccolti”, e non ha account, pubblicità, strumenti di analisi o codice di terze parti.
- Blocco app protegge Clippet con Face ID, Touch ID, Optic ID o il codice, e con Blocco app attivo i widget non mostrano elementi.
- I file di backup non sono cifrati, quindi gli elementi che contengono un numero di carta restano fuori.
- Salvare un link scarica da quel sito il suo titolo e la sua immagine; disattiva “Scarica anteprime dei link” e Clippet non lo contatta mai.

Clippet non è un gestore di password né una cassaforte cifrata, e non cifra da sé i tuoi elementi. Una copia che il gestore di password non contrassegna viene salvata come le altre, quindi tieni le password dove devono stare e copiale dall’app del gestore di password.

Per confrontare la sua privacy con quella di altre app per gli appunti, guarda [Paste](/it/alternatives/paste-app/), [Maccy](/it/alternatives/maccy/), [Pastebot](/it/alternatives/pastebot/) e [Raycast](/it/alternatives/raycast/).
