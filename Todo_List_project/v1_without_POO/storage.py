"""
r: leitura
w: escrita ( subscreve o conteúdo existente)
a: anexa ao final do arquivo
r+: leitura e escrita
"""

from json import dump, load
from pathlib import Path

DATA_FILE = Path(__file__).parent / 'data' / 'tasks.json'


def save_tasks(tasks:list) -> None:
    """Guarda a lista de tarefas no ficheiro JSON."""
    
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        
        with open (DATA_FILE, 'w', encoding='utf-8') as file:
            dump(tasks, file, indent=4, ensure_ascii=False)
            
    except OSError as error:
        print(f'Error saving tasks: {error}')
        

