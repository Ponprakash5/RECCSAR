import streamlit as st
from groq import Groq
import PyPDF2

st.set_page_config(
    page_title="Research Paper Analyzer",
    page_icon="📄"
)

st.title("📄 Research Paper Analyzer")

# API Key
api_key = st.text_input(
    "Enter Groq API Key",
    type="password"
)

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload Research Paper (PDF)",
    type=["pdf"]
)

# Summary Length
summary_lines = st.slider(
    "Summary Length (Lines)",
    min_value=5,
    max_value=50,
    value=10
)

if uploaded_file and api_key:

    # Read PDF
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    pdf_text = ""

    for page in pdf_reader.pages:
        pdf_text += page.extract_text() + "\n"

    st.success("PDF Uploaded Successfully")

    if st.button("Analyze Paper"):

        client = Groq(api_key=api_key)

        # Summary Prompt
        summary_prompt = f"""
        Analyze the following research paper.

        Create a summary in exactly
        {summary_lines} lines.

        Research Paper:

        {pdf_text}
        """

        with st.spinner("Generating Summary..."):

            summary_response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": summary_prompt
                    }
                ]
            )

            summary = (
                summary_response
                .choices[0]
                .message.content
            )

        st.subheader("📌 Summary")

        st.write(summary)

        # Question Generation Prompt
        question_prompt = f"""
        Read the research paper below.

        Generate exactly 5 questions.

        Display only questions.

        Research Paper:

        {pdf_text}
        """

        with st.spinner("Generating Questions..."):

            question_response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": question_prompt
                    }
                ]
            )

            questions = (
                question_response
                .choices[0]
                .message.content
            )

        st.subheader("❓ Generated Questions")

        st.write(questions)

