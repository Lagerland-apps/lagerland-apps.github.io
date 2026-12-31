---
lang: it
layout: journal
slug: fitting-a-whole-war-on-a-phone-screen
ref: /journal/fitting-a-whole-war-on-a-phone-screen/
permalink: /it/journal/fitting-a-whole-war-on-a-phone-screen/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Un’intera guerra sullo schermo di un telefono: come è progettato Sabres & Rails"
seo:
  title: "Come si progetta un gioco di strategia per iPhone e iPad"
  description: "Come Sabres & Rails fa stare una guerra intera su un telefono: 25 territori, turni mese per mese, un comando per unità e due giocatori su uno schermo."
  keywords:
    - "miglior gioco di strategia mobile"
    - "giochi per due sullo stesso telefono"
    - "giochi in due stesso telefono"
    - "giochi strategia ipad"
    - "giochi di guerra iphone"
    - "sabres and rails"
lede: "Una guerra è lunga, lo schermo di un telefono è piccolo e spesso a un gioco restano solo pochi minuti liberi. Sabres & Rails doveva fare i conti con tutte e tre le cose. Questo articolo ne ripercorre il progetto: una mappa da giocare una mossa alla volta, battaglie con un comando per ogni tipo di unità, un modo per saltare del tutto le battaglie e uno schermo diviso per giocare in due."
quick_answer: "Sabres & Rails fa stare un’intera guerra di secessione americana su un iPhone o un iPad dividendola in due livelli e lasciandoti fermare dopo qualsiasi mossa. Il primo livello è una mappa degli Stati Uniti in 25 territori, ricavati dai confini attuali degli Stati e uniti tra loro, dove l’Unione e la Confederazione giocano a turni, mese dopo mese, da gennaio dell’anno di inizio che scegli: 1861, 1862, 1863 o 1864. Il gioco salva dopo ogni mossa, quindi una guerra si gioca anche a brevi riprese e si riprende esattamente da dove l’avevi lasciata. Il secondo livello si apre quando due armate si incontrano in modalità Arcade: una battaglia in tempo reale su uno dei cinque campi di battaglia, dove ogni tipo di unità ha il suo comando. Tieni premuto per puntare i cannoni e rilascia per sparare, trascina per far marciare la fanteria e tocca per sparare una scarica, trascina per guidare la cavalleria e tocca per menare una sciabolata. La modalità Strategia salta il campo di battaglia e calcola ogni risultato sulla mappa, e le rapine ai treni e gli assalti ai forti si possono impostare su Automatico. Due giocatori possono condividere un solo dispositivo: si alternano sulla mappa e combattono la stessa battaglia nello stesso momento, su schermo diviso."
excerpt: "Il progetto di Sabres & Rails: una mappa di 25 territori giocata mese per mese e salvata dopo ogni mossa, battaglie in tempo reale con un comando per ogni tipo di unità, la modalità Strategia e le scene su Automatico per chi vuole restare al tavolo delle mappe, uno schermo diviso per due giocatori e un tutorial che è una partita a sé."
faq:
  - q: "Posso interrompere una guerra a metà e riprenderla più tardi?"
    a: "Sì. Sabres & Rails salva dopo ogni mossa, quindi puoi chiuderlo a metà campagna e riprendere esattamente da dove avevi interrotto. Si gioca offline, così una guerra può andare avanti tra un volo e un viaggio in treno."
  - q: "Devo per forza combattere le battaglie in tempo reale?"
    a: "No. Nella preparazione scegli Strategia invece di Arcade e tutta la guerra si gioca sulla mappa, con il risultato di ogni battaglia calcolato per te. Anche le rapine ai treni e gli assalti ai forti si possono impostare su Automatico, separatamente."
  - q: "Come funzionano i comandi touch in battaglia?"
    a: "Tocca un fante, un cavaliere o un cannone per comandarne il gruppo. Trascina per spostare i cannoni in alto e in basso, tieni premuto per riempire l’indicatore della gittata e rilascia per sparare. Trascina per far marciare la fanteria e tocca per sparare una scarica. Trascina per guidare la cavalleria e lanciarla al galoppo, poi tocca per menare una sciabolata. Nella prima battaglia di una partita i comandi compaiono sullo schermo."
  - q: "Come si gioca in due su un solo iPhone o iPad?"
    a: "Nella preparazione imposta entrambi gli schieramenti su Umano. Sulla mappa giocate a turni e vi passate il dispositivo quando il gioco lo chiede. Quando le vostre armate si incontrano in modalità Arcade, combattete la stessa battaglia nello stesso momento su schermo diviso, l’Unione sulla metà sinistra e la Confederazione sulla destra, ognuno con i propri comandi. Non si gioca online."
  - q: "La mappa di Sabres & Rails è fedele alla storia?"
    a: "È una rilettura della guerra in chiave di gioco, non una simulazione storica. I 25 territori sono ricavati dai confini attuali degli Stati e uniti in territori di gioco, e ogni anno di inizio segue solo a grandi linee il fronte di quel gennaio."
  - q: "Come insegna a giocare Sabres & Rails?"
    a: "Con un tutorial guidato che è una breve partita a sé. Il tuo Capitano spiega ogni passaggio: spostare un’armata, prendere possesso di un territorio, combattere una battaglia, viaggiare in treno e il treno dell’oro. Non tocca mai la tua guerra salvata ed è gratuito dall’inizio alla fine."
mentioned_apps:
  - sabres-and-rails
read_time: "6 min di lettura"
---

[Sabres & Rails](/it/apps/sabres-and-rails/) è nato da un’idea: quando due armate si incontrano sulla mappa, devi essere sul campo con loro, a puntare i cannoni e a scegliere il momento della carica, e la mappa deve fare i conti con il risultato che ottieni lì. Per farlo funzionare su un iPhone bisognava risolvere diversi problemi insieme. La tabella li riassume, e le sezioni che seguono li affrontano uno per uno.

## I problemi, e cosa fa il gioco per risolverli

| Il problema | Cosa fa Sabres & Rails |
|---|---|
| Una guerra è lunga, e quasi tutte le sessioni di gioco sono brevi | I turni procedono mese per mese, uno schieramento alla volta, e il gioco salva dopo ogni mossa |
| Un continente è grande, e lo schermo è piccolo | 25 territori da ingrandire avvicinando due dita e da esplorare trascinando, in orizzontale |
| Le battaglie chiedono un controllo preciso sotto il pollice | Ogni tipo di unità ha il suo comando: tieni premuto e rilascia, trascina e tocca |
| Non tutti vogliono l’azione | La modalità Strategia gioca la guerra sulla mappa; treni e forti si possono impostare su Automatico |
| Due persone, un dispositivo | Turni sulla mappa, poi entrambi i giocatori nella stessa battaglia su schermo diviso |
| I giochi di guerra possono essere difficili da imparare | Un tutorial guidato che è una breve partita a sé, e i comandi sullo schermo nella prima battaglia |

## Una guerra che puoi lasciare dopo qualsiasi mossa

Ogni guerra comincia a gennaio dell’anno che scegli, il 1861, il 1862, il 1863 o il 1864, e ogni schieramento tiene più o meno quello che teneva allora. L’Unione e la Confederazione giocano a turni, mese dopo mese, finché una delle due non vince. Nel tuo turno muovi le armate, prendi possesso dei territori liberi, attacchi il nemico, viaggi in treno lungo la ferrovia e spendi in nuove armate l’oro che portano i tuoi treni.

Quello che fa stare una guerra lunga su un telefono è il salvataggio. Il gioco salva dopo ogni mossa, quindi puoi fermarti a metà campagna e riprendere esattamente da dove avevi interrotto, e si gioca offline, così una guerra può continuare tra un tragitto e un volo. Aiutano anche gli anni di inizio: partire dal 1863 ti porta in una guerra più avanzata, con un altro fronte, senza dover giocare i primi due anni per arrivarci.

La mappa è una rilettura del paese in chiave di gioco. I suoi 25 territori sono ricavati dai confini attuali degli Stati e uniti in territori di gioco, e ogni anno di inizio segue solo a grandi linee il fronte di quel gennaio. [Perché le ferrovie contarono nella guerra di secessione americana](/it/journal/why-railroads-mattered-in-the-civil-war/) racconta la storia dietro le linee ferroviarie della mappa.

## Un comando per ogni unità sul campo di battaglia

In modalità Arcade, quando due armate si incontrano si apre una battaglia sul campo di quel territorio. I campi sono cinque: il passaggio di un fiume, un bayou, un passo di montagna, un burrone nella prateria e i campi coltivati. Ognuno ha il suo terreno. L’acqua e i dirupi inghiottono i soldati, il fango e la palude li rallentano, e i tuoi stessi cannoni possono far crollare il ponte che volevi attraversare.

Ogni schieramento scende in campo con cannoni, fanteria e cavalleria, e ognuno ha il suo comando:

- I cannoni si spostano in alto e in basso trascinandoli; tieni il dito premuto per riempire l’indicatore della gittata e rilascia per sparare. Hanno nove colpi, e una palla può spezzare un ponte.
- La fanteria marcia quando la trascini e spara una scarica quando tocchi.
- La cavalleria si guida e si lancia al galoppo trascinando, e con un tocco mena una sciabolata.

Tocca un fante, un cavaliere o un cannone per prendere il comando del suo gruppo. Una battaglia finisce quando a uno schieramento non resta più nessuno sul campo, oppure quando un comandante ordina la ritirata, e il risultato torna sulla mappa. La prima battaglia di ogni partita comincia con i comandi sullo schermo, così nessuno deve ricordarli da un manuale.

## Restare al tavolo delle mappe

Non tutti vogliono combattere in tempo reale, e qualcuno non può farlo. La modalità Strategia gioca tutta la guerra sulla mappa e calcola per te il risultato di ogni battaglia. Rapinare un treno dell’oro nemico e assaltare un forte sono, in modalità Arcade, scene d’azione a sé: corri sui tetti di un treno contro il tempo, oppure combatti sugli spalti di un forte fino alla sua bandiera. Entrambe si possono impostare su Automatico quando prepari la partita.

La modalità Strategia conta anche per l’accessibilità. VoiceOver legge la mappa, ogni territorio e ogni armata, i menu e i comandi di battaglia, ma il campo di battaglia in tempo reale non si può giocare con VoiceOver, quindi chi usa VoiceOver gioca tutta la guerra con la modalità Strategia. Il testo si ingrandisce con Dynamic Type, l’opzione “Riduci movimento” viene rispettata, e il feedback aptico e lo scuotimento dello schermo si possono disattivare in Impostazioni.

## Due giocatori, uno schermo

Affida a un amico l’altro schieramento. Sulla mappa giocate a turni e vi passate il dispositivo quando il gioco lo chiede. Quando le vostre armate si incontrano in modalità Arcade, combattete la stessa battaglia nello stesso momento: l’Unione sulla metà sinistra dello schermo, la Confederazione sulla destra, ognuno con i propri comandi. Non si gioca online. Il gioco è pensato per due persone sedute una accanto all’altra.

Contro il computer scegli il suo grado: Caporale, Sergente o Capitano. Il grado decide quanto il computer gioca duro sulla mappa e quanto in fretta reagiscono le sue truppe in battaglia. Affida entrambi gli schieramenti al computer e lo guardi giocare contro sé stesso.

## Imparare giocando

Il tutorial guidato è una breve partita a sé. Il tuo Capitano spiega ogni passaggio quando arriva il momento: spostare un’armata, prendere possesso di un territorio, combattere una battaglia, viaggiare in treno e il treno dell’oro. Non tocca mai la tua guerra salvata ed è gratuito dall’inizio alla fine.

La parte gratuita del gioco segue la stessa idea. Ogni guerra è gratis per i primi tre mesi del calendario di gioco, con qualsiasi anno di inizio e in entrambe le modalità, contro il computer o contro un amico. Quando arriva aprile dell’anno di inizio, la guerra viene salvata e ti aspetta, e un solo acquisto, “Tutta la guerra”, la fa proseguire fino alla fine, insieme a tutte le guerre successive.

## Dove andare dopo

Se lo stai confrontando con altri giochi sulla mappa, [Sabres & Rails o RISK: Global Domination](/alternatives/risk-global-domination/){: hreflang="en"} (in inglese) e [Sabres & Rails o The Battle of Polytopia](/it/alternatives/polytopia/) ne ripercorrono le differenze. Per uno sguardo più ampio sul genere, leggi [giochi di strategia a turni offline per iPhone senza pubblicità](/it/journal/offline-strategy-games-iphone-no-ads/).
