
import whisper
import tempfile
import os

model = None

def transcribe_audio(audio_bytes):
    global model

    if model is None:
        model = whisper.load_model("tiny")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".wav", delete=False
        ) as audio_file:
            audio_file.write(audio_bytes)
            temp_path = audio_file.name

        result = model.transcribe(
            temp_path,
            language=None,
            fp16=False
        )

        return result["text"]

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
