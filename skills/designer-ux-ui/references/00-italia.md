# Interfacce per utenti italiani

## Formati

- Date `31/12/2026`, ore in formato 24h. Numeri `1.234,56`. Valuta `1.234,56 €`. Usa `Intl` con `it-IT`, non formattazione a mano. Nota: `it-IT` non mette il punto delle migliaia sui numeri di 4 cifre, salvo `useGrouping: "always"`.
- Accetta sia la virgola sia il punto quando l'utente scrive un decimale. `<input type="number">` si comporta in modo diverso tra browser: per gli importi usa `type="text" inputmode="decimal"`.
- Settimana che inizia di lunedì.

## Campi tipici

- **Codice fiscale**: 16 caratteri per le persone, ma 11 cifre per enti e società e per i codici provvisori. Accetta minuscole e spazi, poi normalizza. In caso di omocodia alcune cifre diventano lettere: non bloccare con una regex troppo rigida.
- **Partita IVA**: 11 cifre; accetta anche il prefisso `IT`.
- **CAP**: testo, non numero, perché può iniziare con zero.
- **Provincia**: sigla di 2 lettere, con ricerca per nome.
- **Telefono**: accetta spazi e `+39`. Nei fissi lo zero iniziale va conservato.
- **Fattura**: codice destinatario SDI (7 caratteri) o PEC. Chiedili solo a chi vuole la fattura.
- Nomi con apostrofi, accenti e spazi (D'Angelo, De Santis, Nicolò) sono validi.

## Testi

- Scegli **tu** o **lei** e tienilo ovunque, messaggi di errore ed email compresi.
- Maiuscola solo a inizio frase: "Salva modifiche", non "Salva Modifiche".
- Pulsanti con verbo e oggetto: "Elimina foto", non "OK".
- L'italiano è spesso più lungo dell'inglese: niente larghezze fisse sui pulsanti.
- `lang="it"` sul documento, altrimenti lo screen reader legge con la pronuncia sbagliata.
- Evita il maschile generico quando esiste una forma semplice senza genere: "Ti diamo il benvenuto" invece di "Benvenuto".

## Accessibilità: chi è obbligato

Il D.Lgs. 82/2022 recepisce lo European Accessibility Act e si applica dal 28 giugno 2025 ai servizi elencati, tra cui il commercio elettronico verso consumatori. AgID ha pubblicato le Linee guida sull'accessibilità dei servizi a marzo 2026.

Le **microimprese che forniscono servizi** sono esentate: meno di 10 persone **e** fatturato o totale di bilancio non superiore a 2 milioni di euro. L'esenzione riguarda chi fornisce il servizio, quindi non va estesa in automatico ai clienti che usano il software.

Non dichiarare mai un'interfaccia "a norma" dopo una revisione: di' cosa è stato controllato e cosa no. WCAG 2.2 AA resta l'obiettivo di qualità anche per chi è esentato.

## Cookie

Linee guida del Garante del 10 giugno 2021. Per i cookie non tecnici:

- comando di chiusura (la "X") che lascia attivi solo i cookie tecnici, con evidenza pari ad "Accetta";
- lo scorrimento della pagina non vale come consenso; cookie wall in linea di principio vietato;
- dopo un rifiuto, non riproporre il banner prima di sei mesi, salvo i casi previsti;
- link sempre raggiungibile per cambiare idea.

Se il sito usa solo cookie tecnici il banner non serve, basta l'informativa. Sono indicazioni di progetto, non consulenza legale: ricontrolla le fonti ufficiali quando la risposta conta.

## Abitudini di chi usa il sito

- **Vuole poter parlare con qualcuno.** Telefono cliccabile, orari veri e, se l'attività lo usa, WhatsApp. Un modulo da solo lascia il dubbio che non risponda nessuno.
- **Vuole sapere quanto costa.** Se il prezzo dipende dal lavoro, scrivi "da" e da cosa dipende. "Prezzi su richiesta" fa pensare al peggio.
- **Controlla chi c'è dietro.** Nome, volto, indirizzo o zona, partita IVA.
- **Paga in molti modi.** Le abitudini cambiano: valuta portafogli digitali come PayPal, carte (prepagate comprese), Satispay e bonifico in base al pubblico. Mostrali prima dell'ultimo passo.
- **Ha pause sue.** Agosto, ponti e festa del patrono: prevedi un avviso con la data di riapertura.
- **SPID e CIE** servono per l'identità certa, soprattutto con enti pubblici. Per un'app di eventi sono un ostacolo.

## Cosa deve esserci

Lista da controllare con un professionista, non un parere legale.

- **Partita IVA in home page** per chi ne ha una, anche se il sito è solo una vetrina (DPR 633/1972, art. 35). Il piè di pagina va bene. Le società hanno altri dati obbligatori.
- **Informativa privacy** raggiungibile da ogni pagina e vicino ai moduli. Il consenso alla newsletter è una casella separata e vuota.
- **Vendita online a consumatori:**
  - prezzo totale, tasse e spese prima dell'ultimo pulsante, che deve far capire che si paga: "Ordina e paga 49 €";
  - dal 19 giugno 2026 funzione di recesso online (Codice del consumo, art. 54-bis): voce ben visibile "Recedi dal contratto qui" o frase equivalente chiara, poi "Conferma recesso" e ricevuta;
  - alcuni contratti sono esclusi dal recesso, per esempio certi servizi legati a una data precisa o prodotti su misura. Non deciderlo tu: segnala il dubbio e chiedi.

## Fonti

- AgID, https://www.agid.gov.it (linee guida accessibilità dei servizi)
- Garante privacy, doc. web 9677876
- Codice del consumo, D.Lgs. 206/2005 (art. 54-bis introdotto dal D.Lgs. 209/2025)
- DPR 633/1972, art. 35
