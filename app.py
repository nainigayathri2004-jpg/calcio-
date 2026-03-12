import streamlit as st
st.title("joke of day")
joke = st.text_input("enter any joke in lang['en','de']")
st.write('below was the joke')
is_clicked = st.button('search',use_container_width=True,type='primary')
if is_clicked:
    import requests
    res = requests.get(url=f"https://v2.jokeapi.dev/joke/Any?lang={joke}")
    if res.status_code == 200:
        data = res.json()
        if data['type'] == 'twopart':
           st.info(data['setup'])
           st.info(data['delivery'])

        else:
          st.write(data['joke'])
        #   st.write(data['delivery'])