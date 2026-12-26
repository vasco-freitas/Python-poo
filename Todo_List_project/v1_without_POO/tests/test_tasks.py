import tasks


def test_get_valid_index_success(monkeypatch):
    '''Testa a validacao de dados com sucesso'''
    fake_tasks = [{'Title': 'Buy computer!', 'Done': 'True'},
                  {'Title': 'Buy bread', 'Done': False}] 
    
    monkeypatch.setattr('builtins.input', lambda _: 2)
    
    response = tasks.get_valid_index('Choose: ', fake_tasks)
    
    assert response == 1
    assert isinstance(response, int)

    
def test_get_valid_index_unsuccessful(monkeypatch, capsys):
    '''Testa a vlidacao de dados insucessas'''
    fake_tasks = [] 
    
    monkeypatch.setattr('builtins.input', lambda _: '1')
    response = tasks.get_valid_index('Choose: ', fake_tasks)
        
    captured = capsys.readouterr()
    
    assert 'The task 1 does not exist!' in captured.out
    assert response is None
    
    
def test_get_valid_index_with_letters(monkeypatch, capsys):
    '''Testa a validacao de dados com dados invalidos, testanto a mensagem de erro'''
    fake_tasks = [] 
    
    monkeypatch.setattr('builtins.input', lambda _: '1abc')
    response = tasks.get_valid_index('Choose: ', fake_tasks)
        
    captured = capsys.readouterr()
    
    assert 'Please, enter a valid number!' in captured.out
    assert response is None
    
        
def test_is_empty_when_empty(capsys):
    '''Testa se a funcao deteta corretamente uma lista vazia e imprime o aviso.'''
    
    todo_tasks = []
    
    response = tasks.is_empty(todo_tasks)
    captured = capsys.readouterr()
    
    assert response is True 
    assert 'Your list task is empty!' in captured.out  
    

def test_is_empty_when_not_empty():
    """Testa se a funçao retorna False se a lista contem tarefas."""
    
    tasks_true = [{'Title': 'Buy computer!',
                   'Done': 'True'},
                  {'Title': 'Buy bread',
                   'Done': False}] 
    
    assert tasks.is_empty(tasks_true) is False
    

def test_add_task(monkeypatch, capsys):
    '''Testa se a função add_task adiciona uma nova tarefa com o título correto,
    define o estado 'Done' como False, evita gravar no disco e exibe o feedback visual.'''''''''
    todo_tasks = []
    
    #1. Simula o que o utilizador digita no teclado
    monkeypatch.setattr('builtins.input', lambda _: 'Buy bread!')
    #2. Substitui save_tasks por uma funçao que nao faz nada(evita gravar no ficheiro)
    monkeypatch.setattr(tasks, 'save_tasks', lambda _: None)
    
    tasks.add_task(todo_tasks)
    
    #Captura a mensagem de texto de saida no terminal
    captured = capsys.readouterr()
    
    assert len(todo_tasks) == 1
    assert todo_tasks[0]['Title'] == 'Buy bread!'
    assert todo_tasks[0]['Done'] is False
    assert isinstance(todo_tasks, list)
    assert 'Task added!' in captured.out
    
    
def test_view_task_list(monkeypatch, capsys):
    '''Testa a visualizacao da lista enquanto tem intens'''
    fake_tasks = [{'Title': 'Buy computer!', 'Done': 'True'}]
    
    monkeypatch.setattr('builtins.input', lambda prompt: print(prompt, end=''))
    tasks.view_task_list(fake_tasks)
    captured = capsys.readouterr()
    
    assert '1- Buy computer!' in captured.out
#    assert '┌─── Daily Tasks ────┐\n│ 1- Buy computer! ✔ │\n└────────────────────┘' in captured.out
    assert 'Press Enter to return to menu...' in captured.out
    
    
def task_view_list_empty(capsys):
    '''Testa visualizacao da lista vazia'''
    
    fake_tasks = []
    
    tasks.view_task_list(fake_tasks)
    captured = capsys.readouterr()
    
    assert 'Your list task is empty!' in captured.out
    assert 'Press Enter to return to menu...' not in captured.out
    
    
def test_display_tasks(capsys):
    '''Teste a fomataçao de texto'''
    
    fake_tasks = [
        {'Title': 'Buy computer!', 'Done': True},
        {'Title': 'Buy bread', 'Done': False}]
    
    tasks.display_tasks(fake_tasks)
    captured = capsys.readouterr()
    
    assert '1- Buy computer! ✔' in captured.out
    assert '2- Buy bread ✔' not in captured.out
    assert 'Daily Tasks' in captured.out
    