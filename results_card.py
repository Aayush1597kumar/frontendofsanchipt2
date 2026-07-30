import streamlit as st


def render_results_card(data):
    """
    Displays the Results section.

    Expected key:
        data["results"]
    """

    results = data.get(
        "results",
        "Results are not available."
    )

    st.markdown(
        """
        <style>

        .results-card{
            background:#F8F9FC;
            padding:22px;
            border-radius:18px;
            border:1px solid #E5E7EB;
            margin-bottom:20px;
        }

        .results-title{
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
        <div class="results-card">

            <div class="results-title">
                 Results
            </div>

            <div>
                {results}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )