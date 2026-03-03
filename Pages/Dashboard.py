import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Data Table & Statistics")

if "data" in st.session_state and st.session_state.data:
    df = pd.DataFrame(st.session_state.data)

    st.subheader("Data Table")
    st.dataframe(df[["image_name","label_result","lifespan","suggestion"]])

    st.subheader("Statistical Graph")
    status_counts = df['status'].value_counts()

    fig, ax = plt.subplots()
    ax.bar(status_counts.index, status_counts.values, color=['green','red'])
    ax.set_xlabel("Cell Status")
    ax.set_ylabel("Count")
    ax.set_title("Damaged vs Undamaged Cells")
    st.pyplot(fig)
else:
    st.info("No data available. Please upload images in the Analysis page first.")