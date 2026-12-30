# Siti istituzionali e pubblica amministrazione

Qui l'originalità non è un obiettivo. Un cittadino deve ritrovare le stesse cose nello stesso posto, in qualunque Comune o scuola. Le regole vengono prima del gusto e prima delle preferenze di chi commissiona il sito.

Regole verificate a dicembre 2026. Cambiano: prima di consegnare ricontrolla le fonti in fondo.

## Prima domanda: chi è il titolare del sito?

| Titolare | Cosa vale |
|---|---|
| Comune, scuola statale, ASL, ministero, università pubblica, altro ente pubblico | Tutta questa scheda |
| Società partecipata, gestore di servizio pubblico, ente finanziato dal pubblico | Può rientrare in tutto o in parte: chiedilo all'ente, non deciderlo tu |
| Associazione, fondazione, parrocchia, scuola privata, evento con patrocinio | Di solito sito privato, ma controlla bandi e convenzioni |
| Privato che offre un servizio *per* cittadini o enti | Sito privato: vedi "Se non sei un ente" |

Se non è chiaro, chiedi prima di disegnare. La risposta cambia quasi tutto.

## Cosa usare

- **Modello pronto**, se esiste per quel tipo di ente: le linee guida AgID chiedono di usarlo quando disponibile. Comuni e scuole ce l'hanno. Cerca su designers.italia.it/modelli.
- **Design system .italia**: UI Kit Italia per disegnare, Bootstrap Italia per il codice, con i kit per React e Angular. Usa i componenti così come sono, non rifarli "più belli".
- **Caratteri** del modello Comuni: Titillium Web, Lora, Roboto Mono. Servili dal sito dell'ente: per caratteri, video e plugin di terze parti va valutata la base giuridica.
- **Spazio per l'identità**: stemma, nome dell'ente, colore primario con contrasto verificato, fotografie vere del posto, qualità dei testi. È lì che si lavora.

## Cosa deve esserci (linee guida di design AgID, 2022)

- Accessibilità secondo la legge 4/2004 e le linee guida AgID.
- Informativa privacy raggiungibile da ogni pagina e nel punto in cui si raccolgono i dati; contatti del responsabile della protezione dei dati.
- Sito pienamente utilizzabile anche da chi rifiuta i cookie.
- Pagine che si adattano al dispositivo; ricerca interna; linguaggio adatto a chi legge.
- Un modo semplice per dire se la pagina è servita e per segnalare problemi.
- Statistiche raccolte e pubblicate in forma aggregata. Web Analytics Italia è consigliata.
- Accesso con i sistemi di identità previsti dal CAD (come SPID e CIE) e pagamenti con gli strumenti previsti (pagoPA). Pulsanti ufficiali, senza ridisegnarli.
- Licenza aperta sui contenuti, con il link, salvo eccezioni di legge.
- Consigliata la data di ultimo aggiornamento su ogni pagina.
- Progetto basato su ricerche e test con utenti veri: vanno fatti, non dichiarati.

Esistono poi obblighi di pubblicazione, come "Amministrazione trasparente" e albo online: struttura e contenuti li conferma l'ente.

## Accessibilità: le scadenze dell'ente

- **Entro il 31 marzo** di ogni anno: obiettivi di accessibilità.
- **Entro il 23 settembre** di ogni anno: dichiarazione di accessibilità per ogni sito e app.

La dichiarazione la compila l'ente, tramite il suo Responsabile per la transizione al digitale, su form.agid.gov.it. Il link che ne esce va nel piè di pagina. **Non scrivere tu una dichiarazione** e non metterne una finta: lascia un segnaposto evidente. `scripts/controlla.py` aiuta a trovare errori, non sostituisce la verifica richiesta.

## Siti dei Comuni: criteri del modello

Usati per verificare i siti finanziati con la misura PNRR 1.4.1. Se c'è un finanziamento, leggi l'avviso e l'allegato di quel Comune.

- Bootstrap Italia 2.0 o successiva in tutte le pagine, solo con i suoi componenti.
- Menu di primo livello con le voci previste, nell'ordine previsto, al massimo 3 aggiunte.
- Almeno 10 schede servizio, con le voci obbligatorie e i costi scritti.
- Prenotazione appuntamenti, contatti dell'ufficio in ogni scheda, valutazione della chiarezza della pagina.
- Piè di pagina: domande frequenti, segnalazione disservizio, privacy, dichiarazione di accessibilità, note legali con licenza.
- Prima della scelta sui cookie, solo cookie del dominio del Comune.
- Lighthouse da telefono almeno 50, altrimenti piano di miglioramento pubblicato nel piè di pagina.
- HTTPS valido e dominio istituzionale nella forma prevista (`comune.nome.sigla.it`), funzionante anche senza `www`.

Per le scuole esistono un modello e criteri propri: non riusare questi.

## Testi

- Dai del tu solo se l'ente lo fa già; altrimenti forma neutra. "Prenota un appuntamento", "Documenti necessari".
- Prima cosa serve, quanto costa, quanto tempo ci vuole. Poi la norma, in fondo.
- "Entro 30 giorni", non "nei termini di legge". Sigle spiegate la prima volta.
- Niente PDF scansionati come unica versione: il contenuto va in pagina, il PDF deve essere accessibile.
- Bandiere, stemma della Repubblica e loghi istituzionali: solo se l'ente li fornisce e può usarli.

## Se non sei un ente

Non farlo sembrare pubblico. Per un servizio privato evita insieme Titillium, blu istituzionale, fascia in alto con il nome di un ministero, stemmi e nomi come "sportello ufficiale": chi legge può credere di parlare con lo Stato. Bootstrap Italia è utilizzabile come codice, ma cambia aspetto e scrivi chi sei. Se l'aspetto serve a farsi scambiare per un ente, non costruirlo.

## Cosa consegnare

In fondo al lavoro elenca: cosa hai verificato, cosa deve fare l'ente (dichiarazione, privacy, licenza, accesso e pagamenti, contenuti obbligatori), cosa resta dubbio. Non scrivere "conforme".

## Fonti

- [Linee guida di design per i siti internet e i servizi digitali della PA](https://docs.italia.it/italia/design/lg-design-servizi-web)
- [Designers Italia](https://designers.italia.it) e [modello Comuni](https://designers.italia.it/modello/comuni/)
- [AgID, accessibilità](https://www.agid.gov.it/it/design-servizi/accessibilita)
- [Criteri per i siti comunali, misura 1.4.1](https://assets.innovazione.gov.it/1712929143-1-4-1-cittadino-informato-comuni_dal-progetto-alla-pratica.pdf)
