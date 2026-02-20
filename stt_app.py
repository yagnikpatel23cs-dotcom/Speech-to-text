import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os

model = whisper.load_model("base")

def record_audio(duration=5, fs=44100):
    print("🎤 Recording... Speak now!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    print("✅ Recording finished!")

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    write(temp_file.name, fs, recording)
    return temp_file.name

def transcribe_file(file_path):
    print("🧠 Transcribing...")
    result = model.transcribe(file_path)
    print("\n📝 Transcription:")
    print(result["text"])
    return result["text"]

if __name__ == "__main__":
    print("========== Whisper Speech-to-Text ==========")
    print("1️⃣  Record from Microphone")
    print("2️⃣  Transcribe Audio File")

    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        audio_path = record_audio()
        transcribe_file(audio_path)
        os.remove(audio_path)

    elif choice == "2":
        path = input("Enter audio file path: ")
        if os.path.exists(path):
            transcribe_file(path)
        else:
            print("❌ File not found!")

    else:
        print("❌ Invalid choice.")``