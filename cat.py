import streamlit as st
import requests
st.title ("**CUTIE CAT**")
query=st.text_input("enter any query like black,white,cute,fat")
limit=st.text_input("enter the limit")
size=st.text_input("enter the size")
theme=st.text_input("enterthe theme")
st.write("below was the cutie cat images")
is_clicked = st.button('search',type='primary')
if is_clicked:
    res =  requests.get(url=f"https://api.ai-cats.net/v1/cat/search?query={query}&limit={limit}&size={size}&theme={theme}&descending=false")
    if res.status_code == 200:
        data = res.json()
        for a in data:
            st.image(a["url"],caption="cutie cat")
    else:
         st.error("failed to fetch cat images")
    