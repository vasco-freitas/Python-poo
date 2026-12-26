from ui import display_tasks
from storage import save_tasks


def get_valid_index(msg:str, tasks:list) -> int | None:
    '''Pede um indice ao utilzador, com as possiveis mensagens de erro ou acerto!'''
    
    try:
        valid = int(input(msg)) -1
        if 0 <= valid < len(tasks):
            return valid
        else: 
            print(f'The task {valid+1} does not exist!\n')
            return None
    except ValueError:
        print('Please, enter a valid number!\n')
        return None
     

def is_empty(tasks: list[dict]) -> bool:
    if not tasks:
        print('Your list task is empty!\n')
        return True
    return False
    

def add_task(tasks: list[dict]) -> None:
    new_task = input('Add your task: ' if tasks else 'Add your first task: ').strip().capitalize()
    
    if not new_task:
        print('The task cannot be empty!')
        return
       
    task_dict = {'Title':new_task,
                'Done':False}
    tasks.append(task_dict)
    print('Task added!\n')
    
    save_tasks(tasks)    
        

def view_task_list(tasks: list[dict]) -> None:
    if is_empty(tasks):
        return
    
    display_tasks(tasks)
    input(f'Press Enter to return to menu...\n')    
            

def toggle_task(tasks: list[dict]) -> None:
    if is_empty(tasks):
        return 
    
    display_tasks(tasks)
    complete = get_valid_index('Task completed number: ', tasks)
    
    if complete is not None:
        tasks[complete]['Done'] = not tasks[complete]['Done']
        print('Task status updated!\n')
        
        save_tasks(tasks)


def remove_task(tasks: list[dict]) -> None:
    if is_empty(tasks):
        return

    display_tasks(tasks)
    remove = get_valid_index('Which task do you want to removed? ', tasks)
    
    if remove is not None:
        removed_task = tasks.pop(remove)
        print(f'Task {removed_task['Title']} was removed!\n')        
        
        save_tasks(tasks)