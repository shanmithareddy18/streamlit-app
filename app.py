import streamlit as st

st.set_page_config(page_title="My ML App", layout="centered")

st.title("🚀 My Streamlit App")
st.write("This is a simple Streamlit frontend application.")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.success(f"Hello {name}, welcome to Streamlit!")