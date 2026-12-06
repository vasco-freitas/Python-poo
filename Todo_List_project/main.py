from tasks import  add_task, view_task_list

def main():
    while True:
        print("""[1] Add new task
[2] View task list
[0] Exit""")
        
        option = input('\nChoose your option: ').strip()

        if option == '1':
            add_task()
        
        elif option == '2':
            view_task_list()
            
        elif option == '0':
            print('Bye! See you next time :)')
            break
        
        else:
            print(f'Option {option} is invalid!')

if __name__ == '__main__':
    main()