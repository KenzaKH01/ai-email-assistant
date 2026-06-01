from dotenv import load_dotenv
load_dotenv()

from core.gmail_reader import get_emails_by_category
from core.orchestrator import Orchestrator


def afficher_resultat(email, result):
    print("\n" + "═" * 50)
    print(f"📧 De      : {email.sender}")
    print(f"   Sujet   : {email.subject}")

    if result.classification:
        c = result.classification
        print(f"\n🏷️  Catégorie : {c.category.value.upper()} ({c.confidence:.0%})")
        print(f"   Raison   : {c.reasoning}")

    if result.summary:
        s = result.summary
        print(f"\n📝 Résumé :")
        print(f"   {s.summary}")
        print(f"\n   Points clés :")
        for point in s.key_points:
            print(f"   • {point}")

    if result.responder:
        r = result.responder
        print(f"\n✍️  Réponse suggérée (ton : {r.tone}) :")
        print("   " + "─" * 40)
        for line in r.draft_reply.strip().split("\n"):
            print(f"   {line}")

    if result.planner:
        p = result.planner
        print(f"\n📅 Tâches ({len(p.tasks)} trouvée(s)) :")
        if p.tasks:
            for task in p.tasks:
                deadline = f" — deadline : {task.deadline}" if task.deadline else ""
                print(f"   [ ] [{task.priority.upper():6}] {task.description}{deadline}")
        else:
            print("   Aucune tâche trouvée.")

    print("═" * 50)


def main():
    print("\n" + "═" * 50)
    print("   📧  AI Email Assistant — Gmail Mode")
    print("═" * 50)

    print("\nQuelle catégorie Gmail veux-tu traiter ?")
    print("1. INBOX  — Boîte de réception")
    print("2. UNREAD — Emails non lus")
    print("3. SPAM   — Spam")

    choix = input("\nTon choix (1/2/3) : ").strip()
    categories = {"1": "INBOX", "2": "UNREAD", "3": "SPAM"}
    category = categories.get(choix, "INBOX")

    nb = input("Combien d'emails traiter ? (défaut: 3) : ").strip()
    max_emails = int(nb) if nb.isdigit() else 3

    print(f"\n📥 Récupération des emails ({category})...")
    emails = get_emails_by_category(category=category, max_emails=max_emails)

    if not emails:
        print("Aucun email à traiter.")
        return

    print(f"✅ {len(emails)} email(s) trouvé(s) !\n")

    orchestrator = Orchestrator()

    for i, email in enumerate(emails, 1):
        print(f"\n[{i}/{len(emails)}] Traitement en cours...")
        result = orchestrator.process(email, agents=["all"])
        afficher_resultat(email, result)

    print(f"\n✅ {len(emails)} email(s) traité(s) avec succès !")


if __name__ == "__main__":
    main()