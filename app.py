import streamlit as st
from frontend.interface import display_interface

st.set_page_config(
    page_title="EchoMind",
    page_icon="🧠",
    layout="wide"
)

def main():
    display_interface()

if __name__ == "__main__":
    main()
