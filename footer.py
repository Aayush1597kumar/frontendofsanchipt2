
import streamlit as st


def render_footer():

    st.markdown(
        """
        <style>

        .footer{
            margin-top:50px;
            padding:20px 10px;
            text-align:center;
            color:#8A8A8A;
            font-size:14px;
            border-top:1px solid #ECECEC;
        }

        .footer-title{
            font-size:16px;
            font-weight:600;
            color:#444;
            margin-bottom:6px;
        }

        .footer-text{
            font-size:13px;
            color:#8A8A8A;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="footer">

            <div class="footer-title">
                 PaperBrief AI
            </div>

            <div class="footer-text">
                Making research papers easier to understand.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )