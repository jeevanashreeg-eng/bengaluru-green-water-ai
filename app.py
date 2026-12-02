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
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Bengaluru Environment AI",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Bengaluru Green Spaces & Water Issues")
st.write("AI-Based Environmental Awareness Dashboard")

st.divider()

# Load environmental dataset
try:
    df = pd.read_csv("environmental_data.csv")

    st.success("Environmental dataset loaded successfully!")

    st.subheader("📍 Environmental Information")
    st.dataframe(df, use_container_width=True)

    st.subheader("📊 Issue Category Analysis")

    counts = df["issue_category"].value_counts()

    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax)
    ax.set_xlabel("Issue Category")
    ax.set_ylabel("Number of Records")
    ax.set_title("Environmental Issues in Bengaluru")

    st.pyplot(fig)

    st.subheader("🔎 Explore Issues")

    categories = ["All"] + sorted(df["issue_category"].dropna().unique().tolist())

    selected = st.selectbox(
        "Select an environmental category",
        categories
    )

    if selected == "All":
        st.dataframe(df, use_container_width=True)
    else:
        st.dataframe(
            df[df["issue_category"] == selected],
            use_container_width=True
        )

except Exception as e:
    st.error(f"Unable to load dataset: {e}")

st.divider()
st.caption("B.Com AI Fellowship Project | 2026")
