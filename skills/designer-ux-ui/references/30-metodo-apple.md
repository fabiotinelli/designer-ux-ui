# Il metodo Apple, applicato bene

Le Human Interface Guidelines sono un riferimento scelto da chi usa questa skill. Qui c'è una sintesi con parole nostre e il modo di usarla su siti e web app. Per i dettagli apri la pagina originale: cambia spesso.

**Si prende il ragionamento, non l'aspetto.** Un sito che imita iPhone risulta strano su Android e su Windows, e perde la sua identità. Non copiare icone, SF Symbols, schermate o componenti Apple: caratteri e simboli hanno licenze proprie. `font-family: system-ui` va bene, perché usa il carattere del dispositivo.

## Gli otto principi, come domande

| Principio | Da chiedersi sulla schermata |
|---|---|
| Scopo | Qual è la cosa che questa persona è venuta a fare? Si vede per prima? |
| Libertà | Può tornare indietro, saltare, annullare senza perdere lavoro? |
| Responsabilità | Chiediamo solo i dati che servono, e diciamo perché? |
| Familiarità | Funziona come le altre cose che già conosce? Lo stesso elemento si comporta uguale ovunque? |
| Flessibilità | Regge testo ingrandito, tastiera, tocco, schermi diversi, persone diverse? |
| Semplicità | Ogni elemento si guadagna il posto? Semplice non vuol dire vuoto: l'essenziale resta a portata. |
| Cura | Allineamenti, parole, animazioni e casi limite sono rifiniti? |
| Piacere | Che sensazione deve lasciare? Nasce dal funzionare bene, non dalle decorazioni. |

In una revisione usali per spiegare il perché di un problema. In un progetto, quando due principi si scontrano, scegli e scrivi quale hai preferito.

## Cosa cambia nel lavoro

**Annullare è meglio che chiedere conferma.** Per azioni comuni e recuperabili esegui e offri "Annulla". Riserva la finestra di conferma a ciò che è raro e definitivo. Se la mostri sempre, nessuno la legge più.

**L'interruzione è proporzionata.** Stato normale: vicino all'elemento, in silenzio. Problema risolvibile: accanto al punto in cui si risolve. Perdita di dati: allora sì, interrompi. Niente finestre all'apertura.

**Finestre di avviso.** Titolo che dice cosa succede, testo solo se aggiunge qualcosa, al massimo tre pulsanti con verbi precisi. Se si perde qualcosa c'è sempre l'uscita sicura, e il tasto Esc funziona.

**Far scegliere invece di far scrivere.** Precompila, proponi elenchi, accetta incolla e trascina. Mai precompilare una password.

**Contenuto e comandi sono due piani diversi.** I comandi si riconoscono, il contenuto resta protagonista. Per un sito di fotografie: le foto grandi, i comandi pochi e quieti.

**Il layout segue lo spazio, non il dispositivo.** Decidi in base alla larghezza disponibile (`@container`, `@media`), non a "è un iPhone". Con meno spazio si mostra meno, ma nessuna funzione sparisce.

**Il testo può raddoppiare.** Prova al 200%: le righe crescono e gli elementi affiancati vanno uno sotto l'altro, senza tagli.

**Spazio tra i comandi, non solo dimensione.** Obiettivo 44px al tocco. Tra pulsanti con bordo o fondo circa 12px, intorno a icone nude circa 24px.

**Rispetta i bordi del dispositivo**: `viewport-fit=cover` ed `env(safe-area-inset-*)`.

## Il vetro

Apple usa Liquid Glass per lo strato di navigazione e comandi, con parsimonia, e sconsiglia di metterlo nel contenuto. Sul web `backdrop-filter` è solo una sfocatura e non si adatta da sola allo sfondo. Quindi:

- di regola non serve; ammesso su una barra sopra foto o mappe, mai su card e sezioni;
- fondo abbastanza pieno da garantire il contrasto con qualunque immagine sotto;
- versione opaca con `prefers-reduced-transparency` e `prefers-contrast`, e dove l'effetto non è supportato.

## Dove questa skill sceglie diversamente

| Tema | Apple | Qui | Perché |
|---|---|---|---|
| Pulsante di un modulo incompleto | Si attiva quando i dati ci sono | Resta attivo e mostra cosa manca | Sul web un pulsante spento spesso non spiega il motivo, e la tastiera lo salta |
| Messaggi a tempo | Meglio chiusura esplicita | 4-8 secondi solo per conferme non importanti | Se serve leggerlo o agire, resta |
| Dimensione minima del testo | 11pt su iPhone | 16px per leggere, 12px minimo assoluto | Pubblico vario, schermi vari |
| Bersaglio minimo | 28pt | 24px solo come limite di legge, 44px come obiettivo | WCAG è il riferimento verificabile |
| Maiuscole nei pulsanti | Iniziali maiuscole in inglese | Solo la prima | In italiano si scrive così |

Se il progetto è un'**app nativa** per iPhone, iPad o Mac, vince Apple: componenti di sistema, gesti di sistema, Dynamic Type. Se l'app esce anche su Android, lì valgono le regole di Android. Un **sito pubblico** segue la scheda 29.

## Totem, cantiere, magazzino

- Una decisione per schermata, pulsanti molto più grandi di 44px: guanti, fretta, sole.
- Mostra solo le azioni possibili in quel momento.
- Conferma con testo, colore e suono: in un posto rumoroso il suono da solo non basta.
- Torna alla schermata iniziale da solo dopo una pausa, con un avviso prima, senza lasciare dati della persona precedente.
- Correggere un errore deve essere possibile subito, sul posto.

(Queste ultime indicazioni sono nostre, non di Apple.)

## Pagine da aprire

Aggiungendo `.md` all'indirizzo si ottiene la versione testuale, leggibile senza JavaScript.

- [Principi](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- [Accessibilità](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Materiali](https://developer.apple.com/design/human-interface-guidelines/materials)
- [Avvisi](https://developer.apple.com/design/human-interface-guidelines/alerts)
- [Inserire dati](https://developer.apple.com/design/human-interface-guidelines/entering-data)
- [Riscontro](https://developer.apple.com/design/human-interface-guidelines/feedback)
- [Tutti gli schemi d'uso](https://developer.apple.com/design/human-interface-guidelines/patterns)

Lette a dicembre 2026.
