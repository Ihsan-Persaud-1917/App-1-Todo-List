FILEPATH = 'todos.txt'

#-------------------------------------------------------------------------------------
     
def get_todos(filepath_arg=FILEPATH):
    """
    Reads a text file and returns the list of
    to-do items.
    
    Creates a file if it doesn't exist
    """
    try:
        with open(filepath_arg, 'a') as file:
            pass
            
        with open(filepath_arg, 'r') as file:
            todos = file.readlines() 
        return todos
    
    except OSError as error:
        print(f"File error: {error}")
        return None
        
#-------------------------------------------------------------------------------------
     
def print_todos(todos):
    """
    Displays an indexed list of to-do items
    """
    for index, item in enumerate(todos):
        print(f"{index + 1}. {item.strip()}")
        
#-------------------------------------------------------------------------------------
     
def write_todos(todos, filepath_arg=FILEPATH):
    """
    Write the to-do items list in the text file.
    """
    try:
        with open(filepath_arg, 'w') as file:
            file.writelines(todos)
    
    except OSError as error:
        print(f"File error: {error}")