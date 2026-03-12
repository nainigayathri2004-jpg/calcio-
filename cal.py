import streamlit as st
st.title("addition applicarion")
a=st.number_input("enter a num :",min_value=0)
b=st.number_input("enter b num :",min_value=0)
is_clicked=st.button("add",type="primary",use_container_width=True)
if is_clicked:
    st.write(int(a)*int(b))