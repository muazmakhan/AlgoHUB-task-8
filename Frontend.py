import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"
st.title("📒 Capstone Notes App")

with st.form("add"):
    title = st.text_input("Title")
    content = st.text_area("Content")
    if st.form_submit_button("Save"):
        requests.post(f"{API_URL}/notes", json={"title": title, "content": content})
        st.rerun()

st.divider()
notes = requests.get(f"{API_URL}/notes").json()
for note in notes:
    st.write(f"**{note['title']}**")
    st.write(note['content'])
    if st.button("Delete", key=note['id']):
        requests.delete(f"{API_URL}/notes/{note['id']}")
        st.rerun()