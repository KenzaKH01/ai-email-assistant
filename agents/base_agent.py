import json
import os
from abc import ABC, abstractmethod
from groq import Groq
from dotenv import load_dotenv
from core.models import Email

load_dotenv()


class BaseAgent(ABC):

    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model = "llama-3.3-70b-versatile"

    def call_groq(self, system_prompt: str, user_message: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ]
        )
        return response.choices[0].message.content

    def call_groq_json(self, system_prompt: str, user_message: str) -> dict:
        raw = self.call_groq(system_prompt, user_message)
        try:
            cleaned = raw.strip()
            cleaned = cleaned.removeprefix("```json")
            cleaned = cleaned.removeprefix("```")
            cleaned = cleaned.removesuffix("```")
            cleaned = cleaned.strip()
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"Réponse invalide : {raw}") from e

    @abstractmethod
    def run(self, email: Email):
        ...