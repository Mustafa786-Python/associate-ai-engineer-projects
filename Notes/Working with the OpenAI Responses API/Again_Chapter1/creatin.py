import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).with_name(".env"), override=True)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Add it to a .env file or your environment."
    )

client = OpenAI(api_key=api_key)

# response = client.responses.create(
#     model="gpt-6-luna",
#     reasoning={"effort": "none"},
#     max_output_tokens=100,
#     instructions="Answer in concise manner",
#     input="Explain LLM to a Child",
# )

# print(response)
