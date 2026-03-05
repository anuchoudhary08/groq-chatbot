# 🤖 Groq AI Chatbot

## 📌 What It Does
A conversational AI chatbot built with Python and Groq API.
Supports multi-turn conversations — remembers chat history!

---

## 🛠️ Tech Stack
- Python
- Groq API (LLaMA 3.3 70B model)
- python-dotenv

---

## ⚙️ How to Run

**Step 1 — Clone the repo:**
```bash
git clone https://github.com/anuchoudhary08/groq-chatbot.git
cd groq-chatbot
```

**Step 2 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 3 — Add your API key:**
Create a `.env` file and add:
```
GROQ_API_KEY=your_groq_api_key_here
```

**Step 4 — Run:**
```bash
python chatbot.py
```

---

## 💬 Example Output
```
🤖 Groq Chatbot Started! Type 'quit' to exit.

You: What is machine learning?
🤖 Bot: Machine learning is a subset of AI that enables 
systems to learn from data and improve automatically...

You: quit
Goodbye! 👋
```

---

## 💡 What I Learned
- Integrating third party AI APIs in Python
- Managing API keys securely using .env files
- Building multi-turn conversation logic
- Working with Groq's LLaMA model