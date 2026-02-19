# 🧑‍💻 AI Mock Interview Simulator

An interactive mock interview simulator powered by **Google Gemini 2.5 Flash** and built with **Streamlit**. Practice for your next job interview by answering AI-generated questions and receiving detailed, personalized feedback.

---

## 📸 Demo

> Select your role → Answer questions → Get evaluated instantly

---

## ✨ Features

- 🎯 **Custom Job Roles** — Enter any role (e.g. Data Scientist, Backend Engineer, Product Manager)
- 📊 **Experience Levels** — Choose between Beginner, Intermediate, or Advanced
- 🔢 **Flexible Question Count** — Pick between 3 to 7 questions per session
- 🗣️ **Behavioral / HR Questions** — Optionally include soft-skill and HR questions alongside technical ones
- 🌐 **Language Support** — Questions can be generated in English or Roman Urdu
- 📋 **AI Evaluation** — Each answer is scored out of 10 with strengths, weaknesses, and improvement tips
- 💾 **Download Results** — Export your full interview session as a JSON file

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python 3.9+](https://www.python.org/) | Core language |
| [Streamlit](https://streamlit.io/) | Web UI framework |
| [Google Gemini 2.5 Flash](https://ai.google.dev/) | LLM for question generation & evaluation |
| [google-genai](https://pypi.org/project/google-genai/) | Official Gemini Python SDK |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/M-Fahad27/ai-mock-interviewer_Gemini
cd ai-mock-interviewer_Gemini
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash   # optional, this is the default
```

> Get your free Gemini API key at [https://aistudio.google.com/](https://aistudio.google.com/)

### 4. Run the app

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
ai-mock-interview-simulator/
│
├── app.py               # Main Streamlit application
├── .env                 # API keys (never commit this)
├── requirements.txt     # Python dependencies
└── README.md            # You are here
```

---

## 📦 Requirements

```
streamlit
google-genai
python-dotenv
```

Or install directly:

```bash
pip install streamlit google-genai python-dotenv
```

---

## 🧠 How It Works

1. **Configure** your interview — select role, level, number of questions, and preferences
2. **Start** — Gemini generates tailored interview questions based on your settings
3. **Answer** — Questions appear one at a time; type and submit your answer for each
4. **Evaluate** — Once all answers are submitted, Gemini evaluates each response with:
   - Score out of 10
   - Strengths in your answer
   - Weaknesses to address
   - One concrete improvement tip
5. **Download** — Save the full session (questions + answers + evaluation) as a JSON file

---

## ⚙️ Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GEMINI_API_KEY` | ✅ Yes | — | Your Google Gemini API key |
| `GEMINI_MODEL` | ❌ No | `gemini-2.5-flash` | Gemini model to use |

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request for:

- New language support
- Additional question categories (e.g. system design, DSA)
- UI improvements
- Voice input/output support

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👤 Author

Built with ❤️ using Gemini API and Streamlit.  
Feel free to connect on [LinkedIn](#) or star ⭐ the repo if you found it useful!
