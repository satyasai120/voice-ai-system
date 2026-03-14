import whisper
import tempfile

# load whisper model
model = whisper.load_model("base")

def transcribe(audio_bytes):

    with tempfile.NamedTemporaryFile(suffix=".wav") as f:

        f.write(audio_bytes)
        f.flush()

        result = model.transcribe(f.name)

    return result["text"]