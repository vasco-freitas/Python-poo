import pytest
from pathlib import Path
from storage import save_tasks, load_tasks


@pytest.mark.parametrize(
    "tasks_input",
    [
        [], #Cenário 1: lista vazia
        [{"Title": "Estudar Python", "Done": True}], #cenario 2: Uma tarefa por realizar
        [
            {"Title": "Estudar Python", "Done": True},
            {"Title": "Treinar", "Done": False}   
        ],  #cenario 3: multiplas tarefas mistas    
    ]
) 

def test_save_and_load_parametrize(tmp_path, tasks_input):
    '''Testa o armazenamento e carregamento com varios tipos de listas usando tmp_path''' 
    # 1. Cria um ficheiro temporário isolado para este teste específico
    fake_file = tmp_path / 'tasks.json'
    
    # 2. Guarda os dados no ficheiro temporário
    save_tasks(tasks_input, file_path=fake_file)
    
    # 3. Carrega de volta
    result = load_tasks(file_path=fake_file)
    
    # 4. Valida se o que foi guardado é exatamente igual ao que foi lido
    assert result == tasks_input
    
    
def test_load_tasks_file_not_found(tmp_path):
    '''Testa se o load_tasks devolve lista vazia quando nao existe ficheiro'''
    
    fake_file = tmp_path / 'ficheiro_nao_existe.json'

    result = load_tasks(file_path=fake_file)
     
    assert result == []
    
    
def test_load_tasks_corrupted_file(tmp_path):
    '''Testa se nao corrompe o ficheiro com texto errado'''
    
    fake_file = tmp_path / 'tasks.json'
    
    fake_file.write_text('Json invalido[}{}]')
    
    result = load_tasks(file_path=fake_file)
    
    # Deve apanhar o erro internamente e devolver uma lista vazia em segurança
    assert result == []

