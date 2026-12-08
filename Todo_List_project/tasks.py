task = []

def is_empty():
    if not task:
        print('Your list task is empty!\n')
        return True
    return False
    
    
def display_tasks():
    for index, t in enumerate(task, start=1):
        status = '✔' if t['Done'] else ' '
        print(f'{index}- {t['Title']} {status}')
    
    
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
    complete = int(input('Task completed number: ')) -1
    task[complete]['Done'] = not task[complete]['Done']
    print('Task status updated!\n')


def remove_task():
    if is_empty():
        return
    
    try:
        display_tasks()
        remove = int(input('Which task do you want to removed? '))-1
        
        if 0 <= remove < len(task):
            print(f'Task {task[remove]['Title']} was removed!')
            task.pop(remove-1)
            
        else:
            print(f'The {remove+1} task does not exist!\n')

    except ValueError:
        print('Please, enter a valid number!')
        
        
        
        