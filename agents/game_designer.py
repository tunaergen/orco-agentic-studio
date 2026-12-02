import os
from openai import OpenAI
from .base_agent import Agent


class GameDesignerAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Game Designer",
            model="openai/gpt-oss-120b",
            prompt_file="prompts/game_designer.txt",
        )
        self._client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=os.getenv("GROQ_API_KEY")
        )

    def respond(self, input_text: str) -> str:
        completion = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": f"Feature request:\n{input_text}"},
            ],
        )
        return completion.choices[0].message.content