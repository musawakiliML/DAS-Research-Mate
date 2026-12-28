import streamlit as st

st.title("DAS Research Mate")
st.write(
    "Welcome to the DAS Research Mate application! This tool is designed to assist researchers in managing and analyzing their data effectively. Please use the navigation menu on the left to explore the various features available."
)
st.write(
    "This application is built using Streamlit, a powerful framework for creating interactive web applications in Python. It leverages the capabilities of large language models to provide insights and support for your research tasks."
)

name = st.text_input("Enter your name:", "")

if name:
    st.write(f"Hello, {name}! Let's get started with your research journey.")

st.title("Features")
st.write(
    "1. **Chat with AI**: Engage in a conversation with an AI assistant that can help answer your research-related questions."
)
st.header("Headline 1")
st.subheader("Subheadline 1")
st.markdown(
    "This is a **markdown** section where you can format your text, include links, and more."
)
st.code("print('Hello, World!')", language="python")


bio = st.text_area("Tell us a bit about yourself:", "")
age = st.slider("Select your age:", 0, 100, 25)
num = st.number_input("Enter a number:", min_value=0, max_value=100, value=10)
model = st.selectbox("Choose a model:", ["gemma3:4b", "qwen3.5:4b"])
agree = st.checkbox("I agree to the terms and conditions.")
choice = st.radio("Choose an option:", ["Option 1", "Option 2", "Option 3"])

if st.button("Submit"):
    st.write("Form submitted successfully!")
    st.write(f"Name: {name}")
    st.write(f"Bio: {bio}")
    st.write(f"Age: {age}")
    st.write(f"Number: {num}")
    st.write(f"Selected Model: {model}")
    st.write(f"Agreed to Terms: {'Yes' if agree else 'No'}")
    st.write(f"Selected Option: {choice}")


with st.sidebar:
    st.header("Navigation")
    st.write(
        "Use the navigation menu to explore different features of the DAS Research Mate application."
    )
    st.write("1. **Chat with AI**: Engage in a conversation with an AI assistant.")
    st.write("2. **Data Analysis**: Analyze your research data using various tools.")
    st.write(
        "3. **Settings**: Customize your preferences and settings for the application."
    )


col1, col2, col3 = st.columns(3)

with col1:
    st.header("Column 1")
    st.write("Temperature", "25°C")
with col2:
    st.header("Column 2")
    st.write("Humidity", "60%")
with col3:
    st.header("Column 3")
    st.write("Pressure", "1013 hPa")
    st.metric(label="Pressure", value="1013 hPa", delta="-5 hPa")
