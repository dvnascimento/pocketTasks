import json
import os
import questionary
from time import sleep

MENU_WIDTH = 20

fileName = 'tasks.json'

if os.path.exists(fileName):
    with open(fileName, 'r', encoding='utf-8') as file:
        data = json.load(file)
else:
    data = []

def addTask():
    newTask = {'name': str, 'completed': False}

    newTask['name'] = input('Nome da tarefa: ')

    if newTask['name'] == '':
        print('Digite um nome para a tarefa.')
        return

    data.append(newTask)

    with open(fileName, 'w', encoding='utf-8') as file:
        try:
            json.dump(data, file, indent=4, ensure_ascii=False)
            print('Tarefa adicionada')
            sleep(1)

        except Exception as error:
            print('[ERRO]:', error)

def listTasks():
    exit = str
    choices = questionary.select(
        'Escolha o que quer listar:',
        choices=[
            questionary.Choice(title='Todas', value=0),
            questionary.Choice(title='Concluídas', value=True),
            questionary.Choice(title='Não concluídas', value=False)
            ],

    ).ask()

    while exit:
        for task in data:
            if choices:
                if task['completed']:
                    print(f'Nome: {task['name']} | Estado: {'Feito' if task['completed'] else 'Pendente'}')
            elif not choices:
                if not task['completed']:
                    print(f'Nome: {task['name']} | Estado: {'Feito' if task['completed'] else 'Pendente'}')
            else:
                print(f'Nome: {task['name']} | Estado: {'Feito' if task['completed'] else 'Pendente'}')

        exit = input('\nPressione enter para voltar...')

def finishTask():
    tasks = []

    for task in data:
        if not task['completed']:
            tasks.append(task)

    choices = questionary.checkbox(
        'Qual(is) tarefa(s) deseja concluir? Aperte espaço para selecionar',
        choices=[
            task["name"] for task in tasks
        ],
        instruction='(Use as setas para navegar e espaço para selecionar.\n Apenas Enter para voltar)\n'
    ).ask()

    for choice in choices:
        for task in data:
            if choice == task['name']:
                task['completed'] = True

    try:
        with open(fileName, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except Exception as error:
        print('[ERRO]:', error)

def deleteTask():

    choices = [
        questionary.Choice(
            title=f'Nome: {task["name"]} | Estado: {"Feito" if task["completed"] else "Pendente"}',
            value=task["name"]
        )
        for task in data
        ]

    selected = questionary.checkbox(
        'Qual(is) tarefa(s) deseja excluir?',
        choices=choices,
        instruction='(Use as setas para navegar e espaço para selecionar.\n Apenas Enter para voltar)\n'
    ).ask()

    for choice in selected:
        for task in data:
            if choice == task['name']:
                data.pop(data.index(task))

    try:
        with open(fileName, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except Exception as error:
        print('[ERRO]:', error)

def stats():
    tasks = 0
    completed = 0

    for task in data:
        tasks += 1
        if task['completed']:
            completed +=1

    exit = str

    while exit:
        print('='*MENU_WIDTH)
        print(f'{"ESTATÍSTICAS":^{MENU_WIDTH}}')
        print('='*MENU_WIDTH)

        if tasks > 0:    
            pending = tasks - completed 
            progress = (completed/tasks)*100    

            print(
            f'''
        Total de tarefas: {tasks}
        Completas: {completed}
        Pendetes: {pending}

        Progress: {progress:.0f}
            ''')
            print(f'[{"#"*int((progress/10)*2):-<20}]')
        else:
            print('Você ainda não tem tarefas.')

        exit = input('\nEnter para voltar...')
    