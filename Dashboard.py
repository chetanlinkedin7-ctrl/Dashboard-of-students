import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Load CSV
df = pd.read_csv("students.csv")

# Title
st.title("🎓 Student Dashboard")
st.write("Student Performance Analysis")

# Sidebar
st.sidebar.header("Filters")

# Branch filter
branches = st.sidebar.multiselect(
    "Select Branch",
    df["branch"].unique(),
    default=df["branch"].unique()
)

# City filter
cities = st.sidebar.multiselect(
    "Select City",
    df["city"].unique(),
    default=df["city"].unique()
)

# Apply filters
filtered_df = df[
    (df["branch"].isin(branches)) &
    (df["city"].isin(cities))
]

# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    st.metric(
        "Average Marks",
        round(filtered_df["marks"].mean(), 2)
    )

with col3:
    st.metric(
        "Highest Marks",
        filtered_df["marks"].max()
    )

with col4:
    st.metric(
        "BCA Students",
        len(filtered_df[filtered_df["branch"] == "BCA"])
    )

# Student table
st.subheader("Student Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Student Marks")

    marks = filtered_df.set_index("name")["marks"]

    st.bar_chart(marks)

with col2:
    st.subheader("Students by Branch")

    branch_count = filtered_df["branch"].value_counts()

    st.bar_chart(branch_count)

# Average marks by branch
st.subheader("Average Marks by Branch")

branch_average = (
    filtered_df
    .groupby("branch")["marks"]
    .mean()
)

st.bar_chart(branch_average)

# Average marks by city
st.subheader("Average Marks by City")

city_average = (
    filtered_df
    .groupby("city")["marks"]
    .mean()
)

st.bar_chart(city_average)
