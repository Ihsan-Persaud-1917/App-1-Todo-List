import streamlit as st
import file_IO

# global variable
todos = file_IO.get_todos()

def add_todo():
    todo = st.session_state['new_todo']
    todos.append(todo)
    file_IO.write_todos(todos)

st.title('My Todo App')
st.subheader('This is my todo app.')
st.write('This app is meant to make sure you never miss a todo and become ultraproductive')


for todo in todos:
    st.checkbox(todo)
    
st.text_input(label='', placeholder='Add a new todo...', on_change=add_todo, key='new_todo')

st.session_state