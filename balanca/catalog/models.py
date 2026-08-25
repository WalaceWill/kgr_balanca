from django.db import models

#pdf gerador
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from django.http import HttpResponse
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

    def gerar_pdf(self):
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        largura, altura = A4

        c.setDash(1,2)
        c.line(largura, altura/2, 0, altura/2)
        c.setDash()

        for i in range(2):
            altura = altura/(1+(i*1))
            c.rect(20, altura - 310, 555, 290) #retângulo externo que delimita todo conteúdo
            c.rect(25, altura - 180, 545, 30) #retângulo interno delimita campos de data, ordem de serviço e cliente
            c.rect(25, altura - 305, 545, 120) #retângulo interno que delimita campos como os de pesos e outros

            c.drawImage("imagem/kgr.png", 25, altura - 110, 150, 80)

            cabeçalho=[
                "KGR GESTAO DE RESIDUOS LTDA",
                "CNPJ:13.376.093/0001-03 Inscrição Estadual:15.331.229-7",
                "PA 160, KM 13,5 Nº S/N, Zona de Expansão Urbana",
                "Parauapebas/PA CEP: 68515-000",
                "Fone: (94) 99205-5259  E-mail: atendimento@kgrambiental.com.br"
            ]
            for i in range(len(cabeçalho)):
                c.setFont("Helvetica", 11)
                c.drawString(200, altura - (i * 15) - 35, cabeçalho[i])
            
            c.setFont("Helvetica-Bold", 11)
            c.drawString(35, altura -135, f"TICKET DE PESAGEM   #{self.id}")
            c.setFont("Helvetica-Bold", 7)
            c.drawString(30, altura - 160, 'Data')
            c.drawString(105, altura - 160, 'Ordem de Seviço')
            c.drawString(188, altura - 160, 'Cliente')
            c.drawString(30, altura - 195, 'Motorista')
            c.drawString(235, altura - 195, 'Assinatura do Motorista')
            c.drawString(515, altura - 195, 'Peso Bruto')
            c.drawString(30, altura - 225, 'Placa do Veículo')
            c.drawString(235, altura - 225, 'Tipo do Veículo')
            c.drawString(515, altura - 225, 'Tara')
            c.drawString(30, altura - 255, 'Responsável pela Pesagem')
            c.drawString(235, altura - 255, 'Assinatura do Responsável')
            c.drawString(515, altura - 255, 'Desconto')
            c.drawString(30, altura - 285, 'Observação' )
            c.drawString(375, altura - 285, 'Resíduo / Material')
            c.drawString(515, altura - 285, 'Peso Líquido')



            c.setFont("Helvetica", 10)
            c.drawString(35, altura - 173, f'{self.data.strftime('%d/%m/%Y')}')
            c.drawString(110, altura - 173, f'#{self.os}'.replace("None",""))
            c.drawString(193, altura - 173, f'{self.cliente}')

            if self.motorista is not None:
                c.drawString(35, altura - 210, f'{self.motorista.nome}')

            if self.pb is not None:
                c.drawRightString(560, altura - 210, f'{self.pb: ,} kg'.replace(",","."))

            if self.placa is not None:
                c.drawString(35, altura - 240, f'{self.placa.placa_formatada()}')
                c.drawString(240, altura - 240, f'{self.placa.tipo}')

            if self.tara is not None:
                c.drawRightString(560, altura - 240, f'- {self.tara: ,} kg'.replace(",","."))
            else:
                c.drawRightString(560, altura - 240, f'- {self.tara} kg'.replace("None","0"))

            c.drawString(35, altura - 270, f'{self.responsável}'.replace("None",""))

            if self.desconto is not None:
                c.drawRightString(560, altura - 270, f'- {self.desconto} kg'.replace("None",""))

            c.drawString(35, altura - 300, f'{self.adição}'.replace("None", ""))

            c.drawString(380, altura - 300, f'{self.resíduo}'.replace("None",""))

            if self.pl() is not None:
                c.drawRightString(560, altura - 300, f'{self.pl(): ,} kg'.replace(",","."))


            c.line( #linha entre campos de data e orden de serviço
                100, altura - 152,
                100, altura - 178
            )
            c.line( #linha entre campos de ordem de serviço e cliente
                180, altura - 152,
                180, altura - 178
            )

            c.line( #linha abaixo do campo de motorista
                27, altura - 215,
                210, altura - 215
            )
            c.line( #linha abixo do campo de assinatura
                230, altura - 215,
                350, altura - 215
            )
            c.line( #linha abaixo do campo de peso bruto
                500, altura - 215,
                567, altura - 215
            )
            c.line( #linha abaixo do campo de placa do veículo
                27, altura - 245,
                210, altura - 245
            )
            c.line( #linha abaixo do campo de tipo do veículo
                230, altura - 245,
                350, altura - 245
            )
            c.line( #linha abaixo do campo de tara
                500 , altura - 245,
                567, altura - 245
            )
            c.line( #linha abaixo do campo de observação
                27, altura - 275,
                210, altura - 275
            )
            c.line( #linha abaixo do campo de assinatura do balanceiro
                230, altura - 275,
                350, altura - 275
            )
            c.line( #linha abaixo do campo de desconto
                365 , altura - 275,
                567, altura - 275
            )

        def formato_cliente_arquivo():
            return f'{self.cliente}'.replace(" ","-").replace("---","_").replace("-","_")
        def formato_resisuo_arquivo():
            return f'{self.resíduo}'.replace(" ", "_")
        def formato_adição_arquivo():
            return f'{self.adição}'.replace(' ', '_')
        
        nomeArquivoTitulo = f"{self.data}-Pesagem-{formato_cliente_arquivo()}-{formato_resisuo_arquivo()}({self.pl()}kg)-({formato_adição_arquivo()})".replace("-(None)","")
        
        c.setTitle(nomeArquivoTitulo)
        c.save()
        c.showPage()
        buffer.seek(0)

        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename={nomeArquivoTitulo}.pdf'
        return response
    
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