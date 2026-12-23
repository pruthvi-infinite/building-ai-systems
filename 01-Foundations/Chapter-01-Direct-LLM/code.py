import os
from google import genai


def main() -> None:
    # 1. Read the API key from the environment.
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Configure it before running this script."
        )

    # 2. Initialize the Gemini client.
    client = genai.Client(api_key=api_key)

    # 3. Define the prompt.
    prompt = "Explain kemotherapy in simple terms."

    # 4. Send the prompt directly to the model.
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    # 5. Display the generated text.
    print("\nGenerated response:\n")
    print(response.text or "(The model returned no text.)")


if __name__ == "__main__":
    main()
