from dotenv import load_dotenv
load_dotenv()

from core.models import Email
from core.orchestrator import Orchestrator


def afficher_resultat(result):
    print("\n" + "═" * 50)

    if result.classification:
        c = result.classification
        print(f"\n🏷️  Catégorie   : {c.category.value.upper()}")
        print(f"   Confiance   : {c.confidence:.0%}")
        print(f"   Raison      : {c.reasoning}")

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

    print("\n" + "═" * 50)


def main():
    print("\n" + "═" * 50)
    print("   📧  AI Email Assistant — Multi-Agent")
    print("═" * 50)

    print("\nEntrez les détails de l'email :\n")
    subject = input("Sujet    : ").strip()
    sender  = input("Expéditeur : ").strip()
    print("Corps (appuyez 2 fois sur Entrée pour terminer) :")

    lines = []
    empty_count = 0
    while empty_count < 1:
        line = input()
        if line == "":
            empty_count += 1
        else:
            empty_count = 0
            lines.append(line)

    email = Email(
        subject=subject,
        sender=sender,
        body="\n".join(lines)
    )

    orchestrator = Orchestrator()
    result = orchestrator.process(email, agents=["all"])
    afficher_resultat(result)


if __name__ == "__main__":
    main()