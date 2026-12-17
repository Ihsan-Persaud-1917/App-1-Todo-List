import user_actions
import time

now = time.strftime("%b %d, %Y %H:%M:%S")
print(f"It is {now}.\n")

while True:
    user_action = input("Type add, show, edit, complete or exit: ").strip().lower()
            
    #-------------------------------------------------------------------------------------
      
    if user_action.startswith('add'):
        user_actions.add(user_action)
        
    #-------------------------------------------------------------------------------------
  
    elif user_action.startswith('show'):
        user_actions.show()
        
    #-------------------------------------------------------------------------------------
    
    elif user_action.startswith('edit'):
        try:
            user_actions.edit(user_action)
            
        except ValueError:
            print('Your command is not valid.')
            continue
        
    #-------------------------------------------------------------------------------------
  
    elif user_action.startswith('complete'):
        try:
            user_actions.complete(user_action)
            
        except IndexError:
            print('There is no item with that number.')
            continue
        
    #-------------------------------------------------------------------------------------
  
    elif user_action.startswith('exit'):
        break
          
    #-------------------------------------------------------------------------------------
    
    # 'else' used for final conditional result
    else:
        print('Command is not valid.')

print("Bye!")


