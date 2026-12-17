import streamlit as st

st.title("Mon premier site web")
st.write("Hello World !")

prenom = st.text_input("Quel est ton prénom ?")

if st.button("Valider"):
    st.success(f"Bienvenue {prenom} !")
