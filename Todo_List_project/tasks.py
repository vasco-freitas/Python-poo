task = []

def confirm_task():
    if not task:
        print('Your list task is empty!\n')
    
    
def display_tasks():
    for index, t in enumerate(task, start=1):
        status = '✔' if t['Done'] else ' '
        print(f'{index}- {t['Title']} {status}\n')
    
    
def add_task():
    new_task = input('Ad your task' if len(task) > 0 else 'Add your first task: ').strip().title()
    if not new_task:
        print('Error: Task cannot be empty!\n')
    else:
        task_dict = {'Title':new_task,
                     'Done':False}
        task.append(task_dict)
        print('Task added!\n')
        

def view_task_list ():
    confirm_task()
    
    if task:
        display_tasks()
        input(f'Press Enter to return to menu...')    
            

def toggle_task():
    confirm_task()
    if task:
        display_tasks()
        complete = int(input('Task completed number: ')) 
        task[complete-1]['Done'] = not task[complete-1]['Done']
        print('Task status updated!\n')
        