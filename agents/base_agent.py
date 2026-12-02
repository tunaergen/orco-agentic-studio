import os
from dotenv import load_dotenv

load_dotenv()


class Agent:
    def __init__(self, name: str, model: str, prompt_file: str):
        self._name = name
        self._model = model
        self._system_prompt = self._load_prompt(prompt_file)

    def _load_prompt(self, filepath: str) -> str:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()

    @property
    def name(self) -> str:
        return self._name

    @property
    def model(self) -> str:
        return self._model

    def respond(self, input_text: str) -> str:
        raise NotImplementedError("Subclasses must implement respond()")