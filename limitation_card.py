import streamlit as st


def render_limitation_card(data):
    """
    Displays the Limitations section.

    Expected key:
        data["limitations"]
    """

    limitations = data.get("limitations", [])

    st.markdown(
        """
        <style>

        .limitations-card{
            background:#F8F9FC;
            padding:22px;
            border-radius:18px;
            border:1px solid #E5E7EB;
            margin-bottom:20px;
        }

        .limitations-title{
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
        """
        <div class="limitations-card">
            <div class="limitations-title">
                 Limitations
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if not limitations:
        st.info("No limitations were identified.")
        return

    for item in limitations:
        st.warning(item)