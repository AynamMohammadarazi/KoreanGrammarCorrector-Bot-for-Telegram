import os
import logging
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    logging.error("GEMINI_API_KEY not found in environment variables.")

def grammer_correction(text: str) -> str:
    """
    Corrects grammar in the given text using Gemini API.
    Returns None if the text is already correct, otherwise returns the corrected text.
    """
    logging.info("Starting grammar correction for input: %r", text)
    prompt = (
        "Correct grammar in the given text while keeping meaning and style.\n\n"
        "Rules:\n"
        "1. If already correct, return exactly: correct\n"
        "2. Fix only grammar, spelling, punctuation, tense, sentence structure\n"
        "3. Do NOT rephrase or change words unless truly wrong\n"
        "4. For Korean: do NOT alter valid spacing, politeness, or word choice\n"
        "5. Output ONLY \"correct\" or the corrected text\n\n"
        "Examples:\n"
        "Input: 저는 어제 책을 읽었어요.  \nOutput: correct\n\n"
        "Input: I goes to school yesterday.  \nOutput: I went to school yesterday.\n\n"
        "Input: 가격이 너무 비싸서 몇 개만 샀어요.  \nOutput: correct\n\n"
        f"Now process: {text}"
    )

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        logging.debug("Gemini client initialized.")
        model = "gemini-3.8-flash"
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)],
            ),
        ]
        generate_content_config = types.GenerateContentConfig()

        logging.info("Sending request to Gemini API.")
        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=generate_content_config,
        )
        response_text = response.text
        logging.info("Received response from Gemini API: %r", response_text)
    except Exception as e:
        logging.exception("Error during grammar correction: %s", e)
        return None

    if response_text.strip().lower() == "correct":
        logging.info("Input text is already correct.")
        return None
    else:
        corrected = response_text.strip()
        logging.info("Corrected text: %r", corrected)
        return corrected

