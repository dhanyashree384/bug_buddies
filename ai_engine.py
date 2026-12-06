import streamlit as st
from google import genai


def generate_answer(question, context, history=None):

    try:
        # 1. Get API key from Streamlit Secrets
        api_key = st.secrets.get("AQ.Ab8RN6KzabXghji4pSj7aSf-BUzIing1V2gbdg4eH1j6Agt50Q")

        if not api_key:
            return "Error: Gemini API key is missing. Please configure it in Streamlit Secrets."

        # 2. Initialize Gemini client
        client = genai.Client(api_key=api_key)

        # 3. Build conversation history
        conversation = ""

        if history:
            for message in history[-10:]:
                role = message.get("role", "user")
                content = message.get("content", "")

                conversation += (
                    f"{role.upper()}: {content}\n"
                )

        # 4. Construct AI prompt
        prompt = f"""
You are ECHOMIND, an intelligent AI knowledge assistant.

Your purpose is to answer questions using uploaded document context.

PREVIOUS CONVERSATION:
{conversation}

DOCUMENT CONTEXT:
{context}

CURRENT QUESTION:
{question}



        # 5. Generate response
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        if response and response.text:
            return response.text

        return "EchoMind could not generate a response. Please try again."

    except Exception as e:

        error_message = str(e)

        if "429" in error_message:
            return "Gemini API quota exceeded. Please check your API quota and billing."

        elif "403" in error_message or "API_KEY_INVALID" in error_message:
            return "Gemini API authentication failed. Please check your API key."

        elif "404" in error_message:
            return "The selected Gemini model is unavailable. Please check the model name."

        else:
            return f"EchoMind Gemini Error: {error_message}"
