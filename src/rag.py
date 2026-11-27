
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def generate_answer(question, context, topic):

    # Streamlit Cloud secrets first, local .env as fallback
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing.")

    client = Groq(api_key=api_key)

    context_text = "\n\n".join(
        item["text"] for item in context
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    f"You are a helpful {topic} tutor. "
                    "Answer using the supplied knowledge base. "
                    "Do not invent facts. If the answer is missing, "
                    "clearly say the knowledge base does not contain "
                    "enough information. Explain simply and use "
                    "examples when helpful."
                )
            },
            {
                "role": "user",
                "content": (
                    f"KNOWLEDGE BASE:\n{context_text}\n\n"
                    f"QUESTION:\n{question}"
                )
            }
        ],
        temperature=0.2,
        max_tokens=1024
    )

    return response.choices[0].message.content
