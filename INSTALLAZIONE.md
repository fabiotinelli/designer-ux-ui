# Installare Designer UX UI

Scegli il programma che usi. La skill è la stessa per tutti: cambia solo dove si mette.

| Programma | Cosa scaricare dalle [Releases](https://github.com/fabiotinelli/designer-ux-ui/releases/latest) |
|---|---|
| [Claude, app e web](#claude-app-e-web) | `skill` |
| [Claude Code](#claude-code) | `skill` oppure `plugin` |
| [ChatGPT](#chatgpt) | `skill` |
| [Codex](#codex) | `skill` oppure `catalogo` |
| [Gemini, app e web](#gemini-app-e-web) | `skill` |
| [Gemini CLI](#gemini-cli) | niente, si installa da GitHub |
| [Cursor](#cursor) | `skill` |
| [Grok Build](#grok-build) | `skill` |
| [GitHub Copilot](#github-copilot) | `skill` |
| [Altri assistenti](#altri-assistenti) | `skill` |

Il file si chiama `Designer-UX-UI-1.6-skill.zip`. Dentro c'è la cartella `designer-ux-ui`: tienila intera, perché `SKILL.md` richiama le schede in `references`.

Le voci dei menu cambiano spesso. Se non trovi quella indicata, cerca "Skill" nelle impostazioni del programma. Istruzioni controllate il 30 dicembre 2026.

---

## Claude, app e web

1. Nelle impostazioni, in **Capabilities** (Funzionalità), attiva l'esecuzione di codice e la creazione di file.
2. Apri **Plugins** (Plugin) nella barra laterale, poi **Add › Upload plugin**. In alcune versioni è **Customize › Skills › Upload skill**.
3. Carica `Designer-UX-UI-1.6-skill.zip` così com'è, senza estrarlo.
4. Controlla che la skill sia attiva.

**Per usarla:** scrivi `/`, scegli `designer-ux-ui` e aggiungi la richiesta.

Il caricamento si fa da web o computer. Poi la skill funziona anche nelle chat dal telefono.

## Claude Code

Estrai lo ZIP e copia la cartella:

```bash
mkdir -p ~/.claude/skills
cp -R designer-ux-ui ~/.claude/skills/
```

Per averla in un solo progetto usa `.claude/skills/` dentro il progetto. In alternativa estrai lo ZIP `plugin` e avvia con:

```bash
claude --plugin-dir ./designer-ux-ui
```

**Per usarla:** `/designer-ux-ui`

## ChatGPT

Il caricamento dall'app è previsto per i piani Business, Enterprise, Healthcare ed Edu, se l'amministratore lo permette.

1. Apri **Plugins** nella barra laterale, poi la scheda **Skills**.
2. Scegli **Add › Upload from your computer** e carica lo ZIP `skill`.

**Per usarla:** scrivi `@` e scegli la skill.

Le skill personali non si sincronizzano tra app per computer e web: caricala in tutti e due. Con gli altri piani usa Codex, qui sotto.

## Codex

Estrai lo ZIP `skill` e copia la cartella:

```bash
mkdir -p ~/.agents/skills
cp -R designer-ux-ui ~/.agents/skills/
```

Oppure estrai lo ZIP `catalogo` e installala come plugin:

```bash
codex plugin marketplace add ./designer-ux-ui
codex plugin add designer-ux-ui@designer-ux-ui-locale
```

Scegli uno solo dei due modi, altrimenti la trovi doppia.

**Per usarla:** scrivi `$` e scegli la skill, oppure `/skills`.

## Gemini, app e web

1. **Estrai** lo ZIP `skill`: Gemini vuole `SKILL.md` al primo livello di ciò che carichi.
2. Da computer apri gemini.google.com, poi **Customise** (Personalizza) **› Skills › Create › Upload**. Se non la vedi, guarda sotto **More** (Altro).
3. Seleziona la cartella `designer-ux-ui`, controlla e premi **Create**.

**Per usarla:** scrivi `/` oppure `@` e scegli la skill.

## Gemini CLI

```bash
gemini skills install https://github.com/fabiotinelli/designer-ux-ui.git --path skills/designer-ux-ui
```

Aggiungi `--scope workspace` per averla solo nel progetto. Controlla con `gemini skills list`.

**Per usarla:** descrivi il lavoro e nomina la skill.

## Cursor

Estrai lo ZIP e copia la cartella in una di queste posizioni:

- `~/.cursor/skills/` per tutti i progetti
- `.cursor/skills/` per un solo progetto

Se l'hai già in `~/.claude/skills/`, Cursor la legge da lì: non copiarla due volte.

**Per usarla:** scrivi `/` nella chat dell'agente e cerca `designer-ux-ui`.

## Grok Build

Estrai lo ZIP e copia la cartella:

- da terminale: `~/.grok/skills/`, oppure `.grok/skills/` nel progetto
- nella finestra degli agenti: `~/.agents/skills/`, oppure `.agents/skills/` nel progetto

**Per usarla:** `/designer-ux-ui`

Per la chat normale di Grok segui [Altri assistenti](#altri-assistenti).

## GitHub Copilot

Estrai lo ZIP e copia la cartella:

- `~/.copilot/skills/` per tutti i progetti
- `.github/skills/` per un solo repository

In VS Code scrivi `/skills` nella chat per vedere se è stata trovata.

## Altri assistenti

Se il programma non gestisce le skill:

1. Estrai lo ZIP.
2. Crea un progetto o un assistente personalizzato e incolla il testo di `SKILL.md` nelle istruzioni. Se è troppo lungo, allegalo come file.
3. Allega solo le schede utili. Per un sito italiano bastano `00-italia.md`, `07-forms-and-inputs.md` e `09-ux-writing.md`.
4. Scrivi: "Segui le istruzioni di SKILL.md. Se una scheda che ti serve manca, dimmelo."

In questo modo la skill non parte da sola e il controllo automatico di solito non è disponibile.

---

## Verificare che funzioni

> Usa designer-ux-ui. Quali schede apriresti per revisionare il sito di un Comune?

La risposta deve nominare la scheda 29, sui siti istituzionali. Se non succede, l'assistente ha letto solo `SKILL.md` o non ha trovato la skill.

## Aggiornare

Scarica la nuova versione e sostituisci **tutta** la cartella, non i singoli file. Disattiva le edizioni precedenti, come `design-interfacce`: con due versioni attive l'assistente può scegliere quella sbagliata.

## Se qualcosa non va

- **Non parte da sola:** richiamala per nome.
- **Caricamento rifiutato:** usa lo ZIP `skill`, non quello del codice sorgente che GitHub aggiunge alle Releases.
- **Il controllo automatico non parte:** servono Python, Playwright e Chromium. Senza, la skill funziona lo stesso.

Prima di installare una skill, questa compresa, dai un'occhiata ai file: sono istruzioni che l'assistente seguirà.

## Cosa è stato provato

Con la versione 1.5, installata allo stesso modo: Gemini CLI, Codex (catalogo) e validazione del plugin per Claude Code. Le altre istruzioni seguono la documentazione ufficiale dei programmi e non sono state provate una per una.
