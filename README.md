# Designer UX UI

Una sola skill in italiano per progettare, rifinire e revisionare interfacce di siti, gestionali e applicazioni. Parte dal contenuto e dall'azione principale, poi adatta griglia, caratteri, colori e comandi allo spazio disponibile.

[Leggi la guida](skills/designer-ux-ui/SKILL.md) · [Apri il sorgente dell’esempio](skills/designer-ux-ui/Esempio.html)

## Due modi di presentare le stesse stampe

Per lanciare una serie, **Opera singola** dedica lo spazio a un'immagine alla volta. Per confrontare tecniche e formati, **Catalogo** affianca le opere.

![Vista Catalogo con tre stampe, dimensioni e comandi per aprire le schede](assets/catalogo.png)

Scarica e apri `Esempio.html` nel browser. In **Catalogo** seleziona **Orbita** e restringi la finestra. La scheda rimane aperta. Con **Tutte le stampe** torni alla selezione. Prova anche **Testo grande** e **Tema scuro**. L'esempio funziona offline.

## Cosa sa fare

- **Progettare e rifinire** schermate, temi, componenti e versioni per telefono, tablet e desktop.
- **Revisionare** una pagina e ordinare i problemi per danno a chi la usa, con una correzione per ognuno.
- **Criticarsi**: riguarda la propria proposta come se fosse di un altro, trova il punto più debole e rifà solo quello.
- **Ragionare su casi veri**: scelte già fatte, con l'alternativa scartata e il motivo.
- **Misurare** contrasto, etichette, dimensioni, focus e scorrimento con un controllo automatico facoltativo.
- **Pensare in italiano**: testi non tradotti, codice fiscale, partita IVA, importi, cookie, recesso.
- **Riconoscere un sito pubblico** e partire da regole e modelli di AgID e Designers Italia.
- **Approfondire solo quando serve** con schede su moduli, tabelle, icone, WordPress, app native e altro.

La skill aiuta a trovare e correggere problemi. Non certifica la conformità a norme e non sostituisce una prova con persone reali.

## Installazione

Funziona con Claude, ChatGPT, Codex, Gemini, Cursor, Grok Build, GitHub Copilot e altri assistenti che leggono le skill.

**[Segui la guida per il tuo programma](INSTALLAZIONE.md)**

| Archivio nelle [Releases](https://github.com/fabiotinelli/designer-ux-ui/releases/latest) | A cosa serve |
|---|---|
| `Designer-UX-UI-1.6-skill.zip` | La skill. Va bene quasi sempre. |
| `Designer-UX-UI-1.6-catalogo.zip` | Catalogo locale per Codex. |
| `Designer-UX-UI-1.6-plugin.zip` | Plugin per Claude Code. |

Se avevi già installato un'edizione precedente, disattivala per evitare due attivazioni sulla stessa richiesta.

## Come usarla

**Per iniziare un progetto**

> Usa Designer UX UI per il portfolio di una legatoria. Con le stesse tre opere, proponi due composizioni per telefono e desktop. Quale sceglieresti per ricevere richieste di preventivo?

**Per migliorare una schermata**

> Rendi leggibile la tabella delle fatture anche sul telefono. Mantieni tutte le colonne, i dati e i calcoli. Evidenzia le scadenze senza affidarti solo al colore.

**Per controllare una pagina**

> Controlla questa pagina senza modificarla. Quali sono i tre problemi che danno più fastidio a chi la usa dal telefono?

**Per una correzione mirata**

> Il pulsante di conferma scompare quando ingrandisco il testo. Correggi solo il gruppo di comandi in fondo al modulo.

La skill si occupa dell'interfaccia. Non richiede altri plugin o servizi esterni.

## Controllo automatico

Facoltativo. Serve Python con Playwright e Chromium.

```bash
pip install playwright
playwright install chromium
python3 skills/designer-ux-ui/scripts/controlla.py pagina.html --out controllo
```

Apre la pagina a tre larghezze, salva gli screenshot ed elenca i problemi misurabili. Non clicca e non invia moduli. Senza questi strumenti la skill funziona lo stesso e dichiara cosa non ha potuto misurare.

[Attribuzioni](skills/designer-ux-ui/NOTICE.md) · [Diritti e licenze](LICENSE)
