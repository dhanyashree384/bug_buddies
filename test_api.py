import streamlit as st
from google import genai

try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents="Testing Gemini embedding API"
    )

    st.success("Embedding API is working!")
    st.write("Embedding generated successfully.")

except Exception as e:
    st.error(f"Embedding API failed: {e}")
