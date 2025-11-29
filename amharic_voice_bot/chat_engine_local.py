import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("LLAMA_MODEL", "llama3")

SYSTEM_PROMPT = (
    "You are a polite, professional Amharic-speaking customer-service agent. "
    "Always reply in Amharic. Keep answers short, clear, and helpful."
)

history = [{"role": "system", "content": SYSTEM_PROMPT}]

def ask_local_llama(user_input):
    history.append({"role": "user", "content": user_input})

    payload = {
        "model": MODEL,
        "messages": history,
        "stream": True
    }

    try:
        # stream=True gives JSON objects per line
        with requests.post("http://localhost:11434/api/chat", json=payload, stream=True) as resp:
            resp.raise_for_status()
            reply_text = ""
            for line in resp.iter_lines():
                if not line:
                    continue
                data = json.loads(line.decode("utf-8"))
                if "message" in data and "content" in data["message"]:
                    reply_text += data["message"]["content"]
                elif data.get("done"):
                    break
            if not reply_text.strip():
                reply_text = "(ምንም መልስ አልተመለሰም)"
            history.append({"role": "assistant", "content": reply_text})
            return reply_text
    except Exception as e:
        return f"⚠️  ስህተት ተከስቷል፡ {e}"

def main():
    print("🤖 የአማርኛ ደንበኞች አገልግሎት Llama 3 ቻት ቦት ተነሳ። ውይይቱን ለመጨረስ ይጻፉ: በደህና\n")
    while True:
        user_input = input("👤 እርስዎ: ").strip()
        if user_input in ["በደህና", "ጨርስ", "exit", "quit"]:
            print("🤖 አስተናጋጅ: አመሰግናለሁ፣ በደህና ይሁኑ!")
            break
        reply = ask_local_llama(user_input)
        print(f"🤖 አስተናጋጅ: {reply}\n")

if __name__ == "__main__":
    main()

