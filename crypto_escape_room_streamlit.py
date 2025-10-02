import streamlit as st
from Crypto.Cipher import AES
import hashlib, base64

# Page settings
st.set_page_config(page_title="Crypto Escape Room", page_icon="🔒")

# Background image
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://raw.githubusercontent.com/username/repo/main/images/room1.jpg");
        background-size: cover;
    }
    </style>
    """, unsafe_allow_html=True
)

# Title
st.title("🔐 Crypto Escape Room")
st.subheader("Decrypt the puzzle to unlock the next room!")

# Simple Caesar Cipher Puzzle
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            stay_in_alphabet = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - stay_in_alphabet + shift) % 26 + stay_in_alphabet)
        else:
            result += char
    return result

# Level setup
if "level" not in st.session_state:
    st.session_state.level = 1

# Level 1 puzzle
if st.session_state.level == 1:
    plain_text = "HELLO"
    shift = 3
    puzzle = caesar_encrypt(plain_text, shift)
    st.write(f"Puzzle (Level 1): {puzzle}")

answer = st.text_input("Enter decrypted text:")

if st.button("Submit"):
    if answer.upper() == plain_text:
        st.success("🎉 Correct! Room unlocked!")
        st.session_state.level += 1
        st.image("https://raw.githubusercontent.com/username/repo/main/images/door_open.png")
    else:
        st.error("❌ Wrong! Try again.")

# Level 2 (placeholder for next cipher)
if st.session_state.level == 2:
    st.write("Level 2 coming soon! Vigenère or AES puzzle will be here!")