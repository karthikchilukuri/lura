from voice.speech_to_text import listen
from voice.text_to_speech import speak 
import webrtcvad

def get_voice_input():
    return listen()

def speak_output(text):
    speak(text)