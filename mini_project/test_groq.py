
import streamlit as st
from groq import Groq

st.title("Groq API Connection Test")

try:
    api_key = st.secrets["GROQ_API_KEY"]

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "Reply with: Groq connection successful!"
            }
        ],
        temperature=0
    )

    st.success("Groq API connected successfully!")

    st.write(response.choices[0].message.content)

except Exception as e:
    st.error("Groq API connection failed.")
    st.write(str(e))
