# Speakr Audio Capture & Transcription

## Descrizione
Progetto completo per catturare audio dal microfono, trascrivere con Whisper CPU e generare riepiloghi con Qwen locale. Include script di registrazione, trascrizione e sintesi, con struttura pronta per estensioni.

## Architettura
- `src/capture_audio.py`: registrazione audio con sounddevice, salvataggio WAV.
- `scripts/transcribe_whisper.py`: trascrizione WAV usando whisper.cpp (CPU).
- `scripts/summarize_qwen.py`: riepilogo trascrizioni tramite modello Qwen locale.
- `data/raw/`: file audio grezzi (WAV).
- `data/transcripts/`: trascrizioni testuali.
- `data/summaries/`: riepiloghi generati.
- `docs/`: documentazione tecnica.
- `requirements.txt`: dipendenze Python (sounddevice, numpy).
- `install.sh`: script di installazione automatizzata.
- `scripts/run_pipeline.sh`: orchestramento completo (cattura → trascrizione → riepilogo).

## Installazione
1. Clonare il repository.
2. Eseguire lo script di installazione:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```
   oppure installare manualmente le dipendenze:
   ```bash
   python3 -m pip install --user --break-system-packages -r requirements.txt
   ```
3. Assicurarsi di avere whisper.cpp disponibile nel PATH (o impostare WHISPER_MODEL e WHISPER_PATH).
4. Per il riepilogo, assicurarsi di avere accesso a un modello Qwen locale (es. tramite llama-server).

## Uso
### Registrazione audio
```bash
python3 src/capture_audio.py -d 10 -o data/raw/mia_registrazione.wav
```
Elencare dispositivi audio:
```bash
python3 src/capture_audio.py --list-devices
```

### Trascrizione
```bash
python3 scripts/transcribe_whisper.py
```
Trascrive tutti i WAV in `data/raw/` e salva le trascrizioni in `data/transcripts/`.

### Riepilogo
```bash
python3 scripts/summarize_qwen.py
```
Legge le trascrizioni da `data/transcripts/` e genera riepiloghi in `data/summaries/`.

### Pipeline completa
```bash
./scripts/run_pipeline.sh -d 10
```
Esegue registrazione, trascrizione e riepilogo in sequenza.

## Esempi
- Registrazione predefinita (5 secondi, stereo, 44100 Hz):
  ```bash
  python3 src/capture_audio.py
  ```
- Registrazione mono, 16000 Hz, durata 30 secondi:
  ```bash
  python3 src/capture_audio.py -c 1 -r 16000 -d 30 -o data/raw/test_mono.wav
  ```
- Trascrizione di tutti i file in `data/raw/`:
  ```bash
  python3 scripts/transcribe_whisper.py
  ```
- Riepilogo di tutte le trascrizioni:
  ```bash
  python3 scripts/summarize_qwen.py
  ```

## Stato
✅ COMPLETATO — 2026-06-11
- Struttura progetto creata e organizzata.
- Script di cattura audio funzionante e testato.
- Script di trascrizione Whisper integrato (whisper.cpp CPU).
- Script di riepilogo con Qwen locale implementato.
- Pipeline di orchestrazione disponibile.
- Documentazione aggiornata.