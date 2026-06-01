import os
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from core.models import Email

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")

def get_gmail_service():
    """Connexion à Gmail avec OAuth."""
    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def get_emails_by_category(category: str = "INBOX", max_emails: int = 5) -> list[Email]:
    """
    Récupère les emails d'une catégorie Gmail.

    Categories disponibles :
    - INBOX     → Boîte de réception
    - SPAM      → Spam
    - SENT      → Envoyés
    - UNREAD    → Non lus
    """
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=[category],
        maxResults=max_emails
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        print(f"Aucun email trouvé dans la catégorie : {category}")
        return []

    emails = []
    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        headers = msg_data["payload"]["headers"]
        subject = next((h["value"] for h in headers if h["name"] == "Subject"), "Sans sujet")
        sender  = next((h["value"] for h in headers if h["name"] == "From"), "Inconnu")
        body    = get_body(msg_data)

        emails.append(Email(
            subject=subject,
            sender=sender,
            body=body
        ))

    return emails


def get_body(msg_data: dict) -> str:
    """Extrait le texte du corps de l'email."""
    payload = msg_data.get("payload", {})

    if "parts" in payload:
        for part in payload["parts"]:
            if part["mimeType"] == "text/plain":
                data = part["body"].get("data", "")
                return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

    body_data = payload.get("body", {}).get("data", "")
    if body_data:
        return base64.urlsafe_b64decode(body_data).decode("utf-8", errors="ignore")

    return ""