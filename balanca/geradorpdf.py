from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from catalog.models import Pesagens

pesagem = Pesagens.objects.filter(id=100).first()
cliente_nome = pesagem.cliente if pesagem else "Cliente não encontrado "

def gerar_pdf():
    c = canvas.Canvas("exemplo.pdf", pagesize=A4)
    c.drawString(50, 50, f"{cliente_nome}")

    c.showPage()
    c.save()

gerar_pdf()