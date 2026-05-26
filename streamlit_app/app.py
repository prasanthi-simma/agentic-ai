import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Load Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    google_api_key = "AIzaSyAWxiicb4P2t0g30_zqo0KR8PjhLohwaos",
    temperature=0.3
)

# Streamlit UI
st.title("Medical Report Analyzer")

report = st.text_area("Paste your medical report here")

if st.button("Analyze Report"):

    if report.strip() == "":
        st.warning("Please paste the medical report.")
    
    else:

        prompt = f"""
        You are a medical assistant.

        Analyze the following medical report and provide:
        1. Summary
        2. Important abnormalities
        3. Possible health concerns
        4. Suggested precautions

        Medical Report:
        {report}
        """

        with st.spinner("Analyzing report..."):
            response = model.invoke(prompt)

        st.subheader("Analysis Result")
        st.write(response.text)