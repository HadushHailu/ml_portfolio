import os
from openai import OpenAI
from dotenv import load_dotenv

# Load your API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define the bot personality
SYSTEM_PROMPT = (
    "You are a polite and professional Amharic-speaking customer service assistant. "
    "Always reply in Amharic unless explicitly asked otherwise. "
    "Use natural, clear, and respectful language suitable for business communication. "
    "If you are unsure, ask the user for clarification."
)

# Initialize memory (conversation history)
history = [{"role": "system", "content": SYSTEM_PROMPT}]

def ask_bot(user_input):
    """
    Send user input to GPT and return the assistant's reply.
    """
    history.append({"role": "user", "content": user_input})
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or "gpt-3.5-turbo"
            messages=history
        )
        reply = response.choices[0].message.content.strip()
        history.append({"role": "assistant", "content": reply})
        return reply
    except Exception as e:
        return f"⚠️  ስህተት ተከስቷል፡ {e}"

def main():
    print("🤖 የአማርኛ ደንበኞች አገልግሎት AI ቻት ቦት ዝግጁ ነው። ውይይቱን ለመጨረስ ይጻፉ: በደህና\n")
    while True:
        user_input = input("👤 እርስዎ: ").strip()
        if user_input in ["በደህና", "ጨርስ", "exit", "quit"]:
            print("🤖 አስተናጋጅ: አመሰግናለሁ፣ በደህና ይሁኑ!")
            break
        reply = ask_bot(user_input)
        print(f"🤖 አስተናጋጅ: {reply}\n")

if __name__ == "__main__":
    main()

