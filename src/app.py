# app.py

import streamlit as st
import hashlib

st.set_page_config(page_title="Secure Login Demo", page_icon="🔐")

st.title("🔐 Secure Login System")
st.write("Create your account")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Sign Up"):

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    with open("data/wordlist.txt", "r") as wf:
        words = wf.read().splitlines()

    cracked = False

    for word in words:

        hashed_word = hashlib.sha256(word.encode()).hexdigest()

        if hashed_word == hashed_password:

            st.error("⚠️ Security Alert: Your password is vulnerable to dictionary attacks.")
            st.write(f"Detected Password: {word}")

            cracked = True
            break

    if not cracked:
        st.success("✅ Strong Password Detected")
        st.write("Your password was not identified using the current attack dictionary.")
