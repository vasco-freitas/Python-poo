from ui import show_menu
from storage import save_tasks

tasks = []


def get_valid_index(msg):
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
     

def is_empty():
    if not tasks:
        print('Your list task is empty!\n')
        return True
    return False
    
def display_tasks():
    formatted = [f'{index}- {t["Title"]} {"✔" if t["Done"] else " "}'
        for index, t in enumerate(tasks, start=1)
        ]
    
    show_menu(formatted, 'Daily Tasks')
    
    
def add_task():
    new_task = input('Add your task: ' if tasks else 'Add your first task: ').strip().title()
    
    if not new_task:
        print('The task cannot be empty!')
        return
       
    task_dict = {'Title':new_task,
                'Done':False}
    tasks.append(task_dict)
    print('Task added!\n')
    
    save_tasks(tasks)    
        

def view_task_list():
    if is_empty():
        return
    
    display_tasks()
    input(f'Press Enter to return to menu...')    
            

def toggle_task():
    if is_empty():
        return 
    
    display_tasks()
    complete = get_valid_index('Task completed number: ')
    
    if complete is not None:
        tasks[complete]['Done'] = not tasks[complete]['Done']
        print('Task status updated!\n')
        
        save_tasks(tasks)


def remove_task():
    if is_empty():
        return

    display_tasks()
    remove = get_valid_index('Which task do you want to removed? ')
    
    if remove is not None:
        removed_task = tasks.pop(remove)
        print(f'Task {removed_task['Title']} was removed!\n')        
        
        save_tasks(tasks)