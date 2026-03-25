from fpdf import FPDF
from datetime import datetime

def generate_invoice(product_name, quantity, price, total):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="INVOICE", ln=True, align="C")

    pdf.set_font("Arial", size=12)

    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Date: {datetime.now()}", ln=True)

    pdf.ln(5)
    pdf.cell(200, 10, txt=f"Product: {product_name}", ln=True)
    pdf.cell(200, 10, txt=f"Quantity: {quantity}", ln=True)
    pdf.cell(200, 10, txt=f"Price per unit: ${price}", ln=True)

    pdf.ln(5)
    pdf.cell(200, 10, txt=f"TOTAL: ${total}", ln=True)

    filename = f"invoice_{datetime.now().timestamp()}.pdf"
    filepath = f"app/invoices/{filename}"

    pdf.output(filepath)

    return filepath