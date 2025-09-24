from flask import Flask, render_template_string, request, send_file
from fpdf import FPDF
import os

app = Flask(__name__)

# HTML sencillo
HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Generador de Facturas</title>
</head>
<body>
  <h2>Crear Factura en PDF</h2>
  <form method="POST" action="/crear">
    Cliente: <input type="text" name="cliente"><br><br>
    Producto: <input type="text" name="producto"><br><br>
    Precio: <input type="number" name="precio" step="0.01"><br><br>
    <button type="submit">Generar PDF</button>
  </form>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/crear", methods=["POST"])
def crear():
    cliente = request.form["cliente"]
    producto = request.form["producto"]
    precio = request.form["precio"]

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="Factura", ln=1, align="C")
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Cliente: {cliente}", ln=2)
    pdf.cell(200, 10, txt=f"Producto: {producto}", ln=3)
    pdf.cell(200, 10, txt=f"Precio: S/ {precio}", ln=4)

    filename = f"factura_{cliente}.pdf"
    pdf.output(filename)

    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
