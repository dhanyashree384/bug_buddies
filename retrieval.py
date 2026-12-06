import streamlit as st
import math

from google import genai
from google.genai import types


EMBEDDING_MODEL = "gemini-embedding-001"


def split_into_chunks(text, chunk_size=1000, overlap=150):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def get_embedding(client, text, task_type):

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values


def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(a * a for a in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(b * b for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_documents(question, documents):
    api_key = st.secrets.get(
    "gemini_api_key")

    

    if not api_key:
        raise ValueError(
            "Gemini API key is missing from secrets.toml."
        )

    client = genai.Client(api_key=api_key)
    st.write("API key exists:", bool(api_key))
    st.write("API key type:", type(api_key).__name__)
    st.write("API key length:", len(api_key) if api_key else 0)

    query_embedding = get_embedding(
        client,
        question,
        "RETRIEVAL_QUERY"
    )

    results = []

    for document in documents:

        chunks = split_into_chunks(
            document["content"]
        )

        if not chunks:
            continue

        for chunk in chunks:

            document_embedding = get_embedding(
                client,
                chunk,
                "RETRIEVAL_DOCUMENT"
            )

            score = cosine_similarity(
                query_embedding,
                document_embedding
            )

            results.append({
                "name": document["name"],
                "content": chunk,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:3]
