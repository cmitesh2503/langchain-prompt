from langchain_huggingface import HuggingFaceEndpoint
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()  # Load environment variables from .env file
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

st.header("Research Tool")

user_input = st.text_area("Enter your Prompt:")


if st.button("Generate Response"):
    if not token:
        st.error("HUGGINGFACEHUB_API_TOKEN not found in .env")
    elif not user_input:
        st.warning("Please enter a prompt to generate a response.")
    else:
        try:
            # Initialize the HuggingFaceEndpoint model (API-based)
            model = HuggingFaceEndpoint(
               # repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
                endpoint_url="https://api-inference.huggingface.co/models/EleutherAI/gpt-neo-125M",
                task= "conversational",  # ✅ correct task for HF API
                huggingfacehub_api_token=token
            )

            # Generate response
            response = model.invoke(user_input)

            # Display the response
            st.subheader("Response:")
            st.write(response)

        except Exception as e:
            st.error(f"Error generating response: {e}")