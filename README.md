# Whisper Transcriber Scripts

These Python scripts use OpenAI's [Whisper](https://github.com/openai/whisper) to transcribe audio or video file(s) into readable text. It automatically formats the transcript with a segment timestamp and line breaks after each sentence for improved readability.

## Features

- Simple CLI interface
- Optional model selection (`base`, `small`, `medium`, `large`, etc.)
- **Inserts mm:ss timestamp before each segment**
- **Inserts line breaks between sentences**
- Outputs transcription as a plain `.txt` file

## Installation

1. Clone this repository

2. Create a virtual environment (optional but recommended):

   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

    ```
    pip install -r requirements.txt
    ```

## Transcribe a single file

    python whisper_transcribe.py path/to/your_file.mp4



### Optional arguments
    --output_file OUTPUT_PATH   # Save the transcript to a custom location. If not specified, it uses [model]_[timestamp]_[transcription duration in minutes].txt and saves the file under the same directory of the video/audio file
    --model MODEL_NAME          # Specify a Whisper model (default: turbo)

### Expected result in the output file
    [mm:ss]
    This is the first sentence.
    Here comes the second one.
    And so on...

    [mm:ss]
    This is the first sentence of the second segment.
    And so on...

## Transcribe multiple audios/videos

    python whisper_transcribe_batch.py folder/path/to/your_files

### Optional arguments
    --output_folder OUTPUT_PATH   # If not specified, it uses [video/audio file name].txt and saves the transcript in the same directory as the input file.
    --model MODEL_NAME          # Specify a Whisper model (default: turbo)

## Notes
- The scripts do not perform speaker diarization (it won’t detect who said what).
- The "turbo" model must be supported in your Whisper environment or replaced with one of the official models like "base", "small", "medium", or "large".
- You may encounter **out of memory errors** if your **GPU or system RAM is insufficient**, especially when using larger models (e.g., `medium`, `large`). In that case, try a smaller model like `base` or `small`.

## Requirements (tested in Ubuntu)
- Python 3.12
- ffmpeg (for decoding audio/video)
- See requirements.txt for Python dependencies

## License
MIT


