import streamlit as st


def render_header():
    """
    Renders the main header section of the application.
    """

    col1, col2 = st.columns([8, 1])

    with col1:
        st.title(" Welcome to PaperBrief AI")
        st.caption("Your AI Research Assistant is ready to help you understand research papers in seconds.")

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.button("  ")