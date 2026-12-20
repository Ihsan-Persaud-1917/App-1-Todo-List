import streamlit as st
import file_IO

# global variable
todos = file_IO.get_todos()

def add_todo():
    todo = f"{st.session_state['new_todo']}\n"
    todos.append(todo)
    file_IO.write_todos(todos)

st.title('My Todo App')
st.subheader('This is my todo app.')
st.write('This app is meant to make sure you never miss a todo and become ultraproductive')


for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        file_IO.write_todos(todos)
        del st.session_state[todo]
        st.rerun()
    
st.text_input(label='', placeholder='Add a new todo...', on_change=add_todo, key='new_todo')
