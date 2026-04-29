import streamlit as st
import random

st.title("🎮 Number Guessing Game")
st.write("Main 1 se 10 ke beech ek number sooch raha hoon!")

# Session state — game ka data save rehta hai
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 10)
    st.session_state.chances = 3
    st.session_state.game_over = False
    st.session_state.message = ""

naam = st.text_input("Apna naam daalo:")

if not st.session_state.game_over:
    guess = st.number_input("Guess karo (1-10):", min_value=1, max_value=10, step=1)

    if st.button("Submit Guess"):
        st.session_state.chances -= 1

        if guess == st.session_state.secret:
            st.success(f"🎉 Bilkul sahi {naam}! Number tha {st.session_state.secret}")
            st.session_state.game_over = True
        elif st.session_state.chances == 0:
            st.error(f"😢 Game Over! Number tha {st.session_state.secret}")
            st.session_state.game_over = True
        elif guess < st.session_state.secret:
            st.warning(f"📈 Chota hai! {st.session_state.chances} chances bache hain")
        else:
            st.warning(f"📉 Bada hai! {st.session_state.chances} chances bache hain")

if st.session_state.game_over:
    if st.button("🔄 Dobara Khelo"):
        st.session_state.secret = random.randint(1, 10)
        st.session_state.chances = 3
        st.session_state.game_over = False
        st.rerun()