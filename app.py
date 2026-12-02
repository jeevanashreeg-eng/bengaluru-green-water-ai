import streamlit as st

st.set_page_config(
    page_title="Bengaluru Green & Water AI",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Bengaluru Green Spaces & Water Issues")
st.subheader("AI-Based Environmental Awareness Dashboard")

st.write(
    "Understand the impact of urbanisation "
    "on Bengaluru's green spaces and water resources."
)

st.divider()

st.header("Explore Environmental Issues")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌳 Green Spaces")
    st.write("Explore parks, trees and green areas.")

with col2:
    st.subheader("💧 Water Resources")
    st.write("Explore lakes and water-related concerns.")

st.divider()

st.header("🤖 AI Environmental Assistant")

question = st.text_input(
    "Ask a question about Bengaluru's environment"
)

if question:
    st.info("Your question: " + question)
    st.write("AI analysis will be added in the next development stage.")

st.caption("Student AI Fellowship Project | 2026")
