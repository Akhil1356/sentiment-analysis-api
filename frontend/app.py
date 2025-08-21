# app.py
import streamlit as st
import requests

# Title
st.title("Tweet Analyzer")

# Text input for tweet
tweet_text = st.text_area("Enter a tweet to analyze:")

# Button
if st.button("Analyze Tweet"):
    if tweet_text.strip() == "":
        st.warning("Please enter a tweet first.")
    else:
        try:
            # Send POST request to backend
            response = requests.post(
                "http://localhost:8000/analyze",  # change this if deployed elsewhere
                json={"tweet": tweet_text}
            )

            if response.status_code == 200:
                result = response.json()
                st.success("Analysis complete!")
                st.json(result)
            else:
                st.error(f"Error {response.status_code}: {response.text}")

        except Exception as e:
            st.error(f"Request failed: {e}")
