import webrtcvad

vad = webrtcvad.Vad(2)

def is_speech(audio_bytes, sample_rate=16000):

    frame_duration = 30 
    bytes_per_frame = int(sample_rate * frame_duration / 1000) * 2

    if len(audio_bytes) < bytes_per_frame:
        return False

    return vad.is_speech(audio_bytes[:bytes_per_frame], sample_rate)