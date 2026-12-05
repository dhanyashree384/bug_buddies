import streamlit as st

from frontend.interface import display_interface

st.set_page_config(
    page_title="ECHOMIND | AI Knowledge",
    page_icon="🧠",
    layout="wide"
)

display_interface()
