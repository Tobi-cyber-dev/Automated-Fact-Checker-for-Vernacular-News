import streamlit as st # type: ignore
import requests # type: ignore

st.set_page_config(page_title="Fact Checker AI", layout="centered")

st.title("🧠 AI Fact Checker")
st.markdown("Check misinformation instantly 🚀")

API_URL = "http://localhost:8000/check"

text = st.text_area("Enter news / claim")

if st.button("Verify"):
    if text:
        with st.spinner("Analyzing..."):
            res = requests.post(API_URL, json={"text": text})
            data = res.json()

            st.success("Result Ready")

            st.metric("Verdict", data["verdict"])
            st.metric("Confidence", f"{data['confidence']}%")
            st.info(f"Matched Fact: {data['matched_fact']}")