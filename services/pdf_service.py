from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm


def gerar_pdf_recibo(nome, placa, tipo_vistoria, valor, data, caminho):
    c = canvas.Canvas(caminho, pagesize=A4)
    largura, altura = A4

    # ----- TÍTULO -----
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(largura / 2, altura - 3 * cm, "RECIBO DE SERVIÇO")

    # ----- LINHA SEPARADORA -----
    c.line(2 * cm, altura - 3.3 * cm, largura - 2 * cm, altura - 3.3 * cm)

    # ----- TEXTO PRINCIPAL -----
    c.setFont("Helvetica", 12)

    texto = c.beginText(2.5 * cm, altura - 5 * cm)
    texto.setLeading(18)

    texto.textLine(f"Recebemos de: {nome}")
    texto.textLine(f"Valor: R$ {valor:.2f}")
    texto.textLine("")
    texto.textLine(
        f"Referente ao serviço de vistoria veicular do tipo {tipo_vistoria},"
    )
    texto.textLine(f"realizado na data de {data}.")
    texto.textLine("")
    texto.textLine(f"Placa do veículo: {placa}")

    c.drawText(texto)

    # ----- ASSINATURA -----
    c.line(6 * cm, 4 * cm, 14 * cm, 4 * cm)
    c.setFont("Helvetica", 10)
    c.drawCentredString(largura / 2, 3.5 * cm, "Assinatura do Responsável")

    c.save()
