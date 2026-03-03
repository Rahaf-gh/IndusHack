import streamlit as st
import pandas as pd
from PIL import Image

def analyze_image(image):
    return {
        "labels": ["cell1", "cell2"],
        "lifespan": "5 days",
        "suggestion": "Check cell culture conditions",
        "status": "undamaged"
    }

st.title("🔍 Image Detection")

if "data" not in st.session_state:
    st.session_state.data = []

uploaded_file = st.file_uploader("Choose an image...", type=["png","jpg","jpeg"])

if uploaded_file:
    st.image(uploaded_file, caption="", use_container_width=True)

if st.button("Start Detection") and uploaded_file:
    result = analyze_image(uploaded_file)
    
    st.subheader("Detection Results")
    st.write("Labels Detected:", result["labels"])
    st.write("Lifespan:", result["lifespan"])
    st.write("Suggestion:", result["suggestion"])
    
    st.session_state.data.append({
        "image_name": uploaded_file.name,
        "label_result": ", ".join(result["labels"]),
        "lifespan": result["lifespan"],
        "suggestion": result["suggestion"],
        "status": result["status"]
    })
