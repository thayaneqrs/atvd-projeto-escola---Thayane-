from django.contrib import admin
from django.urls import path, include
from . import views 

app_name = 'alunos'

urlpatterns = [
    path('', views.lista_view, name = 'lista'),
    path('novo/', views.novo_view, name = 'novo'),
    path('', views.detalhe_view, name = 'detalhe'),
    
]
