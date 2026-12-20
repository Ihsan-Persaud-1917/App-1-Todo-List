import streamlit as st
import file_IO

todos = file_IO.get_todos()

st.title('My Todo App')
st.subheader('This is my todo app.')
st.write('This app is meant to make sure you never miss a todo and become ultraproductive')

for todo in todos:
    st.checkbox(todo)
    
st.text_input(label='', placeholder='Add a new todo...')
