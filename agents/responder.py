from agents.base_agent import BaseAgent
from core.models import Email, ResponderResult, ClassificationResult

SYSTEM_PROMPT = """
Tu es un assistant email professionnel.
Rédige une réponse à l'email et retourne UNIQUEMENT un JSON comme ceci :
{
  "draft_reply": "Le texte complet de la réponse",
  "tone": "professional|friendly|formal"
}

Règles :
- Adapte le ton selon la catégorie de l'email
- Réponds dans la même langue que l'email
- Maximum 5 phrases
- Utilise [VOTRE NOM] et [DATE] comme placeholders
"""

class ResponderAgent(BaseAgent):

    def run(
        self,
        email: Email,
        classification: ClassificationResult | None = None,
    ) -> ResponderResult:

        context = ""
        if classification:
            context = f"\nCatégorie de l'email : {classification.category.value}"

        user_message = f"""
Subject: {email.subject}
From: {email.sender}
{context}

--- EMAIL ---
{email.body}
--- FIN ---

Rédige une réponse à cet email.
"""
        data = self.call_groq_json(SYSTEM_PROMPT, user_message)

        return ResponderResult(
            draft_reply=data["draft_reply"],
            tone=data["tone"],
        )