import streamlit as st

st.set_page_config(
    page_title="Streamlit Components Demo",
    page_icon="Tools",
    layout="wide",
)

# --- Title and Text ---
st.title("Streamlit Components Demo")
st.header("Explore various Streamlit components and their functionalities.")
st.subheader("This demo showcases different input and display components available in Streamlit.")
st.write(
    "Streamlit provides a wide range of components that allow you to create interactive web applications with ease. In this demo, you can explore text inputs, sliders, checkboxes, radio buttons, and more."
)

# --- Input Components ---
st.header("Input Components")
st.text_input("Enter your name:", "")
st.text_area("Tell us a bit about yourself:", "")
st.slider("Select your age:", 0, 100, 25)
st.number_input("Enter a number:", min_value=0, max_value=100, value=10)
st.selectbox("Choose a model:", ["gemma3:4b", "qwen3.5:4b"])
st.checkbox("I agree to the terms and conditions.")
st.radio("Choose an option:", ["Option 1", "Option 2", "Option 3"])

# --- Display Components ---
st.header("Display Components")
st.markdown("This is a **markdown** section where you can format your text, include links, and more.")
st.code("print('Hello, World!')", language="python")

# --- Layout Components ---
st.header("Layout Components")
col1, col2, col3 = st.columns(3)
