import streamlit as st


def render_summary_card(data):
    """
    Displays the research paper summary.

    Parameters:
        data (dict): Expected keys:
            - title
            - authors
            - summary
            - keywords
    """

    st.markdown("---")

    st.subheader(" Paper Overview")

    st.markdown(f"### {data.get('title', 'Untitled Research Paper')}")

    authors = data.get("authors", [])

    if authors:
        st.caption(" " + ", ".join(authors))

    st.markdown(" Summary")

    st.write(data.get("summary", "No summary available."))

    keywords = data.get("keywords", [])

    if keywords:
        st.markdown(" Keywords")

        cols = st.columns(min(4, len(keywords)))

        for i, keyword in enumerate(keywords):
            cols[i % len(cols)].success(keyword)