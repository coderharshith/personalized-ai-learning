import streamlit as st
import requests

st.set_page_config(page_title="AI Learning Dashboard", layout="wide")

API_BASE = st.secrets.get("API_BASE", "http://localhost:8000")

st.title("📚 Personalized AI Learning — Dashboard")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Students")
    if st.button("Load Students"):
        res = requests.get(f"{API_BASE}/students/")
        st.json(res.json())

with col2:
    st.subheader("Semantic Recommendations")
    student_id = st.number_input("Student ID", min_value=1, value=1)
    query = st.text_input("Query", "intro to linear regression")
    k = st.slider("Top K", 1, 10, 5)
    if st.button("Search"):
        payload = {"student_id": int(student_id), "query": query, "k": int(k)}
        res = requests.post(f"{API_BASE}/recommendations/semantic", json=payload)
        st.json(res.json())

st.caption("Set `API_BASE` in `.streamlit/secrets.toml` for remote deployments.")