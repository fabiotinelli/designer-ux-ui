# Icone dell'interfaccia

Un'icona aiuta a ritrovare una voce già letta. Non sostituisce la parola.

## Quando metterle

- **Sì**: voci di menu, azioni ripetute, stati (insieme al testo), tipi di file.
- **No**: accanto a ogni titolo o punto di elenco, dentro cerchietti colorati per riempire, sulle intestazioni dei gruppi. Se togliendola non si perde niente, toglila.
- Da sola, senza testo visibile, solo per gesti notissimi: chiudi, cerca, indietro. Serve comunque `aria-label`.

## Una famiglia per progetto

Se il progetto ne ha già una, usa quella. Altrimenti:

| Famiglia | Adatta a | Licenza |
|---|---|---|
| Phosphor | Menu e app con stato attivo: più spessori e versione piena | MIT |
| Lucide | Gestionali, linee leggere | ISC |
| Tabler | Quando servono simboli insoliti | MIT |
| Icone di Bootstrap Italia | Enti pubblici | vedi scheda 29 |

Verifica la licenza della versione che usi e conserva il file. **SF Symbols** non va sui siti web: è pensato per le app Apple, con limiti d'uso. Niente emoji. Per i loghi dei marchi usa i file ufficiali.

Se manca un simbolo, disegnalo sulla stessa griglia e con lo stesso spessore, invece di pescarlo da un'altra famiglia.

## Regole di disegno

1. **Peso come il testo.** Testo normale, icona regular. Testo in grassetto, icona più spessa o piena.
2. **Colore del testo**, o un tono più quieto con contrasto almeno 3:1 se serve a capire. Un colore diverso per ogni voce diventa rumore.
3. **Colonna fissa per livello.** Stessa larghezza per tutte: nello stesso gruppo i testi partono dallo stesso punto. Il rientro indica la gerarchia, quindi una voce fuori dai gruppi, come "Impostazioni", sta più a sinistra apposta. Non "correggerla": prima di allineare qualcosa chiediti se la differenza ha un significato.
4. **Dimensione** circa 1,25 volte il testo. Usa `rem`, così crescono insieme.
5. **Occhio prima del righello.** Forme asimmetriche o leggere sembrano spostate anche se sono centrate. Correggi di 1px se serve.
6. **Voci su due righe**: icona allineata alla prima.
7. **Un concetto, un simbolo**, in tutta l'app. Mai la stessa icona per due cose.
8. **Voce attiva**: almeno due segnali, per esempio versione piena più testo in grassetto, oltre al colore. E `aria-current="page"`.

## Codice

```html
<a href="/mezzi" aria-current="page">
  <svg class="icona" aria-hidden="true"><use href="#mezzi-piena"/></svg>
  <span>Mezzi</span>
</a>
```

`aria-hidden` perché il nome è già nel testo. SVG dentro la pagina o in un file del sito: niente font di icone e niente caricamenti da altri domini.

## Prova

- Copri i testi: riconosci almeno le voci che usi di più?
- Copri le icone: si capisce tutto lo stesso? Deve essere sì.
- Guarda la colonna a distanza: qualcuna salta fuori, più scura, più piccola o più in alto?
