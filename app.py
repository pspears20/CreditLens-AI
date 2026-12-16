
import streamlit as st

st.set_page_config(
    page_title="CreditLens AI",
    page_icon="📊",
    layout="wide"
)

st.title("CreditLens AI")
st.caption("AI-Assisted Credit Underwriting Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Overview",
        "Borrower Information",
        "Financial Analysis",
        "Downside Stress Testing",
        "AI Credit Analysis",
        "Credit Memorandum"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Developed by Peyton Spears")

st.header(page)

if page == "Overview":
    st.write("""
    CreditLens AI combines financial analysis,
    downside stress testing, and artificial
    intelligence into a credit underwriting
    platform.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Financial Analysis", "Automated")
    col2.metric("Stress Testing", "Interactive")
    col3.metric("AI Integration", "Gemini")

else:
    st.info("This section is under development.")

st.divider()

st.caption(
    "Educational project | Fictional borrower data | "
    "Independent human review required"
)
