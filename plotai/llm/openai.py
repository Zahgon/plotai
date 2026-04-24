import os
import openai

from dotenv import load_dotenv

load_dotenv()


class ChatGPT:

    temperature = 0
    max_tokens = 1000
    top_p = 1
    frequency_penalty = 0
    presence_penalty = 0.6
    model = "gpt-3.5-turbo"

    def __init__(self, model: str):
        raise NotImplementedError

    @property
    def _default_params(self):
        pass

    def chat(self, prompt):
        pass
