import streamlit as st


def render_metrics(data):
    """
    Displays useful paper metrics.

    Expected keys:
        - pages
        - word_count
        - reading_time
        - keywords
    """

    pages = data.get("pages", 0)
    words = data.get("word_count", 0)
    reading_time = data.get("reading_time", 0)
    keywords = len(data.get("keywords", []))

    st.subheader(" Paper Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label=" Pages",
            value=pages
        )

    with col2:
        st.metric(
            label=" Words",
            value=f"{words:,}"
        )

    with col3:
        st.metric(
            label=" Reading Time",
            value=f"{reading_time} min"
        )

    with col4:
        st.metric(
            label=" Keywords",
            value=keywords
        )