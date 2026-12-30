# Moduli

Il modulo è il punto in cui una persona decide se andare avanti o lasciar perdere: prenotare, iscriversi, pagare. Ogni campo in più è un motivo per chiudere la pagina.

## Contenuti

- Principi
- Etichette ed esempi
- Tipi di campo
- Controllo dei dati ed errori
- Campi obbligatori
- Moduli a passi
- Campi particolari
- Disposizione
- Pulsante di invio
- Lista di controllo
- Fonti

---

## Principi

1. **Chiedi solo quello che userai.** Se non sai cosa fartene del dato, togli il campo.
2. **Una colonna.** Si segue con l'occhio e funziona sul telefono.
3. **Raggruppa** ciò che va insieme, con un titolo per gruppo.
4. **Precompila** quello che sai già.
5. **Mostra i campi quando servono**: la partita IVA compare solo a chi chiede la fattura.

Gli studi di Baymard sui pagamenti online trovano di continuo più campi del necessario. Le percentuali di abbandono che girano in rete, invece, spesso non hanno una fonte: misura il tuo modulo.

---

## Etichette ed esempi

```html
<div class="campo">
  <label for="email">Email</label>
  <input type="email" id="email" name="email" autocomplete="email"
         placeholder="nome@esempio.it" />
</div>
```

- Etichetta sopra il campo, sempre visibile, collegata con `for`.
- Corta e senza i due punti.
- L'esempio dentro il campo sparisce appena si scrive: mai informazioni importanti lì dentro, e mai al posto dell'etichetta.
- Anche il testo di esempio deve avere contrasto 4.5:1.

---

## Tipi di campo

Il tipo giusto apre la tastiera giusta sul telefono.

| Dato | Codice |
|---|---|
| Email | `type="email" autocomplete="email"` |
| Telefono | `type="tel" autocomplete="tel"` |
| Importo | `type="text" inputmode="decimal"` |
| CAP, codici numerici | `type="text" inputmode="numeric"` |
| Codice SMS | `type="text" inputmode="numeric" autocomplete="one-time-code"` |
| Data vicina | `type="date"` |
| Ricerca | `type="search"` |
| Sito | `type="url"` |

`type="number"` va bene per le quantità, non per i codici: può togliere gli zeri iniziali e cambiare valore con la rotella del mouse.

**Compilazione automatica.** Fa risparmiare più tempo di qualunque altra cosa.

| Campo | `autocomplete` |
|---|---|
| Nome, cognome | `given-name`, `family-name` |
| Indirizzo | `street-address`, oppure `address-line1` |
| CAP, città, provincia | `postal-code`, `address-level2`, `address-level1` |
| Azienda | `organization` |
| Carta | `cc-number`, `cc-exp`, `cc-csc` |
| Password nuova, attuale | `new-password`, `current-password` |

Non bloccare mai l'incolla, soprattutto su password e codici.

---

## Controllo dei dati ed errori

Controlla quando la persona esce dal campo. Mentre scrive, controlla solo se quel campo ha già mostrato un errore, così lo vede sparire appena corregge.

```javascript
campo.addEventListener('blur', () => { if (campo.value) controlla(campo); });
campo.addEventListener('input', () => { if (haErrore(campo)) controlla(campo); });
```

Un campo saltato e vuoto si segnala all'invio, non mentre si passa oltre con il tasto Tab.

```html
<label for="cap">CAP</label>
<input id="cap" inputmode="numeric" autocomplete="postal-code"
       aria-invalid="true" aria-describedby="cap-errore" />
<p id="cap-errore" class="errore">
  <svg aria-hidden="true"><use href="#attenzione"/></svg>
  Il CAP ha 5 cifre
</p>
```

- Accanto al campo, con icona e testo oltre al colore.
- Di' la regola: "Il CAP ha 5 cifre", non "CAP non valido".
- **Accetta e sistema.** Spazi nel numero di telefono, minuscole nel codice fiscale, virgola negli importi: li corregge il programma, non la persona.
- Non svuotare mai i campi dopo un errore.
- Se gli errori sono molti, metti in cima un riepilogo con i link ai campi.
- I controlli nella pagina aiutano chi compila. Quelli sul server restano obbligatori.

---

## Campi obbligatori

- Se quasi tutti sono obbligatori, segna solo quelli "(facoltativo)".
- Se quasi tutti sono facoltativi, segna quelli obbligatori.
- Se usi l'asterisco, spiegalo all'inizio. L'attributo `required` lo comunica già allo screen reader.

---

## Moduli a passi

Hanno senso quando i dati sono di natura diversa (evento, contatti, pagamento), non solo perché i campi sono tanti.

```html
<nav aria-label="Avanzamento">
  <ol>
    <li>Evento <span class="sr-only">(completato)</span></li>
    <li aria-current="step">Contatti</li>
    <li>Pagamento</li>
  </ol>
</nav>
```

- Fai vedere quanti passi mancano: "Passo 2 di 3".
- Si può tornare indietro senza perdere niente.
- Controlla ogni passo prima del successivo.
- Prima di pagare o inviare, un riepilogo che si può correggere.

---

## Campi particolari

**Password.** Punta sulla lunghezza e accetta frasi e spazi. Le regole tipo "una maiuscola, un numero, un simbolo" infastidiscono e proteggono poco. Scrivi i requisiti prima, non dopo l'errore.

```html
<label for="password">Password</label>
<input type="password" id="password" autocomplete="new-password"
       minlength="12" aria-describedby="password-aiuto" />
<button type="button" aria-controls="password">Mostra password</button>
<p id="password-aiuto">Almeno 12 caratteri. Va bene anche una frase.</p>
```

**Telefono.** Accetta spazi e `+39`, tieni lo zero dei numeri fissi.

**Carta.** Usa i campi del servizio di pagamento, così i dati non passano dal tuo sito. Spazi ogni 4 cifre, aggiunti da soli.

**Indirizzo.** Se c'è il suggerimento automatico, deve restare la possibilità di scriverlo a mano. Prevedi "snc" al posto del numero civico, scala e interno.

**Data.** Il calendario va bene per date vicine, come un appuntamento. Per la data di nascita tre campi (giorno, mese, anno) sono più rapidi che scorrere decine di anni. Formato italiano, gg/mm/aaaa.

**Codice fiscale, partita IVA, SDI.** Vedi [00](00-italia.md).

---

## Disposizione

```
Nome
[                             ]
Cognome
[                             ]
Email
[                             ]

CAP        Città          Prov.
[     ]    [            ] [    ]

[ Prenota ]
```

Due campi sulla stessa riga solo se sono corti e si leggono insieme. La larghezza del campo suggerisce cosa scriverci: un CAP non ha bisogno di tutta la pagina.

```html
<fieldset>
  <legend>Indirizzo di fatturazione</legend>
  …
</fieldset>
```

---

## Pulsante di invio

- Dice cosa succede: "Prenota", "Paga 49 €", "Crea account".
- Resta attivo anche se manca qualcosa: chi preme vede gli errori e il cursore va sul primo. Un pulsante grigio senza spiegazione lascia le persone ferme.
- Si disabilita solo durante l'invio, per evitare i doppi.

```html
<button type="submit">Prenota</button>

<!-- durante l'invio -->
<button type="submit" disabled>
  <span class="rotella" aria-hidden="true"></span> Stiamo prenotando…
</button>
```

- L'azione principale si vede di più, quella secondaria di meno. La posizione resta la stessa in tutta l'app.
- Se l'invio fallisce, i dati restano nel modulo.

---

## Lista di controllo

- [ ] Ogni campo ha un'etichetta visibile e collegata
- [ ] Il modulo si compila tutto da tastiera
- [ ] Errori collegati con `aria-describedby`, campi con `aria-invalid`
- [ ] All'invio il focus va sul primo errore
- [ ] Il riepilogo degli errori viene annunciato (`role="alert"`)
- [ ] Contrasto e dimensioni a posto, almeno 44px al tocco
- [ ] Testo dei campi da 16px, altrimenti l'iPhone ingrandisce la pagina
- [ ] Compilazione automatica e incolla funzionano
- [ ] Provato su un telefono vero

---

## Fonti

- [Nielsen Norman Group: Form Design](https://www.nngroup.com/articles/web-form-design/)
- [Baymard Institute: Checkout](https://baymard.com/blog/current-state-of-checkout-ux)
- [Luke Wroblewski: Web Form Design](https://www.lukew.com/resources/web_form_design.asp)
- [GOV.UK Design System](https://design-system.service.gov.uk/patterns/)

*Tradotta e adattata dalla skill originale ux-designer; vedi NOTICE.md.*
