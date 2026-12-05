import streamlit as st
from google import genai


def generate_answer(question, context, history=None):

    try:

        api_key = st.secrets.get(
            "ECHOMIND_GEMINI_API_KEY"
        )

        if not api_key:
            return "Gemini API key is missing."

        client = genai.Client(api_key=api_key)

        conversation = ""

        if history:

            for message in history[-10:]:

                conversation += (
                    f"{message['role'].upper()}: "
                    f"{message['content']}\n"
                )

        prompt = f"""
        You are ECHOMIND, an intelligent AI knowledge assistant.

        Answer questions using the uploaded document context.

        PREVIOUS CONVERSATION:
        {conversation}

        DOCUMENT CONTEXT:
        {context}

        CURRENT QUESTION:
        {question}

        INSTRUCTIONS:
        1. Give clear and accurate answers.
        2. Remember previous conversation context.
        3. Answer follow-up questions using previous context.
        4. Do not invent information.
        5. If information is unavailable, mention it clearly.
        """

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text or "No response generated."

    except Exception as e:

        return f"Gemini Error: {str(e)}"