from agents.base_agent import BaseAgent
from core.models import Email, SummaryResult

SYSTEM_PROMPT = """
Tu es un expert en résumé d'emails.
Lis l'email et retourne UNIQUEMENT un JSON comme ceci :
{
  "summary": "Résumé en 3 lignes maximum",
  "key_points": ["point 1", "point 2", "point 3"]
}

Règles :
- Maximum 3 lignes pour le résumé
- Entre 2 et 5 points clés
- Réponds dans la même langue que l'email
"""

class SummarizerAgent(BaseAgent):

    def run(self, email: Email) -> SummaryResult:
        user_message = f"""
Subject: {email.subject}
From: {email.sender}

{email.body}
"""
        data = self.call_groq_json(SYSTEM_PROMPT, user_message)

        return SummaryResult(
            summary=data["summary"],
            key_points=data["key_points"],
        )