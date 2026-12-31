---
lang: it
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /it/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "iPhone ha una cronologia degli appunti? Perché le app non salvano le copie in background e cosa funziona"
seo:
  title: "Cronologia appunti iPhone: perché manca e cosa funziona"
  description: "Su iPhone gli appunti tengono una copia alla volta e nessuna app salva in background. Il perché, l’opzione “Incolla da altre app” e cosa funziona."
  keywords:
    - "cronologia appunti iphone"
    - "cronologia appunti copiati iphone"
    - "cronologia copia e incolla iphone"
    - "come vedere la cronologia dei copia e incolla su iphone"
    - "appunti copiati iphone"
    - "incolla da altre app iphone"
    - "cosa vuol dire incolla da altre app"
lede: "Copi un numero di telefono, poi un indirizzo, e il numero è sparito. iPhone non ha una cronologia degli appunti, e un’app per gli appunti non può semplicemente restare in background a costruirne una per via di due regole che Apple ha scritto apposta. Qui trovi entrambe le regole, l’impostazione che ferma la richiesta “Consenti di incollare” e i quattro modi in cui un’app può comunque raccogliere ciò che copi."
quick_answer: "No. Gli appunti di iPhone tengono una copia alla volta, e ogni nuova copia sostituisce la precedente; iOS 26 non ha una schermata che elenchi le copie precedenti. Un’app per gli appunti non può rimediare osservando in background, per due motivi che Apple documenta: un’app che lasci passa in background e poi viene sospesa, quindi non è in esecuzione quando copi; e da iOS 14 il sistema ti avvisa quando un’app legge qualcosa copiato da un’altra app senza che tu l’abbia chiesto, mentre da iOS 16 ti chiede prima il permesso. Ecco cosa funziona: apri l’app per gli appunti dopo aver copiato e l’app salva la copia più recente, e in Impostazioni imposta la sua opzione “Incolla da altre app” su Consenti, così iOS smette di chiedere. Anche inviare qualcosa dal menu di condivisione, toccare il pulsante di un widget o toccare Salva in una tastiera per gli appunti salva una copia senza passare dall’app. Sul Mac è diverso: Spotlight mostra la cronologia degli appunti da macOS 26, e le app per gli appunti del Mac salvano ogni copia in background."
excerpt: "Perché iPhone tiene una copia alla volta, le due regole di Apple che impediscono alle app per gli appunti di salvare in background, l’opzione “Incolla da altre app” e i quattro modi per avere comunque una cronologia degli appunti su iPhone."
faq:
  - q: "iPhone ha una cronologia degli appunti?"
    a: "No. Gli appunti di iPhone tengono una copia alla volta, e ogni nuova copia sostituisce la precedente. iOS 26 non ha un elenco integrato delle copie precedenti. Per avere una cronologia ti serve un’app per gli appunti, e su iPhone quell’app salva una copia quando la apri o quando le invii qualcosa, perché iOS non permette alle app di leggere gli appunti in background."
  - q: "Come vedo su iPhone quello che ho copiato prima?"
    a: "Negli appunti c’è solo la tua ultima copia: tocca un campo di testo e scegli Incolla per vederla. Tutto ciò che hai copiato prima è stato sostituito, a meno che un’app per gli appunti non l’abbia salvato in quel momento. Da lì in poi, un’app per gli appunti conserva ogni copia che salva: aprila dopo aver copiato qualcosa che ti servirà più tardi, oppure impostala perché salvi senza chiedere."
  - q: "Perché iPhone mi chiede “Consenti di incollare”?"
    a: "Da iOS 16, iOS ti chiede il permesso quando un’app legge qualcosa copiato da un’altra app, a meno che l’operazione non parta da te, per esempio quando tocchi Incolla o un pulsante Incolla di sistema. Apple l’ha introdotto perché le app non possano leggere i tuoi appunti di nascosto. Da iOS 14 il sistema mostrava già un avviso quando succedeva."
  - q: "Come tolgo la richiesta “Consenti di incollare” per una sola app?"
    a: "Apri Impostazioni, trova l’app e imposta “Incolla da altre app” su Consenti. Le opzioni sono Chiedi, Rifiuta e Consenti. Consenti lascia che quell’app legga ciò che hai copiato in altre app senza chiedere ogni volta; Rifiuta lo impedisce. Scegli Consenti solo per un’app a cui affideresti quello che copi."
  - q: "Un’app per gli appunti può salvare le mie copie in background su iPhone?"
    a: "No. Quando lasci un’app, iOS la porta in background e poi la sospende, quindi non è in esecuzione quando copi in un’altra app, e leggere la copia di un’altra app senza un tuo gesto fa comparire un avviso o una richiesta. Su iPhone un’app per gli appunti salva quando la apri, oppure quando le passi una copia dal menu di condivisione, da un widget o dalla sua tastiera. Sul Mac, le app per gli appunti possono salvare ogni copia in background."
  - q: "Come porto gli appunti di iPhone sul Mac?"
    a: "Gli “Appunti condivisi” di Apple incollano la tua ultima copia su un Mac o un iPad vicino in cui hai eseguito l’accesso con lo stesso Apple Account, con Wi-Fi, Bluetooth e Handoff attivi e i dispositivi entro 10 metri. Tengono la copia solo per poco tempo e trasportano un elemento alla volta. Per una cronologia da ritrovare più tardi su un altro dispositivo, usa un’app per gli appunti che si sincronizza, come Clippet attraverso il tuo iCloud."
mentioned_apps:
  - clippet
read_time: "5 min di lettura"
---

iPhone non ha una cronologia degli appunti. Gli appunti tengono una copia, e la copia successiva la sostituisce. È così che è stato progettato iOS, e due delle sue regole impediscono anche a un’app per gli appunti di tenerti una cronologia in background. Ecco cosa fa ciascuna regola e cosa funziona lo stesso.

## Cosa possono fare gli appunti di iPhone, e cosa no

| Domanda | Risposta su iOS 26 | Fonte |
|---|---|---|
| Quante copie tengono gli appunti? | Una. Una nuova copia sostituisce la vecchia | La [documentazione di Apple su UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in inglese) |
| Esiste un elenco integrato delle copie precedenti? | No | |
| Posso incollare sul Mac una copia fatta su iPhone? | Sì, con gli “Appunti condivisi”, per poco tempo, entro 10 metri | [Supporto Apple](https://support.apple.com/it-it/guide/iphone/iph220ea8dca/ios) |
| Un’app può leggere ciò che ho copiato in un’altra app? | Solo con un avviso (iOS 14) o con il tuo permesso (iOS 16), a meno che l’operazione non parta da te | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in inglese) e [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (in inglese) |
| Un’app per gli appunti può salvare le copie mentre è chiusa? | No | [Managing your app’s life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (in inglese) |
| Il Mac ha una cronologia degli appunti? | Sì, in Spotlight da macOS 26; macOS 27 la conserva fino a 7 giorni | [Supporto Apple](https://support.apple.com/it-it/guide/mac-help/mchl40d5b86b/mac) |

## Prima regola: un’app che lasci smette di funzionare

Quando passi a un’altra app, iOS porta quella che lasci in background e, poco dopo, la sospende. La [documentazione di Apple sul ciclo di vita delle app](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (in inglese) dice che un’app in background deve lavorare il meno possibile, e preferibilmente non fare nulla. Un’app sospesa non esegue codice, quindi non può accorgersi che hai copiato qualcosa in Safari o in Mail.

iOS lascia che un’app resti attiva in background solo per [scopi precisi](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (in inglese), come riprodurre audio o seguire la posizione per la navigazione. Tenere d’occhio gli appunti non è tra questi. Per questo su iPhone nessuna app per gli appunti vede le tue copie mentre è chiusa, comunque sia costruita.

## Seconda regola: leggere la copia di un’altra app richiede il tuo consenso

Negli appunti finiscono spesso cose private: una password, un indirizzo, un messaggio che stavi per inviare. Apple ha ristretto l’accesso in due passaggi:

- **iOS 14** mostra un avviso quando un’app legge qualcosa copiato da un’altra app, a meno che la richiesta di incollare non parta da te. La [pagina di Apple su UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (in inglese) spiega che il sistema capisce la tua intenzione dalle tue azioni, come toccare un controllo fornito dal sistema o premere Comando-V.
- **iOS 16** va oltre: se è l’app a incollare di sua iniziativa, compare un avviso che ti chiede prima il permesso. Lo descrive la [pagina di Apple su UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (in inglese), e il pulsante Incolla di sistema è il modo per incollare senza la richiesta.

Quell’avviso è la domanda “Consenti di incollare” che vedi. Ti protegge, ed è anche il motivo per cui su iPhone un’app per gli appunti non può salvare le copie in silenzio, a meno che tu non glielo permetta.

## L’impostazione che ferma la richiesta “Consenti di incollare”

Ogni app che legge gli appunti ha la sua opzione in Impostazioni: apri Impostazioni, trova l’app e cerca **Incolla da altre app**. Le opzioni sono:

| Opzione | Cosa succede |
|---|---|
| Chiedi | iOS chiede ogni volta che l’app legge qualcosa copiato da un’altra app |
| Rifiuta | L’app non può leggere le copie delle altre app |
| Consenti | L’app le legge senza chiedere |

Per un’app per gli appunti di cui ti fidi, Consenti è l’impostazione che rende il salvataggio quasi automatico: apri l’app e la copia più recente è già lì. Dai Consenti solo alle app a cui affideresti tutto quello che copi.

## Quattro modi per avere comunque una cronologia degli appunti su iPhone

Ognuno dei metodi qui sotto funziona perché sei tu ad aprire l’app o a passarle la copia.

1. **Apri l’app dopo aver copiato.** L’app salva quello che c’è negli appunti quando torna in primo piano. Con “Incolla da altre app” su Consenti, non serve altro.
2. **Usa il menu di condivisione.** Condividi un link, una foto o un file da qualsiasi app e scegli l’app per gli appunti: salva l’elemento senza che tu debba prima copiarlo.
3. **Tocca il pulsante di un widget.** Un widget sulla schermata Home può aprire l’app giusto il tempo di salvare la copia più recente.
4. **Usa una tastiera per gli appunti.** Una tastiera personalizzata può mostrare gli elementi salvati e scriverli in qualsiasi app. La maggior parte delle tastiere per gli appunti ti chiedono di attivare **Consenti accesso completo**, che permette alla tastiera e alla sua app di condividere dati; la [guida di Apple sull’accesso completo delle tastiere](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (in inglese) elenca cosa permette quell’opzione. Nei campi password iOS passa sempre alla tastiera di sistema, quindi una tastiera personalizzata non vede mai quello che scrivi lì.

Sul Mac tutto questo non serve. macOS lascia che un’app per gli appunti resti attiva dalla barra dei menu e salvi ogni copia nel momento in cui la fai, e macOS 26 può conservare da solo una breve cronologia in Spotlight. Il lato Mac è spiegato in [come vedere la cronologia degli appunti sul Mac](/it/journal/mac-clipboard-history/).

## Come funziona Clippet dentro queste regole

[Clippet](/it/apps/clippet/) è la nostra app per gli appunti per iPhone, iPad e Mac, ed è progettata tenendo conto delle regole qui sopra:

- Su iPhone e iPad salva la copia più recente ogni volta che la apri. Imposta “Incolla da altre app” su Consenti e iOS smette di chiedere.
- Il pulsante “Incolla ultima copia” del widget “Ultimo elemento” e il pulsante Salva della Tastiera Clippet salvano una copia senza aprire la libreria, e il menu di condivisione invia qualsiasi cosa a Clippet da qualsiasi app.
- Sul Mac salva ogni copia in background, anche a finestra chiusa, e la Sincronizzazione iCloud porta quegli elementi su iPhone e iPad attraverso il tuo iCloud.

Conserva testi, link, immagini, video, PDF, audio, file e codice, ognuno con un’anteprima, e la copia della settimana scorsa si ritrova con una ricerca. Non può salvare le copie su iPhone mentre è chiusa, perché nessuna app può farlo.

Se stai scegliendo tra più app per gli appunti, i confronti con [Paste](/it/alternatives/paste-app/), [Maccy](/it/alternatives/maccy/), [Pastebot](/it/alternatives/pastebot/) e [Raycast](/it/alternatives/raycast/) dicono in quali casi è meglio ciascuna. E prima di lasciare che un’app conservi tutto quello che copi, leggi [cosa fa un gestore di appunti con password e numeri di carta](/it/journal/clipboard-manager-passwords-privacy/).
