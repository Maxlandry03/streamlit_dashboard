import pandas as pd
import streamlit as st

# Wide page layout (must be the first Streamlit command)
st.set_page_config(page_title="Software Projects Dashboard", layout="wide")

st.title("Major Software Projects Dashboard")

# Dummy data: 6 rows, 5 columns
data = {
    "Project": ["Linux Kernel", "TensorFlow", "React", "Kubernetes", "Django", "VS Code"],
    "Main Language": ["C", "C++", "JavaScript", "Go", "Python", "TypeScript"],
    "Contributors": [15000, 3500, 1600, 3800, 2500, 2000],
    "Stars (k)": [180, 185, 228, 110, 80, 163],
    "Status": ["Active", "Active", "Active", "Active", "Active", "Active"],
}
df = pd.DataFrame(data)

# Sidebar filter on a categorical column
st.sidebar.header("Filters")
languages = ["All"] + sorted(df["Main Language"].unique())
selected = st.sidebar.selectbox("Main Language", languages)

filtered_df = df if selected == "All" else df[df["Main Language"] == selected]

st.write(f"Projects displayed: {len(filtered_df)}")
st.dataframe(filtered_df)
