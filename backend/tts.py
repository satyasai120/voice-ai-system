import pyttsx3

engine = pyttsx3.init()

def synthesize(text):
    engine.say(text)
    engine.runAndWait()