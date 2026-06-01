import pytest
import json
from unittest.mock import patch, MagicMock
from core.models import Email, EmailCategory
from agents.classifier import ClassifierAgent
from agents.summarizer import SummarizerAgent
from agents.responder import ResponderAgent
from agents.planner import PlannerAgent


# ── Email de test ─────────────────────────────────────────

@pytest.fixture
def email_complaint():
    return Email(
        subject="Problème avec ma commande #12345",
        sender="client@gmail.com",
        body="Bonjour, je n'ai pas reçu ma commande. Je veux un remboursement avant vendredi."
    )

@pytest.fixture
def email_simple():
    return Email(
        subject="Merci pour votre aide",
        sender="user@gmail.com",
        body="Juste pour dire merci, tout est réglé !"
    )


# ── Helper ────────────────────────────────────────────────

def mock_groq(payload: dict):
    mock = MagicMock()
    mock.choices[0].message.content = json.dumps(payload)
    return mock


# ── Tests Classifier ──────────────────────────────────────

class TestClassifier:

    def test_classifie_complaint(self, email_complaint):
        payload = {
            "category": "complaint",
            "confidence": 0.95,
            "reasoning": "Le client exprime une insatisfaction."
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = ClassifierAgent()
            result = agent.run(email_complaint)

        assert result.category == EmailCategory.COMPLAINT
        assert result.confidence == 0.95
        assert result.reasoning != ""

    def test_confidence_entre_0_et_1(self, email_complaint):
        payload = {
            "category": "support",
            "confidence": 0.80,
            "reasoning": "Demande d'aide."
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = ClassifierAgent()
            result = agent.run(email_complaint)

        assert 0.0 <= result.confidence <= 1.0

    def test_erreur_si_json_invalide(self, email_complaint):
        mock = MagicMock()
        mock.choices[0].message.content = "Désolé je ne peux pas répondre."
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock
            agent = ClassifierAgent()
            with pytest.raises(ValueError):
                agent.run(email_complaint)


# ── Tests Summarizer ──────────────────────────────────────

class TestSummarizer:

    def test_retourne_resume_et_points(self, email_complaint):
        payload = {
            "summary": "Client mécontent. Commande non reçue. Remboursement demandé.",
            "key_points": ["Commande non livrée", "Remboursement avant vendredi"]
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = SummarizerAgent()
            result = agent.run(email_complaint)

        assert result.summary != ""
        assert len(result.key_points) >= 1

    def test_points_cles_sont_une_liste(self, email_complaint):
        payload = {
            "summary": "Email simple.",
            "key_points": ["Point 1", "Point 2"]
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = SummarizerAgent()
            result = agent.run(email_complaint)

        assert isinstance(result.key_points, list)


# ── Tests Responder ───────────────────────────────────────

class TestResponder:

    def test_retourne_reponse_et_ton(self, email_complaint):
        payload = {
            "draft_reply": "Cher client, nous allons traiter votre demande.",
            "tone": "professional"
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = ResponderAgent()
            result = agent.run(email_complaint)

        assert result.draft_reply != ""
        assert result.tone in ["professional", "friendly", "formal"]


# ── Tests Planner ─────────────────────────────────────────

class TestPlanner:

    def test_extrait_taches(self, email_complaint):
        payload = {
            "tasks": [
                {"description": "Rembourser le client", "deadline": "vendredi", "priority": "high"}
            ],
            "has_deadline": True
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = PlannerAgent()
            result = agent.run(email_complaint)

        assert len(result.tasks) == 1
        assert result.has_deadline is True
        assert result.tasks[0].description == "Rembourser le client"

    def test_liste_vide_si_pas_de_taches(self, email_simple):
        payload = {
            "tasks": [],
            "has_deadline": False
        }
        with patch("agents.base_agent.Groq") as MockGroq:
            MockGroq.return_value.chat.completions.create.return_value = mock_groq(payload)
            agent = PlannerAgent()
            result = agent.run(email_simple)

        assert result.tasks == []
        assert result.has_deadline is False