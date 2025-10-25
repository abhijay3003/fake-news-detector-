import streamlit as st
from predict import predict_news

st.set_page_config(page_title="Fake News Detector", page_icon="📰")
st.title("📰 Fake News Detector")

st.markdown("Paste a news statement below and click **Check** to verify if it's fake or real.")

text_input = st.text_area("📝 News Statement", placeholder="Enter news text here...")

if st.button("Check"):
    if text_input.strip() == "":
        st.warning("Please enter some text to check.")
    else:
        result = predict_news(text_input)
        st.success("✅ Real News" if result == 0 else "🚨 Fake News")