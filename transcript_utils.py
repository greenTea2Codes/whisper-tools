import re


whisper_config = {
    "beam_size": 3, # 5 might drop more details
    "temperature": 0.0,
    "fp16": False,
}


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