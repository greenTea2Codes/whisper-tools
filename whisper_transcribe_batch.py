from datetime import datetime
import whisper
import os
import re
import argparse


def add_linebreaks(text):
    """Add a newline after sentence-ending punctuation followed by a space and capital letter."""
    return re.sub(r'(?<=[.!?])\s+(?=[A-ZÅÄÖ])', '\n', text)


def format_mmss(seconds):
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02}:{secs:02}"


def format_by_segment(segments):
    text = ""
    for s in segments:
        start = format_mmss(s["start"])
        text += f"[{start}]\n"
        text += add_linebreaks(s["text"])
        text += "\n\n"
    return text


def transcribe_file(model, input_path, output_path):
    print(f"Transcribing: {os.path.basename(input_path)}")
    result = model.transcribe(input_path)
    formatted_text = format_by_segment(result["segments"])

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(formatted_text)

    print(f"Saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Batch transcribe audio/video files using Whisper.")
    parser.add_argument("input_folder", help="Folder containing audio/video files to transcribe.")
    parser.add_argument("--output_folder", help="Optional folder to save transcripts.")
    parser.add_argument("--model", default="turbo", help="Whisper model to use (default: turbo).")
    args = parser.parse_args()

    input_folder = args.input_folder
    output_folder = args.output_folder or input_folder
    model_name = args.model

    if not os.path.isdir(input_folder):
        print(f"Error: Input folder not found -> {input_folder}")
        return
    if not os.path.isdir(output_folder):
        os.makedirs(output_folder)

    print(f"Loading Whisper model: {model_name}")
    model = whisper.load_model(model_name)

    supported_ext = {'.mp4', '.wav', '.m4a'}
    files = [f for f in os.listdir(input_folder) if os.path.splitext(f)[1].lower() in supported_ext]

    if not files:
        print("No supported audio/video files found.")
        return

    for fname in files:
        input_path = os.path.join(input_folder, fname)
        base_name = os.path.splitext(fname)[0]
        timestamp_str = datetime.now().strftime("%Y-%m-%d-%H-%M")
        output_path = os.path.join(output_folder, f"{base_name}-{timestamp_str}.txt")
        transcribe_file(model, input_path, output_path)


if __name__ == "__main__":
    main()
