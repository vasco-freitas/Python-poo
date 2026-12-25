import tasks

def test_empty_task(capsys):
    pass


def test_add_task(monkeypatch):
    todo_tasks = []
    
    #1. Simula o que o utilizador digita no teclado
    monkeypatch.setattr('builtins.input', lambda _: 'Buy bread!')
    #2. Substitui save_tasks por uma funçao que nao faz nada(evita gravar no ficheiro)
    monkeypatch.setattr(tasks, 'save_tasks', lambda _: None)
    
    tasks.add_task(todo_tasks)
    
    assert len(todo_tasks) == 1
    assert todo_tasks[0]['Title'] == 'Buy bread!'
    assert todo_tasks[0]['Done'] is False
    
