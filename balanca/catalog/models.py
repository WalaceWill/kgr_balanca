from django.db import models

#pdf gerador
from django.utils.html import format_html
#---

from django.urls import reverse
from django.utils import formats

# Create your models here.

class Cargas(models.Model):
    movimentação = models.ForeignKey('Movimentaes', models.DO_NOTHING)
    resíduo = models.ForeignKey('Resduos', models.DO_NOTHING, db_column='resíduo', to_field='nome', blank=True, null=True)
    equipamento = models.ForeignKey('TiposEquipamentos', models.DO_NOTHING, db_column='equipamento', to_field='nome', blank=True, null=True)
    quantidade = models.IntegerField(default=0)

    UNIDADE_MED = (
        ('kg', 'Quilo(s)'),
        ('un', 'Unidade(s)')
    )

    unidade = models.CharField(max_length=2, choices=UNIDADE_MED, default='kg')
    pesagem = models.OneToOneField('Pesagens', models.DO_NOTHING, blank=True, null=True, related_name='carga')
    destino = models.ForeignKey('Empresas', models.DO_NOTHING, db_column='destino', to_field='nome_fantasia')

    def __str__(self):
        return f'#{self.id} - {self.quantidade} {self.unidade}'
    
    def get_absolute_url(self):
        return reverse('cargas-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'cargas'
        ordering = ['-id']
        verbose_name = 'Carga'
        verbose_name_plural = 'Cargas'


class ClassesResduos(models.Model):
    classe = models.CharField(unique=True, max_length=31)
    descrição = models.CharField(unique=True, max_length=255)

    def __str__(self):
        return f'Classe {self.classe}'
    
    def get_absolute_url(self):
        return reverse('classe-residuo-detalhe', args=[str(self.id)])
    
    class Meta:
        managed = False
        db_table = 'classes_resíduos'
        ordering = ['classe']
        verbose_name = 'Classe de Resíduo'
        verbose_name_plural = 'Classes de Resíduos'


class Empresas(models.Model):
    cnpj = models.CharField(max_length=14)
    razão_social = models.CharField(max_length=127)
    nome_fantasia = models.CharField(unique=True, max_length=127)

    def __str__(self):
        return self.nome_fantasia
    
    def get_absolute_url(self):
        return reverse('empresa-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'empresas'
        ordering = ['nome_fantasia']
        verbose_name = 'Empresa'
        verbose_name_plural = 'Empresas'


class Motoristas(models.Model):
    nome = models.CharField(unique=True, max_length=63, blank=True, null=True)
    abreviação = models.CharField(unique=True, max_length=31, blank=True, null=True)
    empresa = models.CharField(max_length=127, blank=True, null=True)
    ativo = models.BooleanField()

    def __str__(self):
        return self.abreviação
    
    def get_absolute_url(self):
        return reverse('motorista-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'motoristas'
        ordering = ['nome']
        verbose_name = 'Motorista'
        verbose_name_plural = 'Motoristas'


class Movimentaes(models.Model):
    data = models.DateField()
    origem = models.ForeignKey(Empresas, models.DO_NOTHING, db_column='origem', to_field='nome_fantasia')
    transporte = models.ForeignKey(Empresas, models.DO_NOTHING, db_column='transporte', to_field='nome_fantasia', default='KGR - Base Matriz', related_name='movimentaes_transporte_set')
    placa = models.ForeignKey('Veculos', models.DO_NOTHING, db_column='placa', to_field='placa', blank=True, null=True)
    motorista = models.ForeignKey(Motoristas, models.DO_NOTHING, db_column='motorista', to_field='abreviação', blank=True, null=True)

    def __str__(self):
        return f'{self.id} ({self.origem})'
    
    def get_absolute_url(self):
        return reverse('movimentacao-detalhe', args=[str(self.id)]) 

    class Meta:
        managed = False
        db_table = 'movimentações'
        ordering = ['-data', 'origem', 'transporte']
        verbose_name = 'Movimetação'
        verbose_name_plural = 'Movimentações'


class Pesagens(models.Model):
    data = models.DateField()
    cliente = models.ForeignKey(Empresas, models.DO_NOTHING, db_column='cliente', to_field='nome_fantasia')
    motorista = models.ForeignKey(Motoristas, models.DO_NOTHING, db_column='motorista', to_field='abreviação', blank=True, null=True, limit_choices_to={'ativo': True})
    placa = models.ForeignKey('Veculos', models.DO_NOTHING, db_column='placa', to_field='placa', blank=True, null=True)
    responsável = models.CharField(max_length=50, blank=True, null=True)
    resíduo = models.ForeignKey('Resduos', models.DO_NOTHING, db_column='resíduo', to_field='nome', blank=True, null=True)
    pb = models.IntegerField(blank=True, null=True)
    tara = models.IntegerField(blank=True, null=True)
    mtr = models.CharField(max_length=12, blank=True, null=True)
    os = models.SmallIntegerField(blank=True, null=True)
    entrada = models.BooleanField()
    adição = models.CharField(max_length=63, blank=True, null=True)
    desconto = models.IntegerField(blank=True, null=True)
    
    def get_absolute_url(self):
        return reverse('pesagem-detalhe', args=[str(self.id)])

    def pl(self):
        if self.tara and self.pb:
            pl = self.pb - self.tara
            if self.desconto:
                pl = pl - self.desconto
            return pl
        return self.pb
    
    def data_(self):
        return formats.date_format(self.data, 'Y/m/d')

    def __str__(self):
        return f'{self.id} - ({self.data})-({self.cliente})-({self.resíduo})-({self.pl()})'
         
    def botao_pdf(self):
        url = reverse('pdf_pesagem_admin', args=[self.id])
        return format_html(f'<a class="button" href="{url}" target="_blank">📄</a>')
    botao_pdf.short_description = "Ticket"

    class Meta:
        managed = False
        db_table = 'pesagens'
        ordering = ['-data', '-id']
        verbose_name = 'Pesagem'
        verbose_name_plural = 'Pesagens'


class Resduos(models.Model):
    nome = models.CharField(unique=True, max_length=63)
    classe = models.ForeignKey(ClassesResduos, models.DO_NOTHING, db_column='classe', to_field='classe', blank=True, null=True)

    ESTADO_FIS = (
        ('Sólido', 'Sólido'),
        ('Sólido', 'Líquido'),
    )
    estado_físico = models.CharField(max_length=31, choices=ESTADO_FIS, default='Sólido', blank=True, null=True)
    descrição = models.CharField(unique=True, max_length=255, blank=True, null=True)

    def __str__(self):
        return self.nome
    
    def get_absolute_url(self):
        return reverse('residuo-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'resíduos'
        ordering = ['nome', 'classe']
        verbose_name = 'Resíduo'
        verbose_name_plural = 'Resíduos'

class Taras(models.Model):
    placa = models.ForeignKey('Veculos', models.DO_NOTHING, db_column='placa', to_field='placa')
    peso = models.IntegerField()
    equipamentos = models.CharField(max_length=127)
    data = models.DateField()

    def __str__(self):
        return f'{self.data} - {self.placa} - {self.peso} Kg'
    
    def get_absolute_url(self):
        return reverse('tara-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'taras'
        unique_together = (('placa', 'peso', 'equipamentos', 'data'),)
        ordering = ['-data', 'placa', 'equipamentos']
        verbose_name = 'Tara'
        verbose_name_plural = 'Taras'

class TiposEquipamentos(models.Model):
    nome = models.CharField(unique=True, max_length=63)

    def __str__(self):
        return self.nome
    
    def get_absolute_url(self):
        return reverse('tipo-equipamento-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'tipos_equipamentos'
        ordering = ['nome']
        verbose_name = 'Tipo de Equipamento'
        verbose_name_plural = 'Tipos de Equipamentos'

class TiposVeculos(models.Model):
    nome = models.CharField(unique=True, max_length=63)

    def __str__(self):
        return self.nome
    
    def get_absolute_url(self):
        return reverse('tipo-veiculo-detalhe', args=[str(self.id)])

    class Meta:
        managed = False
        db_table = 'tipos_veículos'
        ordering = ['nome']
        verbose_name = 'Típo de Veículo'
        verbose_name_plural = 'Típos de Veículos'

class Veculos(models.Model):
    placa = models.CharField(unique=True, max_length=7)
    tipo = models.ForeignKey(TiposVeculos, models.DO_NOTHING, db_column='tipo', to_field='nome')
    tara = models.IntegerField(blank=True, null=True, db_comment='Última tara pesada, sem quipamentos ou algo que possa adcionar peso ao veículo')
    tag = models.CharField(max_length=15, blank=True, null=True)
    dono = models.CharField(max_length=127, blank=True, null=True)

    def __str__(self):
        return self.placa
    
    def get_absolute_url(self):
        return reverse('veiculo-detalhe', args=[str(self.id)])
    
    def placa_formatada(self):
        if self.placa != None and len(self.placa) == 7:
            return f"{self.placa[:3]}-{self.placa[3:]}" 

    class Meta:
        managed = False
        db_table = 'veículos'
        ordering = ['placa', 'dono', 'tipo']
        verbose_name = 'Veículo'
        verbose_name_plural = 'Veículos'