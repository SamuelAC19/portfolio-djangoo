from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('projeto/<int:id>/', views.detalhe_projeto, name='detalhe_projeto'),
]