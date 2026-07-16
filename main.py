import streamlit as st
from gui.styles import apply_custom_styles
from gui.layout import render_main_layout

st.set_page_config(
    page_title="EcoRoute Calculator",
    layout="wide"
)

def main():
    apply_custom_styles()
    render_main_layout()

if __name__ == "__main__":
    main()