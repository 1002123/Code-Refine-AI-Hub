# 🤖 CodeRefine AI Hub

An AI-powered code intelligence web app built with **FastAPI** + **Groq LLM** + vanilla **HTML/CSS/JS**.

---

## ✨ Features

- 🔍 **Code Review** — Get detailed feedback on your code
- ✏️ **Fix & Rewrite** — Clean up and improve your code
- 🐛 **Debug & Errors** — Find and fix bugs automatically
- 💻 **Code Generation** — Generate code from a description
- 📄 **Text Generation** — AI-powered content writing
- 📝 **Summarization** — Summarize long text instantly
- 🌐 **Code Translation** — Convert code between languages
- ❓ **Q&A** — Ask any question and get clear answers
- 😊 **Sentiment Analysis** — Detect tone and sentiment
- ⭐ **Recommendations** — Get AI-powered suggestions
- 🧠 **Multimodal** — Analyze any kind of input
- 📜 **History** — Every request saved per user login
- 📄 **PDF Export** — Download your output as a PDF

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| AI Model | Groq API (llama-3.1-8b-instant) |
| PDF | ReportLab |

---

## 📁 Project Structure

```
Project/
├── backend/
│   ├── main.py          # FastAPI backend server
│   ├── app.py           # Groq API test script
│   └── .env             # Your API key (never share this!)
└── frontend/
    ├── index.html       # Main app UI
    └── login.html       # Login page
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/yourrepo.git
cd yourrepo
```

### 2. Set up the backend
```bash
cd backend
pip install fastapi uvicorn groq python-dotenv reportlab
```

### 3. Create your `.env` file
Create a file named `.env` inside the `backend/` folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key at 👉 https://console.groq.com

### 4. Start the backend server
```bash
python main.py
```
Server runs at: `http://127.0.0.1:8000`

### 5. Open the frontend
Double-click `frontend/index.html` in File Explorer or open it in your browser.

---

## ⚠️ Important Notes

- Keep the terminal running `main.py` open while using the app
- Never share or commit your `.env` file
- History is saved per user in the browser (localStorage)

---

## 📸 Preview

> Login → Select a feature → Paste your code → Get AI response instantly!

---

## 👨‍💻 Author

Made with ❤️ by **Harsh**
