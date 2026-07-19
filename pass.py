import streamlit as st
import random as rd
st.title("Random Password Generator")
password = ""
length = st.number_input("Enter Password Length",min_value=1,step=1)
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@%^&*"
if st.button("Generate Password"):
    for i in range(int(length)):
        character = rd.choice(characters)
        password += character
st.write(f"Your Password: {password}")