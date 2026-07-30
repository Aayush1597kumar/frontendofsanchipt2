
import streamlit as st


def render_sidebar():
    with st.sidebar:

        # App Title
        st.title(" PaperBrief AI")
        st.caption("Your AI Research Assistant")

        st.divider()

        # Navigation
        st.subheader("Navigation")

        page = st.radio(
            "",
            [
                " Dashboard",
                " Upload Paper",
                " Library",
                " Chat with Paper",
                " Compare Papers",
                " My Notes",
                " Settings",
            ],
            label_visibility="collapsed",
        )

        st.divider()

        # Features
        st.subheader("Features")

        st.write(" Unlimited PDF Uploads")
        st.write(" AI Research Summary")
        st.write(" Compare Research Papers")
        st.write(" Generate Presentation")

        st.button(" Upgrade to Pro", use_container_width=True)

        st.divider()

        # About
        st.caption(
            """
            **PaperBrief AI**

            Upload your research paper and get a clear,
            easy-to-understand summary in seconds.
            """
        )

        st.caption("Version 1.0")

    return page