
from reportlab.pdfgen import canvas

def create_resume(name, email, phone, education, skills, project):

    pdf = canvas.Canvas("My_Resume.pdf")

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(100, 800, name)

    pdf.setFont("Helvetica", 12)
    pdf.drawString(100, 760, "Email: " + email)
    pdf.drawString(100, 740, "Phone: " + phone)

    pdf.drawString(100, 700, "Education: " + education)
    pdf.drawString(100, 660, "Skills: " + skills)
    pdf.drawString(100, 620, "Project: " + project)

    pdf.save()

    print("Resume PDF created!")
