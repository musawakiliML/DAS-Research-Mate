import streamlit as st

st.set_page_config(
    page_title="Smart Greeting App", page_icon="Hi"
)

st.title("Smart Greeting App")
st.write(
    "Welcome to the Smart Greeting App! This application is designed to provide personalized greetings based on user input. Please enter your name and select your preferred greeting style to receive a customized greeting message."
)

with st.sidebar:
    st.header("Settings")
    language = st.selectbox("Select Language:", ["English", "Spanish", "French"])
    greeting_style = st.selectbox(
        "Select Greeting Style:", ["Formal", "Casual", "Friendly"]
    )

name = st.text_input("Enter your name:")
if name:
    # Generate greeting based on settings
    greetings = {
    "English": {
    "Casual": f"Hey {name}! What's up?",
    "Formal": f"Good day, {name}. It is a pleasure to meet you."
    },
    "Italian": {
    "Casual": f"Ciao, {name}! How are you?",
    "Formal": f"Good day, {name}. It is a pleasure to meet you."
    },
    "French": {
    "Casual": f"Bonjour, {name}! How are you?",
    "Formal": f"Good day, {name}. It is a pleasure to meet you."
    }
    }
    greeting = greetings[language][greeting_style]
    st.divider()
    st.subheader("Your Greeting:")
    st.success(greeting)
    # Show what settings were used
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Language", language)
    with col2:
        st.metric("Style", greeting_style)
else:
    st.info("Please enter your name above to generate a greeting.")