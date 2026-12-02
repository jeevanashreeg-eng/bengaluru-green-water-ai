import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Bengaluru Environment Dashboard",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Bengaluru Green Spaces & Water Issues")
st.write("AI-Based Environmental Awareness Dashboard")

try:
    df = pd.read_csv("environmental_data.csv")

    st.success("Dataset loaded successfully!")

    st.header("Environmental Information")
    st.dataframe(df, use_container_width=True)

    st.header("Environmental Issue Analysis")

    counts = df["issue_category"].value_counts()
    st.bar_chart(counts)

    st.header("Explore Environmental Issues")

    category = st.selectbox(
        "Choose a category",
        ["All"] + sorted(df["issue_category"].dropna().unique())
    )

    if category == "All":
        st.dataframe(df)
    else:
        st.dataframe(
            df[df["issue_category"] == category]
        )

except Exception as e:
    st.error(f"Error: {e}")

st.caption("AI Student Fellowship Project | 2026")
