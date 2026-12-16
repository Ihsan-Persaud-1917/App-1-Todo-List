filepath = 'todos.txt'
        
#-------------------------------------------------------------------------------------
     
def get_todos(filepath_arg=filepath):
    """
    Reads a text file and returns the list of
    to-do items.
    """
    with open(filepath_arg, 'r') as file:
        todos = file.readlines() 
    return todos
        
#-------------------------------------------------------------------------------------
     
def print_todos(todos):
    """
    Displays an indexed list of to-do items
    """
    for index, item in enumerate(todos):
        print(f"{index + 1}. {item.strip()}")
        
#-------------------------------------------------------------------------------------
     
def write_todos(todos, filepath_arg=filepath):
    """
    Write the to-do items list in the text file.
    """
    with open(filepath_arg, 'w') as file:
        file.writelines(todos)