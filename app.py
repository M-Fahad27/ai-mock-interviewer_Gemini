# flake8: noqa
import os
import streamlit as st
from dotenv import load_dotenv
import time
from google import genai


load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not GEMINI_API_KEY:
    raise RuntimeError("Set GEMINI_API_KEY in .env before running.")

# init client once
client = genai.Client(api_key=GEMINI_API_KEY)


# helper function
def run_gemini(prompt: str) -> str:
    """
    Generate text from Gemini using google-genai Client.
    """
    response = client.models.generate_content(model=GEMINI_MODEL, contents=[prompt])
    return response.text or ""



st.set_page_config(page_title="AI Mock Interview Simulator", layout="centered")
st.title("🧑‍💻 AI Mock Interview Simulator")

role = st.text_input(
    "Job Role (e.g., Data Scientist, AI Engineer)", value="Ai Engineer"
)
level = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])
num_questions = st.slider("Number of questions", 3, 7, 3)
language = st.selectbox("Question language", ["English", "Roman Urdu"])
include_behavioral = st.checkbox("Include behavioral (HR) questions", value=True)

# Initialize session state
if "questions" not in st.session_state:
    st.session_state.questions = []
if "current" not in st.session_state:
    st.session_state.current = 0
if "answers" not in st.session_state:
    st.session_state.answers = []
if "started" not in st.session_state:
    st.session_state.started = False

# Generate interview questions using Gemini
if not st.session_state.started:
    if st.button("Start Interview"):
        st.session_state.questions = []
        st.session_state.answers = []
        st.session_state.current = 0
        st.session_state.started = True

        base_prompt = f"""
Generate exactly {num_questions} interview questions for a {level} {role}.
Do NOT include introductory text like 'Here are the questions'.
Use only the questions, one per line, with no numbering or bullet points.
"""
        if include_behavioral:
            base_prompt += " Include both technical and behavioral questions."
        if language == "Roman Urdu":
            base_prompt += " Use Roman Urdu language for the questions."

        with st.spinner("Generating questions..."):
            raw = run_gemini(base_prompt).strip()
            lines = [l.strip() for l in raw.split("\n") if l.strip()]
            st.session_state.questions = lines[:num_questions]

        st.rerun()


# Ask questions one by one
if st.session_state.started:
    idx = st.session_state.current

    if idx < len(st.session_state.questions):
        st.subheader(f"Question {idx+1} / {len(st.session_state.questions)}")
        st.write(st.session_state.questions[idx])

        answer = st.text_area("Your Answer", height=150, key=f"ans_{idx}")

        if st.button("Submit", key=f"btn_{idx}"):
            st.session_state.answers.append(answer.strip())
            st.session_state.current += 1
            st.rerun()

    else:
        st.success("Interview complete! Generating evaluation...")

        questions_text = "\n".join(
            f"{i+1}. {q}" for i, q in enumerate(st.session_state.questions)
        )
        answers_text = "\n".join(
            f"{i+1}. {a}" for i, a in enumerate(st.session_state.answers)
        )

        eval_prompt = f"""
You are an expert interviewer and coach.

Role: {role}
Level: {level}

Questions:
{questions_text}

Candidate answers:
{answers_text}

Evaluate each answer:
- Score out of 10 with justification
- Strengths
- Weaknesses
- One improvement tip each

Then give overall advice to improve performance.
"""

        if "eval_output" not in st.session_state:
            with st.spinner("Evaluating answers"):
                st.session_state.eval_output = run_gemini(eval_prompt)

        st.subheader("📋 Evaluation")
        st.write(st.session_state.eval_output)

        result = {
            "role": role,
            "level": level,
            "questions": st.session_state.questions,
            "answers": st.session_state.answers,
            "evaluation": st.session_state.eval_output,
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

        st.download_button(
            "Download Result (JSON)", data=str(result), file_name="mock_interview.json"
        )

        if st.button("Restart Interview"):

            for key in ["questions", "current", "answers", "started", "eval_output"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()
