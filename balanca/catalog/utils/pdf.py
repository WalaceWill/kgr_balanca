from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from django.http import HttpResponse

def gerar_pdf(pesagem):
    def formatar_numero(valor):
        if valor is None:
            return "0"
        return f"{valor:,}".replace(",", ".")  # separador de milhar com ponto

    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    largura, altura = A4

    c.setDash(1, 2)
    c.line(largura, altura / 2, 0, altura / 2)
    c.setDash()

    for i in range(2):
        altura = altura / (1 + (i * 1))
        c.rect(20, altura - 310, 555, 290)
        c.rect(25, altura - 180, 545, 30)
        c.rect(25, altura - 305, 545, 120)

        c.drawImage("imagem/kgr.png", 25, altura - 110, 150, 80)

        cabeçalho = [
            "KGR GESTAO DE RESIDUOS LTDA",
            "CNPJ:13.376.093/0001-03 Inscrição Estadual:15.331.229-7",
            "PA 160, KM 13,5 Nº S/N, Zona de Expansão Urbana",
            "Parauapebas/PA CEP: 68515-000",
            "Fone: (94) 99205-5259  E-mail: atendimento@kgrambiental.com.br"
        ]
        for j, linha in enumerate(cabeçalho):
            c.setFont("Helvetica", 11)
            c.drawString(200, altura - (j * 15) - 35, linha)

        c.setFont("Helvetica-Bold", 11)
        c.drawString(35, altura - 135, f"TICKET DE PESAGEM   #{pesagem.id}")

        c.setFont("Helvetica-Bold", 7)
        c.drawString(30, altura - 160, 'Data')
        c.drawString(105, altura - 160, 'Ordem de Serviço')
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
        c.drawString(30, altura - 285, 'Observação')
        c.drawString(375, altura - 285, 'Resíduo / Material')
        c.drawString(515, altura - 285, 'Peso Líquido')

        c.setFont("Helvetica", 10)
        c.drawString(35, altura - 173, pesagem.data.strftime('%d/%m/%Y'))
        c.drawString(110, altura - 173, f"#{pesagem.os or ''}")
        c.drawString(193, altura - 173, str(pesagem.cliente or ""))

        if pesagem.motorista:
            c.drawString(35, altura - 210, pesagem.motorista.nome)

        if pesagem.pb is not None:
            c.drawRightString(560, altura - 210, f"{formatar_numero(pesagem.pb)} kg")

        if pesagem.placa:
            c.drawString(35, altura - 240, pesagem.placa.placa_formatada())
            c.drawString(240, altura - 240, str(pesagem.placa.tipo))

        if pesagem.tara is not None:
            c.drawRightString(560, altura - 240, f"- {formatar_numero(pesagem.tara)} kg")
        else:
            c.drawRightString(560, altura - 240, "- 0 kg")

        c.drawString(35, altura - 270, str(pesagem.responsável or ""))

        if pesagem.desconto is not None:
            c.drawRightString(560, altura - 270, f"- {formatar_numero(pesagem.desconto)} kg")

        c.drawString(35, altura - 300, str(pesagem.adição or ""))
        c.drawString(380, altura - 300, str(pesagem.resíduo or ""))

        if pesagem.pl():
            c.drawRightString(560, altura - 300, f"{formatar_numero(pesagem.pl())} kg")

        # Linhas divisórias
        c.line(100, altura - 152, 100, altura - 178)
        c.line(180, altura - 152, 180, altura - 178)
        c.line(27, altura - 215, 210, altura - 215)
        c.line(230, altura - 215, 350, altura - 215)
        c.line(500, altura - 215, 567, altura - 215)
        c.line(27, altura - 245, 210, altura - 245)
        c.line(230, altura - 245, 350, altura - 245)
        c.line(500, altura - 245, 567, altura - 245)
        c.line(27, altura - 275, 210, altura - 275)
        c.line(230, altura - 275, 350, altura - 275)
        c.line(365, altura - 275, 567, altura - 275)

    def formato_cliente_arquivo():
        return str(pesagem.cliente).replace(" ", "_")

    def formato_resisuo_arquivo():
        return str(pesagem.resíduo).replace(" ", "_")

    def formato_adição_arquivo():
        return (pesagem.adição or "").replace(" ", "_")

    nomeArquivoTitulo = (
        f"{pesagem.data.strftime('%Y-%m-%d')}-Pesagem-"
        f"{formato_cliente_arquivo()}-"
        f"{formato_resisuo_arquivo()}({pesagem.pl()}kg)-"
        f"({formato_adição_arquivo()})"
    ).replace("-()", "").replace("_-_", "_")

    c.setTitle(nomeArquivoTitulo)
    c.showPage()
    c.save()
    buffer.seek(0)

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename={nomeArquivoTitulo}.pdf'
    return response
