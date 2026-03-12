import google.generativeai as genai
import streamlit as st

genai.configure(api_key="AIzaSyBNPcHnWkbpi1PeaMSfUrFn8MyVePqldyM")

model = genai.GenerativeModel("gemini-pro")

response = model.generate_content("Tell me a joke")

print(response.text)