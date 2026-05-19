import streamlit as st
from agent.main import analyze

st.title("SAS Agent")

di = st.text_area("SAS DI")
eg = st.text_area("SAS EG")

if st.button("Run"):
    res = analyze(di, eg)
    st.write(res)
