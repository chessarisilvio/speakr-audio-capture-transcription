# Trascrizione con Whisper (CPU)

Questo script **transcribe_whisper.py** utilizza `whisper.cpp` in modalità CPU per convertire i file audio WAV presenti nella cartella `data/raw/` in file di testo `.txt` nella cartella `data/transcripts/`.

## Requisiti

- **whisper.cpp** compilato e disponibile nel `PATH` (eseguibile `whisper`).
- Modello Whisper (es. `ggml-base.en.bin`). Può essere specificato tramite la variabile d'ambiente `WHISPER_MODEL` oppure lasciato al valore di default del programma.
- Python 3.12 (o superiore) per eseguire lo script.

## Variabili d'ambiente (opzionali)

| Variabile | Descrizione | Default |
|-----------|-------------|---------|
| `SPEAKR_RAW_DIR` | Percorso della cartella contenente i file WAV. | `$(project_root)/data/raw` |
| `SPEAKR_TRANSCRIPTS_DIR` | Percorso della cartella di destinazione dei transcript. | `$(project_root)/data/transcripts` |
| `WHISPER_MODEL` | Percorso del modello Whisper da usare. | (modello di default di `whisper`) |

## Uso

```bash
# Posizionati nella radice del progetto
cd $(basename $(pwd))

# Esegui lo script
python3 scripts/transcribe_whisper.py
```

Lo script:
1. Individua tutti i file `*.wav` nella directory `data/raw/`.
2. Per ciascuno chiama `whisper` con le opzioni `-f <wav> -otxt -l en` (lingua inglese di default).
3. Sposta il file di testo generato nella directory `data/transcripts/` mantenendo lo stesso nome base.
4. Stampa a console lo stato di avanzamento.

## Note

- Lo script è pensato per l'esecuzione su CPU; non richiede GPU.
- Se `whisper` non è presente nel `PATH`, aggiungilo o fornisci il percorso completo modificando la lista `cmd` nello script.
- Per cambiare la lingua di trascrizione, modifica l'opzione `-l` nella riga di comando.

---

*Questo file è parte del progetto **Speakr Audio Capture & Transcription** e rispetta le linee guida di privacy: non contiene percorsi assoluti né dati sensibili.*