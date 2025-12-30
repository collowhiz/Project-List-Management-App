import pdfkit

# Set the path to wkhtmltopdf
config = pdfkit.configuration(wkhtmltopdf=r"C:\Users\Collins PC\AppData\Roaming\Python\Python312\site-packages\pdfkit\configuration.py")

# Convert webpage to PDF
pdfkit.from_url("https://www.google.com", "output.pdf", configuration=config)
