from django.shortcuts import render

def index(request):
    lista_de_tarefas = ['Estudar Django', 'Fazer exercício', 'Comprar pão']

    dados = {
        'tarefas': lista_de_tarefas
    }

    return render(request, 'tarefas/lista_tarefas.html', dados)