# Whisper Transcriber MVP

This minimal Python script uses OpenAI's [Whisper](https://github.com/openai/whisper) to transcribe an audio or video file into readable text. It automatically formats the transcript with line breaks after each sentence for improved readability.

## Features

- Simple CLI interface
- Optional model selection (`base`, `small`, `medium`, `large`, etc.)
- Automatically names the output file if none is provided
- **Inserts mm:ss timestamp before each segment**
- **Inserts line breaks between sentences**
- Outputs a plain `.txt` file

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

## Usage

    python whisper_transcribe.py path/to/your_file.mp4



### Optional arguments
    --output_file OUTPUT_PATH   # Save the transcript to a custom location. If not specified, it uses [model]_[timestamp]_[transcription duration in minutes].txt
    --model MODEL_NAME          # Specify a Whisper model (default: turbo)

### Expected result in the output file
    [mm:ss]
    This is the first sentence.
    Here comes the second one.
    And so on...

    [mm:ss]
    This is the first sentence of the second segment.
    And so on...

## Notes
- The script does not perform speaker diarization (it won’t detect who said what).
- The "turbo" model must be supported in your Whisper environment or replaced with one of the official models like "base", "small", "medium", or "large".
- You may encounter **out of memory errors** if your **GPU or system RAM is insufficient**, especially when using larger models (e.g., `medium`, `large`). In that case, try a smaller model like `base` or `small`.

## Requirements (tested)
- Python 3.12
- ffmpeg (for decoding audio/video)
- See requirements.txt for Python dependencies

## License
MIT


