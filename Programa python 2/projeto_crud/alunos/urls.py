from django.urls import path 
from . import views

urlpatterns = [
    path('criar_aluno/', views.criar_aluno, name="criar_aluno"), # extensão da url para registrar os dados de login
    path('deletar_aluno/<int:id>', views.deletar_aluno, name="deletar_aluno"), # extensão interativa para realizar a exclusão do registro no banco de dados 
    path('atualizar_aluno/<int:id>', views.atualizar_aluno, name="atualizar_aluno") # extensão interativa para atualizar o registro no banco de dados 
]