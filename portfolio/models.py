from django.db import models

# Create your models here.
class Habilidade(models.Model):
    nome = models.CharField(max_length=100)
    nivel = models.CharField(max_length=50)

    def __str__(self):
        return self.nome
    
class Projeto(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    tecnologia = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    ano = models.IntegerField()
    status = models.CharField(max_length=100)
    github = models.URLField(blank=True, null=True)
    demo = models.URLField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)  # Adicione esta linha

    def __str__(self):
        return self.titulo