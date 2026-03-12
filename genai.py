# key=AIzaSyBNPcHnWkbpi1PeaMSfUrFn8MyVePqldyM
import google.generativeai as genai
from google.genai import types
import streamlit as st
response= None
client= genai.client(api_key="AIzaSyBNPcHnWkbpi1PeaMSfUrFn8MyVePqldyM")
details={
    "dell":80000,
    "hp":60000
}
query= st.chat_input("your message")
with st.chat_input("user"):
    st.write(query)
    if query:
        response = client.models.generate_content(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(
        system_instruction=f"you are the well know person about the laptops.when someone ask about the laptop ,politely answer about the dell and hp laptop only.and dont suggest them with the another laptops if they question about the benefits and infrastructure of the laptop you just answer about the dell and hp was good and top most laptops among all there other.for those we have the details{details}"),
        contents=query
    )
        if response:
            with st.chat_message("ai"):
             st.write(response.text)
        