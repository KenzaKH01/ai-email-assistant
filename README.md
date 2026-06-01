# 📧 AI Email Assistant — Multi-Agent System

> Système multi-agents qui classifie, résume, répond et planifie
> automatiquement les emails grâce à l'IA.

---

## 🎯 C'est quoi ce projet ?

Un système intelligent qui analyse un email et lance automatiquement
4 agents IA en parallèle :

| Agent | Rôle |
|---|---|
| 🏷️ **Classificateur** | Détecte la catégorie : complaint, support, sales... |
| 📝 **Résumeur** | Résume l'email en 3 lignes + points clés |
| ✍️ **Répondeur** | Rédige une réponse professionnelle |
| 📅 **Planificateur** | Extrait les tâches et deadlines |

---

## 🚀 Installation

### 1. Cloner le projet
```bash
git clone https://github.com/KenzaKH01/ai-email-assistant.git
cd ai-email-assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configurer Groq API (gratuit)
- Va sur **console.groq.com**
- Crée un compte → **"API Keys"** → **"Create API Key"**
- Crée un fichier `.env` à la racine : GROQ_API_KEY=ta_clé_groq_ici
### 3. Configurer Gmail API
- Va sur **console.cloud.google.com**
- Crée un projet → Active **Gmail API**
- Crée des identifiants OAuth → **"Application de bureau"**
- Télécharge le JSON et renomme-le `credentials.json`
- Mets `credentials.json` à la racine du projet

### 4. Lancer l'application
```bash
# Mode Gmail — traite tes vrais emails
python gmail_main.py

# Mode manuel — tape un email manuellement
python main.py
```

### 5. Première connexion Gmail
La première fois, une fenêtre s'ouvre dans ton navigateur :
- Connecte-toi avec ton compte Google
- Clique sur **"Autoriser"**
- Reviens dans le terminal — c'est parti ! 🎉

## ⚠️ Fichiers à ne jamais partager
.env              ← ta clé Groq

credentials.json  ← ta clé Gmail

token.json        ← ton token Gmail

Ces fichiers sont dans `.gitignore` — ils ne seront jamais sur GitHub.
