from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permite peticiones desde cualquier origen

@app.route('/health', methods=['GET'])
def health():
    return "OK", 200

@app.route('/api/documentos', methods=['GET'])
def obtener_documentos():
    documentos = [
        {"nombre": "Informe anual", "tipo": "PDF", "fecha": "2026-11-01"},
        {"nombre": "Acta de reunión", "tipo": "DOCX", "fecha": "2026-11-15"},
        {"nombre": "Presupuesto", "tipo": "XLSX", "fecha": "2026-12-01"}
    ]
    return jsonify({"documentos": documentos})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
