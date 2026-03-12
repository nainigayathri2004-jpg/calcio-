import streamlit as st
st.title("TOP NEWS")
country=st.text_input("enter any country name")
language = st.text_input("enter any language")
is_clicked = st.button('submit',use_container_width=True, type='primary')

if is_clicked:
   import requests
   res=requests.get(url=f"https://api.worldnewsapi.com/top-news?source-country={country}&language={language}&api-key=78ba0a3f03364ea5bf69bbaf0c915098")
   if res.status_code == 200:
    data = ["sports", "politics", "technology"]

news = st.text_input("Enter news category: ")
if news in data:
    st.write("Category available")
    st.write("showing news for:",country)
else:
    st.write("Category not available")

    st.write("failed")
