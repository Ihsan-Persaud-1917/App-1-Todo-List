import file_IO
import time

def add(user_action):
    """
    Allows a user to enter both the add command and the new todo in the same field
    """
    todo = user_action[4:].strip().capitalize() + '\n'
    # slicing starting from, and including, position 4 (0-based) 
    # onwards indefinitely unless you add a number after the colon

    todos = file_IO.get_todos()
    
    todos.append(todo)

    file_IO.write_todos(todos)

#-------------------------------------------------------------------------------------
    
def show():
    """
    Displays all todos
    """
    todos = file_IO.get_todos()

    file_IO.print_todos(todos)
        
#-------------------------------------------------------------------------------------
    
def edit(user_action):
    """
    Allows the user to enter both the edit command and the index in the same field.
    The new todo/change occurs in a separate field
    """
    number = int(user_action[5:]) - 1

    todos = file_IO.get_todos()

    print('Here are the existing todos:')
    file_IO.print_todos(todos)
    
    todos[number] = input("Enter new todo: ").strip().capitalize() + "\n"

    print('Here is how it will look:')
    file_IO.print_todos(todos)

    file_IO.write_todos(todos)
        
#-------------------------------------------------------------------------------------
       
def complete(user_action):
    """
    Allows the user to do enter both the complete command 
    and the index of the todo to mark as complete in the same field
    """
    number = int(user_action[9:]) - 1

    todos = file_IO.get_todos()

    todo_to_remove = todos.pop(number).strip()

    file_IO.write_todos(todos)

    print(f"{todo_to_remove} has been marked as done!")