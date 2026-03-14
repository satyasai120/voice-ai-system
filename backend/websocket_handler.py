from backend.vad import is_speech
from backend.stt import transcribe
from backend.llm import generate_response
from backend.tts import synthesize

async def handle_connection(websocket):

    silence_count = 0
    audio_buffer = b''

    while True:

        audio_chunk = await websocket.receive_bytes()

        if is_speech(audio_chunk):

            audio_buffer += audio_chunk
            silence_count = 0

        else:
            silence_count += 1

        if silence_count > 10 and len(audio_buffer) > 0:

            print("User finished speaking")

            text = transcribe(audio_buffer)

            print("User said:", text)

            response = generate_response(text)

            print("AI response:", response)

            synthesize(response)

            audio_buffer = b''