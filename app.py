import streamlit as st
st.title("Welcome to Raslan's Streamlit App!")
name = st.text_input("Enter Your Name: ")
if st.button("Greet Me"):
    st.write(f"Hello, {name}! Welcome to Raslan's World")

age = st.slider("Select your age:", 0, 120, 25)
st.error(f"Your age is: {age}")