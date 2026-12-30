# Dispositivi e app native

Per app su telefono, tablet, computer e totem, e per interfacce che cambiano disposizione con lo spazio. Per il metodo Apple vedi la [30](30-metodo-apple.md), per il web mobile la [08](08-mobile-ux.md).

## Navigazione e spazio disponibile

- **Telefono.** Riserva le schede alle destinazioni stabili. «Ordini» è una sezione. «Nuovo ordine» è un pulsante nella barra degli strumenti o vicino all'elenco. Usa etichette brevi. Conserva il punto raggiunto in ogni sezione. Affianca ai gesti importanti un comando visibile.
- **Tablet.** Considera la finestra effettiva, anche ridimensionata. Con spazio sufficiente usa barra laterale, elenco e dettaglio. Evidenzia la selezione in ogni colonna. Restringendo la finestra mostra il dettaglio corrente con ritorno all'elenco. Mantieni filtri e posizione. Prevedi tocco, tastiera e puntatore.
- **Desktop.** Lascia ridimensionare la finestra. Usa la barra laterale per orientarsi, la barra degli strumenti per le azioni frequenti e i menu per rendere reperibili i comandi e le scorciatoie. Mantieni leggibili selezione e focus anche in viste dense. Prevedi lo zoom del contenuto quando utile.

Lo sfondo può arrivare ai bordi. Tieni testo essenziale e controlli nella zona sicura definita dal sistema. Controlla rotazione, tastiera a schermo e barre sovrapposte.

## Testo e comandi nativi

Identifica le unità della piattaforma prima di definire la griglia. Usa le sue dimensioni predefinite. In assenza di specifiche, questi sono esempi da provare nel contesto d'uso.

| Ambiente | Corpo del testo | Area di interazione |
|---|---|---|
| Interfaccia tattile in punti | 17 pt | 44 × 44 pt |
| Finestra con puntatore in punti | 13 pt | 28 × 28 pt |
| Interfaccia tattile in unità indipendenti dalla densità | Stile di lettura scalabile in sp | 48 × 48 dp |

Evita conversioni dirette tra punti, dp e pixel CSS. Amplia l'area attiva delle icone piccole senza sovrapporla ai comandi vicini. Su dispositivi ibridi dimensiona per il tocco.

Rispetta la dimensione del testo scelta nel sistema anche per caratteri personalizzati. Coordina peso e scala dei simboli con il testo. Con testo grande, porta prezzo o data sotto il titolo, consenti più righe e mantieni visibile l'azione.

## Superfici e interruzioni

Usa colori semantici dinamici di sistema. Per i colori proprietari verifica aspetto chiaro, scuro e contrasto aumentato. Affida al sistema le eventuali trasparenze della navigazione e dei comandi sovrapposti. Mantieni semplici le superfici di articoli, tabelle e schede. Verifica la leggibilità su immagini chiare e scure, con contrasto elevato, trasparenze e movimento ridotti. Per superfici personalizzate offri un fondo opaco quando la trasparenza è ridotta.

Per poche opzioni legate a un comando usa un riquadro ancorato (popover) dove c'è spazio. Per un compito breve e circoscritto usa un pannello temporaneo (sheet), uno alla volta. Se serve consultare l'elenco mentre si modifica, preferisci un pannello affiancato. Riserva gli avvisi alle decisioni importanti. Per azioni comuni reversibili privilegia «Annulla». Tra pulsanti equivalenti evidenzia la scelta preferita con lo stile, mantenendo dimensioni coerenti.
