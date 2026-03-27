import streamlit as st
import google.generativeai as genai
import PyPDF2

# 🔑 Configure Gemini API
genai.configure(api_key="AIzaSyACoHWozPTGm0fre9odmWtKvtAJSXdWv8Q")

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🚀 AI Resume Analyzer - Sharath || Jyothsna")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)

    if st.button("Analyze Resume"):
        with st.spinner("Analyzing..."):

            prompt = f"""
            Analyze this resume:

            {resume_text}

            Give:
            1. ATS score (out of 100)
            2. Key strengths
            3. Weaknesses
            4. Improved bullet points
            5. Final suggestions
            """

            response = model.generate_content(prompt)

            st.write(response.text)
            
# --------------------------------------------------------------------------------------------------------------------------------

st.divider()
st.header("🎯 AI Interview Coach")

role = st.text_input("Enter your target role (e.g., Data Analyst, BI Developer)")

if st.button("Generate Interview Questions"):
    with st.spinner("Preparing questions..."):

        interview_prompt = f"""
        You are an expert interviewer.

        Generate:
        1. 5 interview questions for {role}
        2. Ideal answers for each
        3. Tips to answer better

        Keep it practical and concise.
        """

        response = model.generate_content(interview_prompt)

        st.write(response.text)
        
                
# --------------------------------------------------------------------------------------------------------------------------------

import random

st.divider()
st.header("🧠 Interview Practice (Advanced)")

# --- Inputs ---
role = st.selectbox("Select Role", ["Data Analyst", "BI Developer", "Software Engineer", "AI Architect"])

difficulty = st.selectbox("Select Difficulty", ["Easy", "Medium", "Hard", "MIX"])

num_questions = st.selectbox("Number of Questions", [3, 5, 7])

# --- Generate Questions ---
if st.button("Generate Questions"):
    with st.spinner("Generating questions..."):

        prompt = f"""
        Generate {num_questions} {difficulty} level interview questions for a {role}.

        Return ONLY numbered questions.
        """

        response = model.generate_content(prompt)

        # Save questions in session
        questions = response.text.split("\n")
        questions = [q for q in questions if q.strip() != ""]

        st.session_state.questions = questions
        st.session_state.answers = [""] * len(questions)

# --- Show Questions ---
if "questions" in st.session_state:

    st.subheader("Answer the following:")

    for i, q in enumerate(st.session_state.questions):
        st.write(f"**Q{i+1}: {q}**")

        answer = st.text_area(
            f"Your Answer {i+1}",
            value=st.session_state.answers[i],
            key=f"answer_{i}"
        )

        st.session_state.answers[i] = answer

# --- Submit Answers ---
if "questions" in st.session_state and st.button("Submit All Answers"):

    with st.spinner("Evaluating your answers..."):

        combined = ""
        for i, q in enumerate(st.session_state.questions):
            combined += f"""
            Question {i+1}: {q}
            Answer: {st.session_state.answers[i]}
            """

        eval_prompt = f"""
        You are an expert interviewer.

        Evaluate the following:

        {combined}

        For each:
        - Score (0-10)
        - Feedback

        Then give:
        - Overall score
        - Final improvement advice
        """

        response = model.generate_content(eval_prompt)

        st.subheader("📊 Evaluation Result")
        st.write(response.text)

# --------------------------------------------------------------------------------------------------------------------------------