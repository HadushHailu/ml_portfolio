import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
from faster_whisper import WhisperModel
from gtts import gTTS
import simpleaudio as sa
from openai import OpenAI
import tempfile, os

# -------------------------------
# CONFIG
# -------------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or "YOUR_OPENAI_API_KEY"
client = OpenAI(api_key=OPENAI_API_KEY)
model_stt = WhisperModel("small")   # try "medium" for higher accuracy

# -------------------------------
# RECORD AUDIO
# -------------------------------
def record_audio(duration=5, fs=16000):
    print("🎤 Speak now...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
    sd.wait()
    write("input.wav", fs, recording)
    print("✅ Recording saved -> input.wav")

# -------------------------------
# SPEECH TO TEXT
# -------------------------------
def transcribe_amharic(path="input.wav"):
    segments, info = model_stt.transcribe(path, language="am")
    text = " ".join([s.text for s in segments])
    print(f"📝 Transcribed: {text}")
    return text.strip()

# -------------------------------
# LLM RESPONSE (GPT-4o)
# -------------------------------
def generate_response(prompt):
    print("🤖 Generating reply...")
    messages = [
        {
            "role": "system",
            "content": (
                "You are a polite, professional Amharic-speaking customer service agent. "
                "Respond clearly, naturally, and concisely in Amharic."
            ),
        },
        {"role": "user", "content": prompt},
    ]
    resp = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    reply = resp.choices[0].message.content.strip()
    print(f"💬 AI: {reply}")
    return reply

# -------------------------------
# TEXT TO SPEECH (Amharic)
# -------------------------------
def speak_amharic(text):
    print("🔊 Speaking reply...")
    # gTTS creates mp3 → convert to wav for simpleaudio
    tts = gTTS(text=text, lang="am")
    tmp_mp3 = tempfile.mktemp(suffix=".mp3")
    tmp_wav = tempfile.mktemp(suffix=".wav")
    tts.save(tmp_mp3)

    # Convert mp3→wav using ffmpeg if available
    os.system(f"ffmpeg -y -i {tmp_mp3} -ar 16000 -ac 1 {tmp_wav} > /dev/null 2>&1")

    wave_obj = sa.WaveObject.from_wave_file(tmp_wav)
    play_obj = wave_obj.play()
    play_obj.wait_done()

    os.remove(tmp_mp3)
    os.remove(tmp_wav)

# -------------------------------
# MAIN LOOP
# -------------------------------
if __name__ == "__main__":
    while True:
        record_audio(duration=5)
        user_text = transcribe_amharic()
        if not user_text:
            print("❌ No speech detected.")
            continue
        if any(x in user_text for x in ["ውድ", "ቁጥር", "ጨርስ", "ይቀጥሉ"]):
            print("👋 Exiting session.")
            break
        reply = generate_response(user_text)
        speak_amharic(reply)
        print("-" * 50)

