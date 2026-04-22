from django.urls import path
from . import views  # Importa as funções do arquivo views.py

urlpatterns = [
    # Escolha qual função você quer que apareça na página inicial ('')
    path('', views.home, name='index'), 
]
