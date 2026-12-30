# Temi, componenti e stati

Per dare nomi ai colori, costruire il tema chiaro e scuro e rifinire i componenti. Per i token di un design system vedi la [11](11-design-systems.md).

## Temi e componenti adattivi

Assegna nomi ai colori in base alla funzione. Riusa i nomi del progetto quando esistono. Fai cambiare insieme il fondo e il contenuto al cambio di tema.

| Elemento | Ruoli |
|---|---|
| Pagina | `pagina` e `testo-pagina` |
| Azione primaria | `azione` e `testo-azione` |
| Filtro selezionato | `selezione` e `testo-selezione` con spunta |
| Errore | `errore` e `testo-errore` con messaggio |

Riserva un colore di accento alle informazioni da mettere in evidenza. Separa le superfici con il tono, i confini con bordi, le sovrapposizioni con ombre. Mantieni raggi coerenti per famiglia. Distingui gli angoli interni ed esterni di un gruppo quando chiarisce le relazioni.

Definisci stili per apertura, titoli di sezione, titoli degli elementi, corpo ed etichette. Scegli solo le grandezze necessarie.

«Salva» può avere fondo pieno. Per un'azione secondaria valuta un fondo tenue, un bordo o solo testo. Il filtro «Solo aperti» mostra una spunta finché resta attivo. Nei gestionali preferisci transizioni brevi. Riserva il movimento più evidente a cambiamenti significativi.

Con 3–5 destinazioni equivalenti valuta una barra inferiore nelle finestre strette e una laterale in quelle ampie. Su griglie in dp prova 600, 840, 1200 e 1600 dp come larghezze di confronto. Cambia disposizione in base allo spazio effettivo per contenuti e comandi. Mantieni ordine, nomi, selezione e contesto al passaggio fra elenco e dettaglio.

## Componenti e stati

- **Azioni.** Riusa i componenti esistenti. Distingui azioni distruttive, attesa e indisponibilità. Pressione e passaggio del puntatore sono transitori. Il focus indica dove agirà la tastiera. La selezione resta visibile quando il focus si sposta.
- **Campi.** Etichetta persistente, eventuale esempio, valore ed errore vicino al campo. Prevedi messaggi multilinea, vuoto, caricamento, conferma e dati parziali.
- **Tabelle e grafici.** Testo a sinistra, quantità a destra, cifre tabulari e unità esplicite. Distingui zero e dato assente. Privilegia etichette dirette. Mantieni confrontabili le righe.

## Web e rifinitura

Usa unità relative, ad esempio corpo di 1 rem e interlinea 1,5. Separa stile e livello semantico dei titoli. Ridistribuisci strumenti e immagini prima di ridurre il testo. Limita lo scorrimento orizzontale alla tabella se necessario. Nelle pagine a pieno schermo, se usi `viewport-fit=cover`, proteggi i contenuti combinando i margini con gli inset del dispositivo, per esempio `padding-bottom: max(1rem, env(safe-area-inset-bottom, 0px))`. Verifica le barre mobili aperte e chiuse. Evita di imitare i controlli nativi.

Misura il contrasto sui colori effettivi della pagina. Per testo normale verifica almeno 4,5:1, per testo grande 3:1. Per i segni necessari a riconoscere controlli attivi e stati verifica 3:1 sui colori adiacenti. Come riferimento di progetto, assegna ai bersagli almeno 24 × 24 pixel CSS e distanzia i comandi adiacenti. Per il tocco privilegia aree più ampie.

Osserva l'anteprima a 320, 390, 768 e 1280 px e a larghezze intermedie. Prova etichette lunghe, ingrandimento e dati vuoti. Correggi sovrapposizioni, righe isolate, ritagli e azioni nascoste. Consegna la soluzione, motiva le scelte decisive e indica cosa resta da vedere.
