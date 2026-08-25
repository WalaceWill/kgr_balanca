from django.contrib import admin
from rangefilter.filters import DateRangeFilter

# Register your models here.
from django.urls import reverse 
from django import forms
from django.db.models import Q
from .models import (Cargas, ClassesResduos, Empresas, Motoristas, Movimentaes, Pesagens, Resduos, Taras, TiposEquipamentos, Veculos, TiposVeculos)

#gerador pdf
from django.utils.html import format_html

#class CargaAdmin(admin.ModelAdmin):
#    list_display = ('id', 'movimentação', 'resíduo', 'equipamento', 'quantidade', 'unidade')
#admin.site.register(Carga, CargaAdmin)

class ClassesResduosAdmin(admin.ModelAdmin):
    list_display = ('id', 'classe', 'descrição')
admin.site.register(ClassesResduos, ClassesResduosAdmin)

class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cnpj', 'nome_fantasia', 'razão_social')
    search_fields = ['cnpj', 'nome_fantasia', 'razão_social']
    fields = [('cnpj', 'razão_social'), 'nome_fantasia']
admin.site.register(Empresas, EmpresaAdmin)

class MotoristaAdmin(admin.ModelAdmin):
    list_display = ('id', 'ativo', 'nome', 'abreviação', 'empresa')
    search_fields = ['nome']
    fields = [('nome', 'abreviação'), 'empresa', 'ativo']
admin.site.register(Motoristas, MotoristaAdmin)

class CargaInlineForm(forms.ModelForm):
    class Meta:
        model = Cargas
        fields = '__all__'
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        usadas = Cargas.objects.exclude(pk=self.instance.pk).values_list('pesagem_id', flat=True)
        if self.instance and self.instance.pk and self.instance.pesagem:
            self.fields['pesagem'].queryset = Pesagens.objects.filter(
                ~Q(id__in=usadas) | Q(id=self.instance.pesagem.id)
            ).distinct()
        else:
            self.fields['pesagem'].queryset = Pesagens.objects.exclude(id__in=usadas)
        
class CargaInline(admin.StackedInline):
    fields = ['pesagem', ('resíduo', 'equipamento'), ( 'quantidade', 'unidade'), 'destino']
    model = Cargas
    form = CargaInlineForm
    extra = 0

class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'data', 'origem', 'transporte', 'motorista', 'placa')
    list_filter = ['data']
    fields = ('data', 'origem', 'transporte', 'motorista', 'placa')
    inlines = [CargaInline]
admin.site.register(Movimentaes, MovimentacaoAdmin)

class PesagensAdmin(admin.ModelAdmin):
    list_display = ('id', 'botao_pdf', 'data_', 'cliente', 'motorista', 'placa', 'resíduo', 'pb', 'tara', 'desconto', 'pl', 'entrada', 'adição', 'os')
    list_filter = [('data', DateRangeFilter), 'entrada']
    search_fields = ['data', 'cliente__nome_fantasia', 'resíduo__nome', 'motorista__nome', 'adição', 'placa__placa']
    fields = [('data', 'cliente'), ('motorista', 'placa'), ('resíduo'), ('pb', 'tara', 'desconto', 'pl'), ('responsável', 'os', 'mtr'), ('entrada', 'adição')]
    readonly_fields =('pl',)

    class Media:
        js = ('js/calculo_pl.js',)
admin.site.register(Pesagens, PesagensAdmin)

class ResiduoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'classe', 'descrição')
admin.site.register(Resduos, ResiduoAdmin)

class TaraAdmin(admin.ModelAdmin):
    list_display = ('id', 'data', 'placa', 'peso', 'equipamentos')
    list_filter = ['placa']
    fields = ['data', 'peso', ('placa', 'equipamentos')]
admin.site.register(Taras, TaraAdmin)

class TipoEquipamentoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
admin.site.register(TiposEquipamentos, TipoEquipamentoAdmin)

class VeiculoAdmin(admin.ModelAdmin):
    list_display = ('id', 'placa', 'tag', 'tipo', 'tara', 'dono')
    search_fields = ['placa']
    fields = [('placa', 'tag'), 'tipo', 'tara', 'dono']
admin.site.register(Veculos, VeiculoAdmin)

class TipoVeiculoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
admin.site.register(TiposVeculos, TipoVeiculoAdmin)