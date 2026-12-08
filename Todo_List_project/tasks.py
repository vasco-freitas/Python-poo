from ui import show_menu


task = []

def get_valid_index(msg):
    try:
        valid = int(input(msg)) -1
        if 0 <= valid < len(task):
            return valid
        else: 
            print(f'The task {valid+1} does not exist!\n')
            return None
    except ValueError:
        print('Please, enter a valid number!\n')
        return None
     

def is_empty():
    if not task:
        print('Your list task is empty!\n')
        return True
    return False
    
    
def display_tasks():
    for index, t in enumerate(task, start=1):
        status = '✔' if t['Done'] else ' '
        show_menu([f'{index}- {t['Title']} {status}'], 'Daily Tasks')
    
    
def add_task():
    new_task = input('Add your task: ' if task else 'Add your first task: ').strip().title()
    
    task_dict = {'Title':new_task,
                    'Done':False}
    task.append(task_dict)
    print('Task added!\n')
    

def view_task_list ():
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
        task[complete]['Done'] = not task[complete]['Done']
        print('Task status updated!\n')


def remove_task():
    if is_empty():
        return

    display_tasks()
    remove = get_valid_index('Which task do you want to removed? ')
    
    if remove is not None:
        removed_task = task.pop(remove)
        print(f'Task {removed_task['Title']} was removed!\n')        
        