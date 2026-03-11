'''
import whisper
import pyttsx3
import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile
from ai.ai_chat import ai_chat

model = whisper.load_model("base")
engine = pyttsx3.init()

def record_audio(duration=5, sample_rate=16000):
    print("🎤 Speak now...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()
    return sample_rate, recording


def speech_to_text():
    sample_rate, audio = record_audio()

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_audio:
        wav.write(temp_audio.name, sample_rate, audio)
        result = model.transcribe(temp_audio.name)

    return result["text"]


def speak(text):
    print("🤖 AI:", text)

    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def main():
    while True:

        user_input = speech_to_text()
        print("🧑 You:", user_input)

        if "exit" in user_input.lower():
            break

        response = ai_chat(user_input)

        speak(response)


if __name__ == "__main__":
    main() 
'''