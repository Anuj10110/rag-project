
import streamlit as st
from pathlib import Path

from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore
from src.rag import generate_answer


# -----------------------------
# APP CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="SimpleRAG",
    page_icon="🤖",
    layout="centered"
)

BASE_DIR = Path(__file__).parent
KNOWLEDGE_DIR = BASE_DIR / "knowledge"


# -----------------------------
# LOAD EMBEDDING MODEL
# -----------------------------

@st.cache_resource
def load_embedding_model():
    return EmbeddingModel()


# -----------------------------
# BUILD TOPIC KNOWLEDGE BASE
# -----------------------------

@st.cache_resource
def load_topic(topic, modified_time):

    file_path = KNOWLEDGE_DIR / f"{topic}.txt"

    text = file_path.read_text(encoding="utf-8")

    model = load_embedding_model()

    chunks = model.chunk_text(text)

    embeddings = model.create_embeddings(chunks)

    vector_store = VectorStore()
    vector_store.build(chunks, embeddings)

    return vector_store


# -----------------------------
# SESSION STATE
# -----------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "active_topic" not in st.session_state:
    st.session_state.active_topic = None


# -----------------------------
# HEADER
# -----------------------------

st.title("🤖 SimpleRAG")

st.subheader("Ask questions. Learn anything.")

st.write(
    "A simple AI chatbot that answers questions "
    "using topic-specific knowledge."
)

st.divider()


# -----------------------------
# TOPIC SELECTION
# -----------------------------

topic_files = sorted(KNOWLEDGE_DIR.glob("*.txt"))

if not topic_files:
    st.error("No knowledge files found in the knowledge folder.")
    st.stop()

topics = {
    file.stem: file.stem.replace("_", " ").title()
    for file in topic_files
}

selected_topic = st.selectbox(
    "Choose your topic",
    options=list(topics.keys()),
    format_func=lambda x: topics[x]
)

if selected_topic != st.session_state.active_topic:
    st.session_state.active_topic = selected_topic
    st.session_state.chat_history = []


# -----------------------------
# LOAD KNOWLEDGE BASE
# -----------------------------

file_path = KNOWLEDGE_DIR / f"{selected_topic}.txt"
modified_time = file_path.stat().st_mtime

with st.spinner("Preparing knowledge base..."):
    try:
        model = load_embedding_model()

        vector_store = load_topic(
            selected_topic,
            modified_time
        )

    except Exception as error:
        st.error(f"Knowledge base error: {error}")
        st.stop()

st.success(
    f"{topics[selected_topic]} knowledge base is ready!"
)


# -----------------------------
# CHAT HISTORY
# -----------------------------

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -----------------------------
# USER QUESTION
# -----------------------------

question = st.chat_input(
    f"Ask anything about {topics[selected_topic]}..."
)

if question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Searching knowledge base..."):

                query_embedding = model.create_embeddings(
                    [question]
                )[0]

                results = vector_store.search(
                    query_embedding,
                    top_k=4
                )

            if not results:
                answer = (
                    "I couldn't find relevant information "
                    "in this topic's knowledge base."
                )

            else:
                with st.spinner("Generating answer..."):

                    answer = generate_answer(
                        question,
                        results,
                        topics[selected_topic]
                    )

            st.markdown(answer)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })

            if results:
                with st.expander("View retrieved information"):

                    for index, item in enumerate(results, start=1):

                        st.markdown(
                            f"**Retrieved chunk {index}**"
                        )

                        st.write(item["text"])

                        st.caption(
                            f"Similarity: {item['score']:.3f}"
                        )

                        st.divider()

        except Exception as error:
            st.error(f"Something went wrong: {error}")

            st.session_state.chat_history.pop()


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

if st.button("Clear conversation"):
    st.session_state.chat_history = []
    st.rerun()

st.caption(
    "SimpleRAG | Python • Streamlit • FAISS • "
    "Sentence Transformers • Groq"
)
