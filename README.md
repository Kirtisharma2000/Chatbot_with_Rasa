# Chatbot with Rasa

A conversational AI chatbot built using the Rasa framework, with a Python backend and a custom HTML/CSS frontend interface.

> 🚧 **Status: In Progress** — core bot functionality is built; actively adding intents and improving conversation flows.

---

## 📌 What This Project Does

A rule + ML-based chatbot that understands user intent from natural language input and responds with context-aware replies. Built using Rasa's NLU (Natural Language Understanding) pipeline for intent classification and entity extraction, and Rasa Core for dialogue management.

---

## ⚙️ Tech Stack

| Layer | Tools |
|---|---|
| Chatbot Framework | Rasa |
| Backend | Python, Flask |
| Frontend | HTML, CSS |
| Language | Python |

---

## 🗂️ Project Structure

```
Chatbot_with_Rasa/
├── rasa_bot/           # All Rasa config files
│   ├── data/           # Training data (NLU + stories)
│   ├── domain.yml      # Intents, entities, responses
│   ├── config.yml      # NLU pipeline + policy config
│   └── actions/        # Custom action server
├── backend/            # Flask backend connecting Rasa to frontend
├── requirements.txt    # All dependencies
└── .gitignore
```

---

## 🧠 How It Works

**1. NLU (Understanding)**
- User message is passed through Rasa's NLU pipeline
- Pipeline classifies the **intent** (what the user wants) and extracts **entities** (key information)

**2. Dialogue Management**
- Rasa Core decides the next action based on conversation history and trained stories
- Uses ML-based policies to handle multi-turn conversations

**3. Response**
- Bot sends the appropriate response back through the Flask backend to the frontend UI

---

## 🚀 How to Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/Kirtisharma2000/Chatbot_with_Rasa.git
cd Chatbot_with_Rasa

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the Rasa model
cd rasa_bot
rasa train

# 4. Start the Rasa action server (in a separate terminal)
rasa run actions

# 5. Start the Flask backend (in another terminal)
cd ../backend
python app.py
```

Then open `http://localhost:5000` in your browser to chat.

---

## 📋 Planned Features (In Progress)

- [ ] Add more intents and training examples
- [ ] Improve multi-turn conversation handling
- [ ] Connect to external API for dynamic responses
- [ ] Deploy online
