from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
# Permite que qualquer site faça requisições para este servidor (evita o erro CORS)
CORS(app) 

# Sua chave e a URL da Wonca
API_KEY = "sK92v-2a6Wmi3syDAbHVhmH_tg91nY2cT_pCQ6_8H9I"
API_URL = "https://api-labs.wonca.com.br/wonca.labs.v1.LabsService/Track"

@app.route('/rastrear', methods=['POST'])
def rastrear():
    dados_recebidos = request.json
    codigo = dados_recebidos.get('code')

    if not codigo:
        return jsonify({"error": "Código de rastreio não fornecido"}), 400

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Apikey {API_KEY}"
    }
    
    payload = {"code": codigo}

    try:
        # Faz a consulta real na API da Wonca
        resposta_wonca = requests.post(API_URL, json=payload, headers=headers)
        return jsonify(resposta_wonca.json()), resposta_wonca.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Roda o servidor na porta que o Render definir
    import os
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)