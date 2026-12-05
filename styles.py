import streamlit as st


def load_css():

    st.markdown("""
    <style>

    /* MAIN BACKGROUND */

    .stApp {
        background: linear-gradient(
            135deg,
            #080b1c,
            #11142b,
            #1b1035
        );
        color: #ffffff;
    }

    /* REMOVE HEADER */

    header {
        background: transparent !important;
    }

    /* MAIN CONTAINER */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1250px;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #101329,
            #17132e
        );
        border-right: 1px solid #37305c;
    }

    /* HEADINGS */

    h1, h2, h3 {
        color: #ffffff !important;
        font-weight: 700;
    }

    /* PARAGRAPHS */

    p, label, span {
        color: #d5d8f0;
    }

    /* CUSTOM CARDS */

    .custom-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(150,120,255,0.25);
        border-radius: 18px;
        padding: 24px;
        margin-bottom: 18px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.2);
        transition: 0.3s ease;
    }

    .custom-card:hover {
        border-color: #9b7cff;
        transform: translateY(-4px);
        box-shadow: 0 8px 30px rgba(130,90,255,0.2);
    }

    /* HERO TITLE */

    .hero-title {
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(
            90deg,
            #a78bfa,
            #38bdf8
        );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-subtitle {
        color: #a5afd1;
        font-size: 16px;
        margin-bottom: 30px;
    }

    /* BUTTONS */

    .stButton > button {
        background: linear-gradient(
            90deg,
            #7c3aed,
            #2563eb
        );
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 10px 22px;
        font-weight: 600;
        transition: 0.3s ease;
    }

    .stButton > button:hover {
        box-shadow: 0 0 20px rgba(124,58,237,0.6);
        transform: scale(1.03);
    }

    /* INPUT FIELDS */

    .stTextInput input,
    .stTextArea textarea {
        background: #171b35 !important;
        color: white !important;
        border: 1px solid #46416f !important;
        border-radius: 12px !important;
    }

    /* FILE UPLOADER */

    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,0.04);
        border: 1px dashed #8b72e8;
        border-radius: 16px;
        padding: 15px;
    }

    /* CHAT MESSAGES */

    [data-testid="stChatMessage"] {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(150,120,255,0.15);
        border-radius: 15px;
        padding: 12px;
        margin-bottom: 12px;
    }

    /* METRICS */

    [data-testid="stMetric"] {
        background: rgba(255,255,255,0.06);
        border: 1px solid #37305c;
        padding: 18px;
        border-radius: 16px;
    }

    [data-testid="stMetricValue"] {
        color: #a78bfa;
    }

    /* DIVIDER */

    hr {
        border-color: #393456;
    }

    </style>
    """, unsafe_allow_html=True)