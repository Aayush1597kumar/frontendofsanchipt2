import streamlit as st
import time


def show_loading():
    """
    Displays an AI processing animation.
    """

    st.subheader(" AI is analyzing your research paper...")

    progress = st.progress(0)

    steps = [
        " Reading PDF...",
        " Extracting text...",
        " Cleaning content...",
        " Understanding research...",
        " Finding key contributions...",
        " Analyzing methodology...",
        " Generating summary..."
    ]

    status = st.empty()

    for i, step in enumerate(steps):

        status.info(step)

        progress.progress(int((i + 1) / len(steps) * 100))

        time.sleep(0.7)

    status.success(" Analysis Completed!")