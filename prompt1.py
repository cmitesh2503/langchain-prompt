from langchain_huggingface import HuggingFaceChat
from langchain.schema import HumanMessage
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

st.header("TinyLlama Chat Tool")

if not token:
    st.error("HUGGINGFACEHUB_API_TOKEN not found in .env")
else:
    user_input = st.text_area("Enter your Prompt:")

    if st.button("Generate Response"):
        if user_input:
            try:
                # Use HuggingFaceChat for conversational models
                chat_model = HuggingFaceChat(
                    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
                    huggingfacehub_api_token=token
                )

                # Wrap user input as HumanMessage
                messages = [HumanMessage(content=user_input)]

                # Invoke chat model
                response = chat_model(messages)

                st.subheader("Response:")
                st.write(response)

            except Exception as e:
                st.error(f"Error generating response: {e}")
        else:
            st.warning("Please enter a prompt to generate a response.")