#!/usr/bin/env bash
# Pipeline script for Speakr Audio Capture & Transcription
# This script runs the capture, transcription, and summary steps.

# Set error handling
set -e  # Exit on any error
set -u  # Exit on undefined variable

# Directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "=== Starting Speakr Pipeline ==="

# Step 1: Capture audio
echo "Step 1: Capturing audio..."
python3 "$PROJECT_ROOT/src/capture.py" "$@"

# Step 2: Transcribe audio (placeholder)
echo "Step 2: Transcribing audio..."
# TODO: Replace the following line with actual Whisper transcription command when GPU is available
# Example: whisper_transcribe --model base --input "$PROJECT_ROOT/data/raw.wav" --output "$PROJECT_ROOT/data/transcription.txt"
python3 "$PROJECT_ROOT/src/whisper-transcribe.py"

# Step 3: Generate summary (placeholder)
echo "Step 3: Generating summary..."
# TODO: Replace the following line with actual Qwen summary command when GPU is available
# Example: qwen_summarize --input "$PROJECT_ROOT/data/transcription.txt" --output "$PROJECT_ROOT/data/summary.txt"
python3 "$PROJECT_ROOT/src/summary_qwen.py"

echo "=== Pipeline completed successfully ==="
