from agents.base_agent import BaseAgent
from core.models import Email, ClassificationResult, EmailCategory

SYSTEM_PROMPT = """
Tu es un expert en classification d'emails.
Analyse l'email et retourne UNIQUEMENT un JSON comme ceci :
{
  "category": "urgent|complaint|support|information_request|sales|spam|other",
  "confidence": 0.95,
  "reasoning": "Une phrase qui explique ton choix"
}
"""

class ClassifierAgent(BaseAgent):

    def run(self, email: Email) -> ClassificationResult:
        user_message = f"""
Subject: {email.subject}
From: {email.sender}

{email.body}
"""
        data = self.call_groq_json(SYSTEM_PROMPT, user_message)

        return ClassificationResult(
            category=EmailCategory(data["category"]),
            confidence=float(data["confidence"]),
            reasoning=data["reasoning"],
        )