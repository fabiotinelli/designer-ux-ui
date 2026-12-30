# Interfacce nei plugin e nei temi WordPress

## Lato pubblico

- Il plugin vive dentro temi che non conosci. Racchiudi tutto in un contenitore con prefisso proprio (`.mioplugin-…`) e non scrivere mai regole globali su `button`, `h2`, `input`.
- Eredita dal tema carattere e colori di base: `font: inherit; color: inherit`. Per i colori usa variabili con ripiego, per esempio `var(--wp--preset--color--primary, #0a4d8c)`. Il colore del tema può avere poco contrasto: controllalo.
- Il plugin non conosce i titoli della pagina: non inserire un `h1`, e rendi configurabile il livello.
- Usa `@container`, non solo `@media`: lo stesso blocco può finire in una colonna stretta su desktop.
- Con la barra di amministrazione gli elementi fissi finiscono sotto: usa `var(--wp-admin--admin-bar--height, 0px)`.
- Carica CSS e JS solo nelle pagine dove il componente compare.
- Prova con un tema a blocchi e con uno classico.

## Pannello di amministrazione

- Qui coerenza vince su originalità. Usa i componenti di WordPress: `.wrap`, `.button-primary`, `.notice`, `@wordpress/components`. Niente testate pubblicitarie.
- Un solo pulsante principale per schermata. "Salva le modifiche" con conferma visibile dopo il salvataggio.
- Gli avvisi del plugin compaiono solo nelle sue pagine e, una volta chiusi, restano chiusi.
- Al primo avvio indica il primo passo utile invece di mostrare tabelle vuote.

## Testi

- Stringhe traducibili (`__()`, `_n()` per i plurali) con text domain del plugin.
- Messaggi di errore per chi gestisce il sito, non per chi programma. Il dettaglio tecnico va in una sezione richiudibile.
