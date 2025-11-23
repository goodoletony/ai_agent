import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    user_prompt = " ".join(sys.argv[1:])

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    if len(sys.argv) < 2:
        print("Error. No argument provided.")
        sys.exit(1)

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: No GEMINI_API_KEY found in current environment.")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
    )

    if "--verbose" in user_prompt:
        print(response.text)
        print(f"User prompt: {user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")
    else:
        pass

    # print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
