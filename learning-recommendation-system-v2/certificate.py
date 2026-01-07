from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_certificate(user):
    file = f"{user}_certificate.pdf"
    c = canvas.Canvas(file, pagesize=A4)

    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(300, 700, "Certificate of Completion")

    c.setFont("Helvetica", 18)
    c.drawCentredString(300, 600, f"This certifies that {user}")
    c.drawCentredString(300, 560, "has completed the learning path")

    c.save()
    return file
