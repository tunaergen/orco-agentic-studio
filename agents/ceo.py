import os
from openai import OpenAI
from .base_agent import Agent


class CEOAgent(Agent):
    def __init__(self):
        super().__init__(
            name="CEO",
            model="openrouter/free", # OpenRouter'ın ücretsiz model yönlendiricisi
            prompt_file="prompts/ceo.txt",
        )
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY bulunamadı. .env dosyasını kontrol et.")
            
        self._client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key
        )

    def respond(self, input_text: str) -> str:
        completion = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": f"Proposal to evaluate:\n{input_text}"},
            ],
        )
        return completion.choices[0].message.content