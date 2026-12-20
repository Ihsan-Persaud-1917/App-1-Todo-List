import file_IO
import PySimpleGUI as sg
import time
import os

if not os.path.exists(file_IO.FILEPATH):
    with open(file_IO.FILEPATH, 'w') as file:
        pass


sg.theme('Black')

clock = sg.Text('', key='clock')

label = sg.Text('Type in a to-do')
input_box = sg.InputText(tooltip='Enter todo', key="todo")
add_button = sg.Button('Add',
                       mouseover_colors='LightBlue2',
                       tooltip='Adds a todo to the list')

list_box = sg.Listbox(values=file_IO.get_todos(),
                      key="todos",
                      enable_events=True,
                      size=[45, 10])

edit_button = sg.Button('Edit')

complete_button = sg.Button('Complete',
                            mouseover_colors='LightBlue2',
                            tooltip='Removes a todo from the list')

complete_label = sg.Text(key='Complete_label')

exit_button = sg.Button('Exit')

window = sg.Window('My To-Do App', 
                   layout=[[clock,],
                           [label], 
                           [input_box, add_button],
                           [list_box, edit_button, complete_button],
                           [exit_button, complete_label]],
                   font=('Helvetica', 20),
                   size=[1000, 600])

while True:
    event, values = window.read(timeout=200)
    
    if event == sg.WIN_CLOSED:
        break
    
    window['clock'].update(value=time.strftime("%b %d, %Y %H:%M:%S"))
    # print(1, event)
    # print(2, values)
    # print(3, values['todos'])

    match event:
        case 'Add':
            new_todo = f"{values['todo']}"
            if new_todo == '':
                sg.Popup('Please enter a todo', font=('Helvetica', 20))
            else:
                new_todo = new_todo + '\n'
                todos = file_IO.get_todos()
                
                todos.append(new_todo)
                file_IO.write_todos(todos)
                window['todos'].update(values=todos)
           
        case 'Edit':
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo'] + '\n'
                
                todos = file_IO.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                file_IO.write_todos(todos)
                
                window['todos'].update(values=todos)
            except IndexError:
                sg.Popup('Please select an item first', font=('Helvetica', 20))
                
            
        case 'todos':
            window['todo'].update(value=values['todos'][0])
            
        case 'Complete':
            try:
                todo_to_complete = values['todos'][0]
                todos = file_IO.get_todos()
                index = todos.index(todo_to_complete)
                completed_todo = todos.pop(index).strip('\n')
                file_IO.write_todos(todos)
                window['todos'].update(values=todos)
                
                window['Complete_label'].update(value=f"{completed_todo} was completed!")
            except IndexError:
                sg.Popup('Please select an item first', font=('Helvetica', 20)) 
        case 'Exit':
            break
    
window.close()