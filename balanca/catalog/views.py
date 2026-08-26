from catalog.models import Pesagens
from django.shortcuts import redirect

from django.shortcuts import get_object_or_404
from catalog.utils.pdf import gerar_pdf

# Create your views here.

def index(request):
    return redirect('/admin/')

def pdf_pesagem_admin(request, id):
    pesagem = get_object_or_404(Pesagens, id=id)
    return gerar_pdf(pesagem)