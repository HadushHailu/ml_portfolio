from google import genai
# We need to import 'types' to define the configuration object
from google.genai import types 
import os
import sys

# ----------------------------------------------------
# 1. DEFINE THE SYSTEM INSTRUCTION
# This instruction is passed to the model to define its persona and rules.
# It makes the model act as a Tigrinya expert and enforce output language.
# ----------------------------------------------------
SYSTEM_INSTRUCTION = "You are an expert in Amharic and must only respond in Amharic. If the user provides a prompt in another language, you must still translate or respond to the content using the Amharic language only."
# ----------------------------------------------------

# Ensure the gemini package is installed and the API key is set in your environment
# The client automatically uses the GEMINI_API_KEY from your environment variables.
try:
    client = genai.Client()
except Exception:
    print("Error: Could not initialize the Gemini client.")
    print("Please ensure you have the 'google-genai' library installed and the GEMINI_API_KEY environment variable is set.")
    sys.exit(1)


# --- Interactive Input ---
# Prompt the user to enter their question
print("-------------------------------------------------------")
print(f"System Instruction Applied: '{SYSTEM_INSTRUCTION}'")
print("Enter your prompt (e.g., 'What is the highest mountain in the world?'):")
user_input_prompt = input(">>> ")
print("-------------------------------------------------------")
# --- End Interactive Input ---

# Check if the input is empty
if not user_input_prompt.strip():
    print("No prompt entered. Exiting.")
    sys.exit(0)

try:
    # Call the API using the user's input
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input_prompt,
        # 2. PASS THE SYSTEM INSTRUCTION IN THE CONFIG OBJECT
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION
        )
    )

    # Print the model's response
    print("🤖 Gemini Response (in Tigrinya):\n")
    print(response.text)

except Exception as e:
    # This block handles any errors, including 503 errors from the server.
    print(f"\nAn API error occurred: {e}")
    print("Suggestion: If the error is '503 UNAVAILABLE,' please wait a few minutes and try again.")
    sys.exit(1)
