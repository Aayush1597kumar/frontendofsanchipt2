import streamlit as st


def render_future_work_card(data):
    """
    Displays the Future Work section.

    Expected key:
        data["future_work"]
    """

    future_work = data.get("future_work", [])

    st.markdown(
        """
        <style>

        .future-card{
            background:#F8F9FC;
            padding:22px;
            border-radius:18px;
            border:1px solid #E5E7EB;
            margin-bottom:20px;
        }

        .future-title{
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
        <div class="future-card">
            <div class="future-title">
                 Future Work
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if not future_work:
        st.info("No future work suggestions available.")
        return

    for item in future_work:
        st.success(item)