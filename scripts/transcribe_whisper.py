#!/usr/bin/env python3
"""
Transcribe WAV files using whisper.cpp (CPU mode).
Reads WAV files from data/raw/ and writes transcripts to data/transcripts/.
"""
import os
import sys
import subprocess
import glob
from pathlib import Path

def main():
    # Get the script's directory to build relative paths
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent

    # Default directories (relative to project root)
    raw_dir = project_root / "data" / "raw"
    transcripts_dir = project_root / "data" / "transcripts"

    # Override via environment variables if needed
    raw_dir = Path(os.environ.get("SPEAKR_RAW_DIR", raw_dir))
    transcripts_dir = Path(os.environ.get("SPEAKR_TRANSCRIPTS_DIR", transcripts_dir))

    # Ensure output directory exists
    transcripts_dir.mkdir(parents=True, exist_ok=True)

    # Find all WAV files
    wav_files = list(raw_dir.glob("*.wav"))
    if not wav_files:
        print(f"No WAV files found in {raw_dir}")
        return 0

    print(f"Found {len(wav_files)} WAV file(s) to transcribe.")

    for wav_path in wav_files:
        # Output transcript path: same stem, .txt extension
        txt_path = transcripts_dir / (wav_path.stem + ".txt")
        print(f"Transcribing: {wav_path.name} -> {txt_path.name}")

        # Call whisper.cpp (CPU mode). Adjust arguments as needed.
        # Common whisper.cpp usage: ./whisper -m models/ggml-base.en.txt -f input.wav -l en -otxt
        # We assume the whisper executable is in PATH and model is set via env or default.
        # We'll use a simple call: whisper -f <wav> -otxt -l en
        # If model is needed, we can specify via WHISPER_MODEL env.
        cmd = [
            "whisper",
            "-f", str(wav_path),
            "-otxt",
            "-l", "en",  # language; can be made configurable
        ]
        # Optional model from environment
        model = os.environ.get("WHISPER_MODEL")
        if model:
            cmd.extend(["-m", model])

        try:
            # Run whisper, capture output; whisper writes .txt file in same directory as input by default?
            # Actually, whisper.cpp with -otxt writes to same directory as input with same name.
            # We want to control output location, so we can change directory or move after.
            # Simpler: run whisper in a temporary directory? Instead, we can run whisper with output to transcripts dir
            # by specifying output directory? whisper.cpp doesn't have -outdir flag; it writes alongside input.
            # So we'll run whisper in the transcripts directory, copying the wav there temporarily?
            # Better: run whisper in the raw directory, then move the generated txt to transcripts.
            # Let's do that.
            # Change to raw directory, run whisper, then move.
            result = subprocess.run(
                cmd,
                cwd=str(raw_dir),
                capture_output=True,
                text=True,
                check=False
            )
            if result.returncode != 0:
                print(f"Error transcribing {wav_path.name}:")
                print(result.stderr)
                continue

            # The generated txt file will be in raw_dir with same stem
            generated_txt = raw_dir / (wav_path.stem + ".txt")
            if generated_txt.exists():
                # Move to transcripts directory
                generated_txt.replace(txt_path)
                print(f"  -> Saved transcript to {txt_path}")
            else:
                print(f"Warning: Expected transcript {generated_txt} not found.")
        except Exception as e:
            print(f"Exception processing {wav_path.name}: {e}")
            continue

    print("Transcription completed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())