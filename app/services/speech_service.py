from openai import OpenAI
from app.core.config import OPEN_AI_KEY
from pathlib import Path
client  = OpenAI(api_key=OPEN_AI_KEY)

def speech_to_text(audio_file):
    response = client.audio.transcriptions.create(
        file = audio_file,
        model = "gpt-4o-mini-transcribe"
    )
    
    return response.text

def text_to_speech(text):
    response = client.audio.speech.create(
        model = "gpt-4o-mini-tts",
        input = text,
        voice = "alloy"
    )
    output_path = Path("response.mp3")
    response.stream_to_file(output_path)
    
    return output_path