import streamlit as st

# Components
from components.sidebar import render_sidebar
from components.header import render_header
from components.upload_section import render_upload_section
from components.loading import show_loading
from components.metrics import render_metrics
from components.summary_card import render_summary_card
from components.methodology_card import render_methodology_card
from components.results_card import render_results_card
from components.limitation_card import render_limitation_card
from components.future_work_card import render_future_work_card
from components.footer import render_footer


# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="PaperBrief AI",
    page_icon="📄",
    layout="wide"
)

# -------------------------
# Sidebar
# -------------------------
page = render_sidebar()

# -------------------------
# Header
# -------------------------
render_header()

# -------------------------
# Upload Section
# -------------------------
uploaded_file = render_upload_section()


# -------------------------
# Dummy Data
# -------------------------
dummy_data = {
    "title": "Attention Is All You Need",

    "authors": [
        "Ashish Vaswani",
        "Noam Shazeer",
        "Niki Parmar"
    ],

    "pages": 15,

    "word_count": 6200,

    "reading_time": 25,

    "keywords": [
        "Transformer",
        "Attention",
        "Deep Learning",
        "NLP"
    ],

    "summary":
    """
    This paper introduces the Transformer architecture,
    replacing recurrent neural networks with self-attention
    mechanisms for sequence modeling.
    """,

    "methodology":
    """
    The model is built using multi-head self-attention,
    positional encoding and feed-forward neural networks.
    """,

    "results": [
        "Achieved state-of-the-art BLEU score.",
        "Reduced training time significantly.",
        "Better parallelization than RNN."
    ],

    "limitations": [
        "Requires high computational power.",
        "Needs large datasets."
    ],

    "future_work": [
        "Apply Transformer to vision tasks.",
        "Optimize for mobile devices.",
        "Reduce computational cost."
    ]
}


# -------------------------
# Display Data
# -------------------------
if uploaded_file:

    show_loading()

    render_metrics(dummy_data)

    render_summary_card(dummy_data)

    render_methodology_card(dummy_data)

    render_results_card(dummy_data)

    render_limitation_card(dummy_data)

    render_future_work_card(dummy_data)


render_footer()