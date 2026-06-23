# Qwen Summarization Script

This script summarizes transcript files using the Qwen3.6-35B-A3B model via the local API.

## Usage

```bash
python3 scripts/summarize_qwen.py
```

## Configuration

The script can be configured via environment variables:

- `SPEAKR_TRANSCRIPTS_DIR`: Directory containing transcript files (default: `data/transcripts/`)
- `SPEAKR_SUMMARIES_DIR`: Directory to save summary files (default: `data/summaries/`)
- `SPEAKR_API_BASE`: Base URL for the local API (default: `http://localhost:9292`)
- `SPEAKR_SUMMARY_MODEL`: Model name to use for summarization (default: `qwen3.6-35b-a3b`)

## Requirements

- The local API server must be running (typically via `claude-test` or `claude-test-proxy`)
- GPU memory must be available for the Qwen3.6-35B-A3B model
- Python packages: `requests`

## Notes

- This script requires GPU resources to run the Qwen3.6-35B-A3B model
- Ensure the local API is accessible at the specified base URL
- Output files will be named with `_summary.txt` suffix
- Transcript files should be in `.txt` format