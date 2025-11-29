from google import genai
import os

client = genai.Client()
# Assuming client = genai.Client() is already initialized

# 1. Start a new chat session
chat = client.chats.create(model="gemini-2.5-flash")

# 2. First message
user_input_1 = "ኣንታ፣ ናይ ክልተ ዓረፍተ-ነገር ዛንታ ጀምረለይ።" # "Hey, start a two-sentence story for me (male form)."
print(f"**You:** {user_input_1}")

response_1 = chat.send_message(user_input_1)
print(f"**Chatbot:** {response_1.text}\n")

# 3. Second message (The model uses the history to respond contextually)
user_input_2 = "ደሓርከ እንታይ ኮነ?" # "Then what happened?"
print(f"**You:** {user_input_2}")

response_2 = chat.send_message(user_input_2)
print(f"**Chatbot:** {response_2.text}")
