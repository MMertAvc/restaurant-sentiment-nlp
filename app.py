
import streamlit as st
import pandas as pd
import joblib

st.title("📝 Restaurant Review Sentiment Classifier")

# Load model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Input from user
user_input = st.text_area("✍️ Enter a restaurant review to analyze sentiment:")

if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter a review first.")
    else:
        input_vector = vectorizer.transform([user_input])
        prediction = model.predict(input_vector)[0]
        sentiment = "👍 Positive" if prediction == 1 else "👎 Negative"
        st.success(f"Predicted Sentiment: {sentiment}")
