from django.db import models

class Fornecedor(models.Model):
    nome = models.CharField("Nome", max_length=100) 
    cnpj = models.CharField("CNPJ", max_length=18, unique=True)
    telefone = models.CharField("Telefone", max_length=20)
    email = models.EmailField("E-mail")

    class Meta:
        verbose_name = "Fornecedor"
        verbose_name_plural = "Fornecedores"  # Aqui força o plural certo

    def __str__(self):
        return self.nome

class Local(models.Model):
    predio = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    def __str__(self):
        return f"{self.predio}"

class MarcaModelo(models.Model):
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.marca} - {self.modelo}"

class Equipamento(models.Model):
    SITUACAO_CHOICES = [('Ativo', 'Ativo'), ('Manutenção', 'Manutenção'), ('Baixado', 'Baixado')]
    patrimonio = models.CharField(max_length=50, unique=True)
    numero_serie = models.CharField(max_length=100)
    capacidade = models.CharField(max_length=50)
    situacao = models.CharField(max_length=20, choices=SITUACAO_CHOICES, default='Ativo')
    ultima_preventiva = models.DateField()
    marca_modelo = models.ForeignKey(MarcaModelo, on_delete=models.CASCADE)
    local = models.ForeignKey(Local, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.patrimonio} - {self.marca_modelo}"

class Manutencao(models.Model):
    equipamento = models.ForeignKey(Equipamento, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.CASCADE)
    data_manutencao = models.DateField()
    nota_fiscal = models.CharField(max_length=50)
    # Alteração aqui: adicionado null e blank
    anexo_nf = models.FileField(upload_to='notas_fiscais/', null=True, blank=True)
    garantia_meses = models.IntegerField()

class ItemManutencao(models.Model):
    manutencao = models.ForeignKey(Manutencao, related_name='itens', on_delete=models.CASCADE)
    descricao = models.CharField(max_length=255)
    valor_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.IntegerField()