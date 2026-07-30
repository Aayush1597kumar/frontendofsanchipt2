import streamlit as st


def render_upload_section():
    """
    Renders the PDF upload section.
    Returns the uploaded file.
    """

    st.markdown(" Upload a Research Paper")

    st.write(
        "Upload a research paper in PDF format and let AI summarize it for you."
    )

    uploaded_file = st.file_uploader(
        label="Choose a PDF file",
        type=["pdf"],
        accept_multiple_files=False,
        help="Supported format: PDF"
    )

    if uploaded_file is not None:

        st.success(" PDF uploaded successfully!")

        st.info(f"""
        **File Name:** {uploaded_file.name}

        **File Size:** {round(uploaded_file.size/1024,2)} KB
        """)

    return uploaded_file