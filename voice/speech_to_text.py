import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

# Load lightweight model for low RAM systems
model = WhisperModel(
    "tiny.en",          # English-only model (more accurate for English)
    device="cpu",
    compute_type="int8"
)

sample_rate = 16000
duration = 4


def listen():

    print("Listening...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    audio = np.squeeze(recording)

    # Transcribe audio
    segments, info = model.transcribe(
        audio,
        language="en",      # Force English
        beam_size=5,        # Improve recognition accuracy
        vad_filter=True     # Remove silence automatically
    )

    text = ""

    for segment in segments:
        text += segment.text

    text = text.strip()

    # Ignore empty audio
    if text == "":
        return ""

    return text