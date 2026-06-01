from core.models import Email, ProcessedEmail
from agents.classifier import ClassifierAgent
from agents.summarizer import SummarizerAgent
from agents.responder import ResponderAgent
from agents.planner import PlannerAgent


class Orchestrator:

    def __init__(self):
        self.classifier = ClassifierAgent()
        self.summarizer = SummarizerAgent()
        self.responder = ResponderAgent()
        self.planner = PlannerAgent()

    def process(self, email: Email, agents: list[str] = None) -> ProcessedEmail:

        if agents is None or "all" in agents:
            agents = ["classifier", "summarizer", "responder", "planner"]

        result = ProcessedEmail(email=email)
        classification = None

        print(f"\n📧 Traitement : {email.subject[:60]}...")

        if "classifier" in agents:
            print("  🏷️  Classification...", end=" ", flush=True)
            classification = self.classifier.run(email)
            result.classification = classification
            print(f"→ {classification.category.value}")

        if "summarizer" in agents:
            print("  📝  Résumé...", end=" ", flush=True)
            result.summary = self.summarizer.run(email)
            print("✅")

        if "responder" in agents:
            print("  ✍️   Rédaction réponse...", end=" ", flush=True)
            result.responder = self.responder.run(email, classification)
            print("✅")

        if "planner" in agents:
            print("  📅  Extraction tâches...", end=" ", flush=True)
            result.planner = self.planner.run(email)
            print(f"→ {len(result.planner.tasks)} tâche(s)")

        return result