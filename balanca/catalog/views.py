from django.shortcuts import render
from catalog.models import Pesagens
from django.shortcuts import redirect

from django.shortcuts import get_object_or_404

# Create your views here.

def index(request):
    return redirect('/admin/')

def pdf_pesagem_admin(request, id):
    pesagem = get_object_or_404(Pesagens, id=id)
    return pesagem.gerar_pdf()