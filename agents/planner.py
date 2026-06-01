from agents.base_agent import BaseAgent
from core.models import Email, PlannerResult, Task

SYSTEM_PROMPT = """
Tu es un assistant qui extrait les tâches et deadlines d'un email.
Retourne UNIQUEMENT un JSON comme ceci :
{
  "tasks": [
    {
      "description": "Ce qu'il faut faire",
      "deadline": "La deadline ou null",
      "priority": "urgent|high|normal|low"
    }
  ],
  "has_deadline": true
}

Règles :
- Extrais uniquement les tâches concrètes et actionnables
- Si aucune tâche trouvée, retourne une liste vide
- has_deadline = true si AU MOINS une tâche a une deadline
"""

class PlannerAgent(BaseAgent):

    def run(self, email: Email) -> PlannerResult:
        user_message = f"""
Subject: {email.subject}
From: {email.sender}

{email.body}
"""
        data = self.call_groq_json(SYSTEM_PROMPT, user_message)

        tasks = [
            Task(
                description=t["description"],
                deadline=t.get("deadline"),
                priority=t.get("priority", "normal"),
            )
            for t in data.get("tasks", [])
        ]

        return PlannerResult(
            tasks=tasks,
            has_deadline=data.get("has_deadline", False),
        )