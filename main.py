
from reportlab.pdfgen import canvas

# Taking resume details from the user
name = input("Enter your name: ")
email = input("Enter your email: ")
phone = input("Enter your phone number: ")
education = input("Enter your education: ")
skills = input("Enter your skills: ")
project = input("Enter your project: ")

# Creating a PDF file
pdf = canvas.Canvas("My_Resume.pdf")

# Writing details in the PDF
pdf.setFont("Helvetica-Bold", 20)
pdf.drawString(100, 800, name)

pdf.setFont("Helvetica", 12)
pdf.drawString(100, 760, "Email: " + email)
pdf.drawString(100, 740, "Phone: " + phone)

pdf.drawString(100, 700, "EDUCATION")
pdf.drawString(100, 680, education)

pdf.drawString(100, 640, "SKILLS")
pdf.drawString(100, 620, skills)

pdf.drawString(100, 580, "PROJECT")
pdf.drawString(100, 560, project)

# Saving the PDF
pdf.save()

print("Resume PDF generated successfully!")