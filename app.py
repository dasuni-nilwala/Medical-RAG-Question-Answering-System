

import streamlit as st
from src.rag import retrieve_documents, generate_answer

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="MediRAG | Medical AI Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .stApp {
        background-color: #F5F8FC;
    }

    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1100px;
    }

    .hero {
        background: linear-gradient(120deg, #0B5CAD, #38A3D1);
        padding: 35px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 38px;
        margin-bottom: 8px;
    }

    .hero p {
        color: #EAF6FF;
        font-size: 16px;
    }

    .section-title {
        color: #173B63;
        font-size: 23px;
        font-weight: 700;
        margin-top: 20px;
    }

    .answer-card {
        background-color: white;
        padding: 25px;
        border-radius: 15px;
        border-left: 5px solid #1687D9;
        box-shadow: 0 3px 15px rgba(0,0,0,0.05);
        color: #26384A;
        line-height: 1.7;
    }

    .source-card {
        background-color: #EAF4FC;
        padding: 12px 16px;
        border-radius: 10px;
        margin-bottom: 8px;
        color: #174A72;
    }

    div.stButton > button {
        background-color: #0879C9;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 25px;
        font-weight: bold;
        width: 100%;
    }

    div.stButton > button:hover {
        background-color: #075FA0;
        color: white;
    }

    [data-testid="stSidebar"] {
        background-color: #EAF3FB;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🩺 MediRAG")
    st.caption("Medical Information Assistant")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠 Home")
    st.markdown("💬 Ask a Question")
    st.markdown("📚 Knowledge Base")

    st.divider()

    st.markdown("### About MediRAG")
    st.write(
        "MediRAG uses Retrieval-Augmented Generation "
        "to find relevant medical information and "
        "generate understandable answers."
    )

    st.divider()

    st.caption("University AI Project")


# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>Welcome to MediRAG 🩺</h1>
    <p>
        Your AI-powered medical information assistant.
        Ask questions and explore information from
        a medical knowledge base.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SAFETY NOTICE ----------------

st.info(
    "ℹ️ Educational purpose only. MediRAG does not "
    "provide medical diagnosis or treatment. "
    "Always consult a qualified healthcare professional "
    "for personal health concerns."
)


# ---------------- QUESTION INPUT ----------------

st.markdown(
    '<p class="section-title">💬 Ask a Medical Question</p>',
    unsafe_allow_html=True
)

st.write(
    "Enter a general medical question below to receive "
    "an AI-generated answer supported by retrieved documents."
)

question = st.text_area(
    "Your question",
    placeholder="Example: What is diabetes?",
    height=100
)

ask_button = st.button("🔍 Find Answer", type="primary")


# ---------------- RAG PROCESSING ----------------

if ask_button:

    if question.strip():

        try:
            with st.spinner("📚 Searching medical documents..."):
                documents = retrieve_documents(question)

            if documents:

                with st.spinner("🤖 Generating your answer..."):
                    answer = generate_answer(question, documents)

                st.success("Your answer is ready!")

                # Answer section
                st.markdown(
                    '<p class="section-title">📋 AI Generated Answer</p>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="answer-card">{answer}</div>',
                    unsafe_allow_html=True
                )

                # Sources section
                st.markdown(
                    '<p class="section-title">📚 Information Sources</p>',
                    unsafe_allow_html=True
                )

                seen_sources = set()

                for document in documents:
                    source = document["source"]

                    if source not in seen_sources:
                        st.markdown(
                            f'<div class="source-card">📄 {source}</div>',
                            unsafe_allow_html=True
                        )
                        seen_sources.add(source)

            else:
                st.warning(
                    "No relevant information was found "
                    "in the medical knowledge base."
                )

        except Exception as error:
            st.error(
                "Something went wrong while processing "
                "your question. Please check the terminal "
                "for the error details."
            )
            print(error)

    else:
        st.warning("Please enter a medical question first.")


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center><b>MediRAG</b> | University AI Project</center>",
    unsafe_allow_html=True
)

st.caption(
    "This prototype provides general educational information "
    "and is not a substitute for professional medical advice."
)
