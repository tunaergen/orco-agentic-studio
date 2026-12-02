import os
from openai import OpenAI
from .base_agent import Agent


class MarketingAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Marketing",
            model="openai/gpt-oss-120b",
            prompt_file="prompts/marketing.txt",
        )
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY bulunamadı. .env dosyasını kontrol et.")
            
        self._client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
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