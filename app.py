import random
import streamlit as st

st.title("Number Guessing Game")

if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 100)
    st.session_state.tries = 0
    st.session_state.over = False
    st.session_state.message = "Guess a number from 1 to 100. You have 7 tries."

guess = st.number_input("Your guess", min_value=1, max_value=100, step=1)

if st.button("Guess") and not st.session_state.over:
    st.session_state.tries += 1
    if guess == st.session_state.secret:
        st.session_state.message = f"Correct! Tries: {st.session_state.tries}"
        st.session_state.over = True
    elif st.session_state.tries == 7:
        st.session_state.message = f"Game over! It was {st.session_state.secret}"
        st.session_state.over = True
    else:
        hint = "Too low" if guess < st.session_state.secret else "Too high"
        st.session_state.message = f"{hint}. Tries left: {7 - st.session_state.tries}"

st.write(st.session_state.message)

if st.button("Play again"):
    st.session_state.clear()
    st.rerun()