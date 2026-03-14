from backend.stt import transcribe

with open("sample.wav", "rb") as f:
    audio = f.read()

text = transcribe(audio)

print(text)