import streamlit as st
from transformers import pipeline

# Load AI model
classifier = pipeline("sentiment-analysis")

# UI Title
st.title("AI Sentiment Analysis Project")

# Input box
text = st.text_input("Enter a sentence:")

# Button
if st.button("Analyze"):
    result = classifier(text)

    st.success("Result:")
    st.write("Sentiment:", result[0]["label"])
    st.write("Confidence:", round(result[0]["score"] * 100, 2), "%")