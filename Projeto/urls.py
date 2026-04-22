from django.contrib import admin
from django.urls import path

# Personalização do Admin
admin.site.site_header = "Gestão de Manutenção"
admin.site.site_title = "Sistema MER"
admin.site.index_title = "Painel Administrativo"

# Verifique se o colchete fecha no final!
urlpatterns = [
    path('admin/', admin.site.urls),
] # <-- ESTE COLCHETE É O QUE O ERRO DIZ QUE ESTÁ FALTANDO
