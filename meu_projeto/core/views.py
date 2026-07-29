from django.shortcuts import render
from .models import Eu, Experiencia, Projeto, Habilidade


def home(request):
    dados = Eu.objects.first()
    experiencias = Experiencia.objects.all()
    projetos = Projeto.objects.all()
    habilidades = Habilidade.objects.all()

    return render(request, 'index.html', {
        'dados': dados,
        'experiencias': experiencias,
        'projetos': projetos,
        'habilidades': habilidades,
    })
def detalhe_projeto(request, id):
    projeto = Projeto.objects.get(id=id)

    tecnologias = []

    if projeto.tecnologias:
        tecnologias = [
            tecnologia.strip()
            for tecnologia in projeto.tecnologias.split(',')
        ]

    return render(request, 'detalhe_projeto.html', {
        'projeto': projeto,
        'tecnologias': tecnologias,
    })