import streamlit as st
from PIL import Image

st.set_page_config(page_title="Advanced EL testing", layout="wide")

st.title("Welcome to The Advanced EL testing System!")

image = Image.open("assets/engineers-use-drone-fly-to-inspect-solar-panels-at-power-plant-inspection-concept-isometric-isolated-illustration-cartoon-vector.jpg")   # put your image inside an 'assets' folder
col1, col2, col3 = st.columns([1,2,1])  # middle column is larger
with col2:
    st.image(image, caption="", use_container_width=False, width=300)

st.markdown(
    """
    Use the sidebar to navigate between:
    - **Analysis Page**: Upload an image and run detection  
    - **Dashboard Page**: View results & statistics  
    """
)