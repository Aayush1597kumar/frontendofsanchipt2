import streamlit as st


def render_methodology_card(data):

    methodology = data.get(
        "methodology",
        "No methodology available."
    )

    st.markdown(
        """
        <style>

        .method-card{
            background:#F8F9FC;
            padding:22px;
            border-radius:18px;
            border:1px solid #E5E7EB;
            margin-bottom:20px;
        }

        .method-title{
            font-size:24px;
            font-weight:bold;
            color:#222;
            margin-bottom:12px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="method-card">

            <div class="method-title">
                Methodology
            </div>

            <div>
                {methodology}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )