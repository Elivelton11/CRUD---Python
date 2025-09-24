from django.shortcuts import render, redirect, get_object_or_404
from .models import Aluno
from django.http import HttpResponse

def criar_aluno(request):
    if request.method == 'GET':
        alunos = Aluno.objects.all() #Busca todas as informações dos alunos registradas no banco de dados 
        return render(request,'criar_alunos.html', {'alunos': alunos}) #criar a chave de context para que ele acesse o template
    
    elif request.method == 'POST':
        nome = request.POST.get('nome') #Irá armazenar a informação na coluna nome
        email = request.POST.get('email') #Irá armazenar a informação na coluna email
        
        aluno = Aluno(
            nome = nome, # 'nome' a esquerda se trata do nome da coluna no banco de dados e a direita é o que vai ser adicionado
            email = email, # 'email' a esquerda se trata do nome da coluna no banco de dados e a direita é o que vai ser adicionado
        )

        aluno.save() # Salva as informações preenchidas diretamente no banco de dados

        return redirect('criar_aluno')
    
def deletar_aluno(request, id):

    aluno= get_object_or_404(Aluno, id=id) #Localiza o usuário pelo id de registro no banco de dados, caso não tenha id retorna com erro 404
    aluno.delete() #Deleta usuário do banco de dados

    return redirect('criar_aluno')
    
def atualizar_aluno(request, id):

    aluno= get_object_or_404(Aluno, id=id) #Localiza o usuário pelo id de registro no banco de dados, caso não tenha id retorna com erro 404
    nome = request.POST.get('nome') #Captura a informação na coluna nome
    email = request.POST.get('email') #Captura a informação na coluna email
    aluno.nome = nome
    aluno.email = email

    aluno.save()

    return redirect('criar_aluno')

