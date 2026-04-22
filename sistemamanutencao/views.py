from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.http import HttpResponse

from django.shortcuts import render

def home(request):
    return render(request, 'index.html')
from django.shortcuts import render
from .models import Equipamento

def lista_equipamentos(request):
    # Busca todos os equipamentos para listar no HTML
    equipamentos = Equipamento.objects.all()
    return render(request, 'lista_equipamentos.html', {'equipamentos': equipamentos})
