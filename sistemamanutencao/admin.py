from django.contrib import admin
from .models import Fornecedor, Local, MarcaModelo, Equipamento, Manutencao, ItemManutencao

# Isso permite adicionar os valores/itens diretamente na tela de Manutenção
class ItemManutencaoInline(admin.TabularInline):
    model = ItemManutencao
    extra = 1 # Quantidade de linhas em branco que aparecem por padrão

@admin.register(Manutencao)
class ManutencaoAdmin(admin.ModelAdmin):
    list_display = ('equipamento', 'data_manutencao', 'nota_fiscal', 'fornecedor')
    inlines = [ItemManutencaoInline]

admin.site.register(Equipamento)
admin.site.register(Fornecedor)
admin.site.register(Local)
admin.site.register(MarcaModelo)
