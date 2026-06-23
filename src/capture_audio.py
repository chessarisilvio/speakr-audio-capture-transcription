import sounddevice as sd
import numpy as np
import wave
import argparse
import sys
import os
from datetime import datetime

def int_or_str(text):
    """Helper function for argument parsing."""
    try:
        return int(text)
    except ValueError:
        return text

def main():
    parser = argparse.ArgumentParser(description="Record audio and save as WAV")
    parser.add_argument(
        "-d", "--duration", type=float, default=5.0, help="Duration of recording in seconds"
    )
    parser.add_argument(
        "-o", "--output", type=str, default="data/raw/recording_{timestamp}.wav", help="Output file path (use {timestamp} for auto timestamp)"
    )
    parser.add_argument(
        "-r", "--samplerate", type=int, default=44100, help="Sampling rate"
    )
    parser.add_argument(
        "-c", "--channels", type=int, default=2, help="Number of channels"
    )
    parser.add_argument(
        "-l", "--list-devices", action="store_true", help="Show list of audio devices and exit"
    )
    args = parser.parse_args()

    if args.list_devices:
        print(sd.query_devices())
        parser.exit(0)

    # Replace timestamp placeholder if present
    output_path = args.output
    if "{timestamp}" in output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = output_path.replace("{timestamp}", timestamp)

    try:
        # Check if the output directory exists, if not create it
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Calculate number of frames
        frames = int(args.duration * args.samplerate)
        print(f"Recording {args.duration} seconds at {args.samplerate} Hz with {args.channels} channel(s)...")

        # Record audio
        recording = sd.rec(
            frames, samplerate=args.samplerate, channels=args.channels, dtype='int16'
        )
        sd.wait()  # Wait until recording is finished

        # Interleave the channels
        # We have a 2D array: (frames, channels)
        # We want to interleave: [frame0_chan0, frame0_chan1, ..., frame0_chanN, frame1_chan0, ...]
        interleaved = np.empty((frames * args.channels,), dtype='int16')
        for c in range(args.channels):
            interleaved[c::args.channels] = recording[:, c]

        # Write to WAV file
        with wave.open(output_path, 'w') as wf:
            wf.setnchannels(args.channels)
            wf.setsampwidth(2)  # 16-bit = 2 bytes
            wf.setframerate(args.samplerate)
            wf.writeframes(interleaved.tobytes())

        print(f"Recording saved to {output_path}")

    except KeyboardInterrupt:
        print("\nRecording interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()