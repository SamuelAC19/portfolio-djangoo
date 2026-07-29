from django.db import models


class Eu(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    curso = models.CharField(max_length=100)
    instituicao = models.CharField(max_length=100)
    descricao = models.TextField()
    foto = models.ImageField(upload_to='fotos/', blank=True, null=True)

    github = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    whatsapp = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nome


class Experiencia(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    data_inicio = models.DateField()
    data_fim = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.titulo


class Projeto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    tecnologias = models.CharField(max_length=300, blank=True)
    link = models.URLField(blank=True, null=True)
    imagem = models.ImageField(upload_to='projetos/', blank=True, null=True)

    def __str__(self):
        return self.nome


class Habilidade(models.Model):
    nome = models.CharField(max_length=100)
    nivel = models.CharField(max_length=50)

    def __str__(self):
        return self.nome