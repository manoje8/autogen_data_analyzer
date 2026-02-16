import os

from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")

def get_openai_client():
    openai_model_client = OpenAIChatCompletionClient(
        api_key=API_KEY,
        model=MODEL_NAME,
    )

    return openai_model_client