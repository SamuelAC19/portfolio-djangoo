from django.contrib import admin
from .models import Eu, Experiencia, Projeto, Habilidade


class EuAdmin(admin.ModelAdmin):
    list_display = ('nome', 'curso', 'instituicao')


class ExperienciaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_inicio', 'data_fim')


class ProjetoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'link')


class HabilidadeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'nivel')


admin.site.register(Eu, EuAdmin)
admin.site.register(Experiencia, ExperienciaAdmin)
admin.site.register(Projeto, ProjetoAdmin)
admin.site.register(Habilidade, HabilidadeAdmin)