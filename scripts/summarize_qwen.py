#!/usr/bin/env python3
"""
Summarize transcript files using Qwen3.6-35B-A3B model via local API.
Reads .txt files from data/transcripts/ and writes summaries to data/summaries/.
"""
import os
import sys
import json
import requests
from pathlib import Path

def main():
    # Get the script's directory to build relative paths
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent

    # Default directories (relative to project root)
    transcripts_dir = project_root / "data" / "transcripts"
    summaries_dir = project_root / "data" / "summaries"

    # Override via environment variables if needed
    transcripts_dir = Path(os.environ.get("SPEAKR_TRANSCRIPTS_DIR", transcripts_dir))
    summaries_dir = Path(os.environ.get("SPEAKR_SUMMARIES_DIR", summaries_dir))

    # API configuration
    api_base = os.environ.get("SPEAKR_API_BASE", "http://localhost:9292")
    api_endpoint = f"{api_base}/v1/chat/completions"
    model_name = os.environ.get("SPEAKR_SUMMARY_MODEL", "qwen3.6-35b-a3b")

    # Ensure output directory exists
    summaries_dir.mkdir(parents=True, exist_ok=True)

    # Find all transcript files
    transcript_files = list(transcripts_dir.glob("*.txt"))
    if not transcript_files:
        print(f"No transcript files found in {transcripts_dir}")
        return 0

    print(f"Found {len(transcript_files)} transcript file(s) to summarize.")

    for txt_path in transcript_files:
        # Output summary path: same stem, _summary.txt extension
        summary_path = summaries_dir / (txt_path.stem + "_summary.txt")
        print(f"Summarizing: {txt_path.name} -> {summary_path.name}")

        try:
            # Read transcript content
            with open(txt_path, 'r', encoding='utf-8') as f:
                content = f.read().strip()

            if not content:
                print(f"  Warning: {txt_path.name} is empty, skipping.")
                continue

            # Construct prompt for summarization
            prompt = f"Please provide a concise summary of the following text:\n\n{content}"

            # Prepare request payload
            payload = {
                "model": model_name,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant that creates concise summaries."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 500
            }

            # Call the API
            response = requests.post(api_endpoint, json=payload, timeout=60)
            response.raise_for_status()

            # Parse response
            result = response.json()
            summary = result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

            if not summary:
                print(f"  Warning: Empty summary returned for {txt_path.name}")
                continue

            # Save summary
            with open(summary_path, 'w', encoding='utf-8') as f:
                f.write(summary)
            print(f"  -> Saved summary to {summary_path}")

        except requests.exceptions.RequestException as e:
            print(f"  Error calling API for {txt_path.name}: {e}")
            continue
        except Exception as e:
            print(f"  Unexpected error processing {txt_path.name}: {e}")
            continue

    return 0

if __name__ == "__main__":
    sys.exit(main())