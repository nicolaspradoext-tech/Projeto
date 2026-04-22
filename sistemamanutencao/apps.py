from django.apps import AppConfig

class SistemamanutencaoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sistemamanutencao'

    from django.apps import AppConfig

class SuaAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'nome_da_sua_app'
    verbose_name = 'Controle de Equipamentos' # Nome que aparecerá no menu lateral
