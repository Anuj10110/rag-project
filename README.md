# 🤖 SimpleRAG — Multi-Topic AI Chatbot

**SimpleRAG** is a Retrieval-Augmented Generation (RAG) application that allows users to ask questions and receive context-aware answers from topic-specific knowledge bases.

Built using Python, Streamlit, FAISS, Sentence Transformers, and Groq, the application retrieves relevant information from a selected topic and uses a Large Language Model (LLM) to generate clear and helpful responses.

🌐 **Live Demo:** [SimpleRAG](https://rag-project-anuj.streamlit.app/)

---

## ✨ Features

- **Multiple Topics:** Choose between Java, Python, and DBMS.
- **Semantic Search:** Retrieve relevant information based on the meaning of a question.
- **Vector Database:** Store and search text embeddings using FAISS.
- **AI-Powered Responses:** Generate answers using Groq-hosted LLMs.
- **Context-Aware Answers:** Generate responses using retrieved knowledge rather than relying entirely on the LLM's internal knowledge.
- **Source Inspection:** View the retrieved text chunks and similarity scores.
- **Interactive Interface:** Simple and clean Streamlit chat interface.
- **Extensible Knowledge Base:** Add new topics by creating additional text files.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector storage and similarity search |
| Groq API | LLM-powered answer generation |
| NumPy | Numerical operations |
| python-dotenv | Environment variable management |

## 🧠 How It Works

SimpleRAG follows a basic Retrieval-Augmented Generation pipeline:

1. **Knowledge Loading:** Load topic-specific information from text files.
2. **Text Chunking:** Divide the knowledge base into smaller text chunks.
3. **Embedding Generation:** Convert each chunk into a numerical vector using Sentence Transformers.
4. **Vector Storage:** Store embeddings in a FAISS index.
5. **Similarity Search:** Convert the user's question into an embedding and retrieve the most relevant chunks.
6. **Answer Generation:** Pass the retrieved context and question to the Groq LLM.
7. **Response:** Display the generated answer in the Streamlit interface.

## 📁 Project Structure

```text
SimpleRAG/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── knowledge/
│   ├── java.txt
│   ├── python.txt
│   └── dbms.txt
│
└── src/
    ├── __init__.py
    ├── embeddings.py
    ├── vector_store.py
    └── rag.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SimpleRAG.git
cd SimpleRAG
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your Groq API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📚 Supported Topics

The initial knowledge base includes:

- **Java:** OOP concepts, inheritance, polymorphism, exception handling, collections, and more.
- **Python:** Data types, functions, loops, collections, OOP, and exception handling.
- **DBMS:** SQL, keys, joins, normalization, ACID properties, and transactions.

### Adding New Topics

To add another topic:

1. Create a new `.txt` file inside the `knowledge/` directory.
2. Add the relevant topic information.
3. Name the file according to the topic, for example, `machine_learning.txt`.

The application automatically detects available topic files.

## 🚀 Deployment

SimpleRAG is deployed using **Streamlit Community Cloud**.

Access the live application:

👉 https://rag-project-anuj.streamlit.app/

## 🔮 Future Improvements

- Support for PDF and document uploads.
- Larger and more comprehensive knowledge bases.
- Conversation memory.
- Improved chunking and retrieval strategies.
- Better source attribution and relevance filtering.
- Support for additional embedding models and LLM providers.

## 👨‍💻 Author

**Anuj Taneja**

Built as a hands-on project to explore Retrieval-Augmented Generation, semantic search, vector databases, and Large Language Models.

---

⭐ If you find this project interesting, consider giving the repository a star!