from google import genai
import os
import sys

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
print("Enter your prompt (in Tigrinya or any language):")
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
        contents=user_input_prompt
    )

    # Print the model's response
    print("🤖 Gemini Response:\n")
    print(response.text)

except Exception as e:
    # This block handles any errors, including 503 errors from the server.
    print(f"\nAn API error occurred: {e}")
    print("Suggestion: If the error is '503 UNAVAILABLE,' please wait a few minutes and try again.")
