import whisper
import os
import time
from datetime import datetime
import argparse
from transcript_utils import format_by_segment, whisper_config


def main():
    parser = argparse.ArgumentParser(description="Transcribe audio/video with Whisper.")
    parser.add_argument("input_file", help="Path to the audio/video file.")
    parser.add_argument("--output_file", help="Optional output .txt file path.")
    parser.add_argument("--model", default="turbo", help="Whisper model to use (default: turbo).")
    args = parser.parse_args()

    input_path = args.input_file
    model_name = args.model

    if not os.path.isfile(input_path):
        print(f"Error: File not found -> {input_path}")
        return

    # --- Load model ---
    print(f"Loading Whisper model: {model_name}")
    model = whisper.load_model(model_name)

    # --- Start timing for transcription ---
    start_time = time.time()

    # --- Transcribe ---
    print("Transcribing...")
    result = model.transcribe(input_path, **whisper_config)

    # --- End timing ---
    end_time = time.time()
    duration_sec = end_time - start_time
    duration_min = round(duration_sec / 60)

    # --- Format transcript text ---
    formatted_text = format_by_segment(result["segments"])

    # --- Determine output path ---
    if args.output_file:
        output_path = args.output_file
    else:
        timestamp_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        base_dir = os.path.dirname(input_path)
        output_filename = f"whisper_{model_name}_{timestamp_str}_{duration_min}.txt"
        output_path = os.path.join(base_dir, output_filename)

    # --- Save to file ---
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(formatted_text)

    print(f"Transcript saved to {output_path}")


if __name__ == "__main__":
    main()
