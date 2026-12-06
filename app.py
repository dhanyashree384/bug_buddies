import streamlit as st

st.set_page_config(
    page_title="EchoMind",
    page_icon="🧠",
    layout="wide"
)

from interface import display_interface


def main():
    display_interface()


if __name__ == "__main__":
    main()
