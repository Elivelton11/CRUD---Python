from django.db import models

class Aluno(models.Model):
    #criar duas tabelas no banco de dados para armazenar as informações de registro
    nome = models.CharField(max_length=255)
    email = models.EmailField()

#exibir o nome do aluno ao printar a classe
    def __str__(self):  
        return self.nome
    

    #Para de fato criar a tabela no banco de dados deverá executar no terminal os seguintes comandos: 

    #1 - python .\manage.py makemigrations
    #2 - python .\manage.py migrate

    
