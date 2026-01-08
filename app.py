import streamlit as st

st.title("나의 첫 웹 서비스")
name = st.text_input("이름을 입력하세요")

if st.button("인사하기"):
    st.write(f"안녕하세요, {name}님! 웹 사이트가 정상 작동 중입니다.")