import whisper
import pyttsx3
import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile
import requests
import time

API_URL = "http://localhost:8000/chat"

model = whisper.load_model("tiny")


def record_audio(duration=2, sample_rate=16000):

    print("🎤 Speak now...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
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

        user_input = speech_to_text().strip()

        if not user_input:
            print("⚠️ No speech detected")
            continue

        print("🧑 You:", user_input)

        if "exit" in user_input.lower():
            break

        try:

            response = requests.post(
                API_URL,
                json={"message": user_input}
            )

            if response.status_code != 200:
                print("API Error:", response.text)
                continue

            ai_response = response.json()["response"]

            speak(ai_response)
            time.sleep(1)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()


