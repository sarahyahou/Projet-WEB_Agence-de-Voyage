from flask import Flask, request, jsonify
from flask_cors import CORS
from mistralai.client import Mistral
import json
import os

app = Flask(__name__)
CORS(app) # Permet à ton HTML de communiquer avec Python en local

# Mets ta NOUVELLE clé ici (idéalement via os.environ.get("MISTRAL_API_KEY"))
api_key = "TA_NOUVELLE_CLE_SECRETE"
client = Mistral(api_key=api_key)

@app.route('/api/generer-voyage', methods=['POST'])
def generer_voyage():
    # 1. On récupère le prompt envoyé par ton site web
    data = request.json
    user_prompt = data.get('prompt', '')

    # 2. On "force" Mistral à répondre en JSON strict
    system_prompt = """Tu es un agent de voyage expert.
    Le client va te donner une envie de voyage. Tu dois répondre UNIQUEMENT avec un objet JSON valide contenant ces clés exactes :
    "title" (lieu), "price" (prix estimé avec devise), "type" (thème du voyage), "days" (nombre de jours), "nights" (nombre de nuits), "date" (une date suggérée).
    Exemple : {"title": "Tizi Ouzou", "price": "300€", "type": "relaxation", "days": 8, "nights": 7, "date": "09.04.2026"}"""

    print("🚀 Envoi à Mistral...")
    
    response = client.chat.complete(
        model="mistral-large-latest",
        response_format={"type": "json_object"}, # Dispo sur les modèles récents pour forcer le JSON
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    # 3. On renvoie le JSON au site web
    reponse_mistral = response.choices[0].message.content
    try:
        # On s'assure que c'est bien du JSON
        donnees_json = json.loads(reponse_mistral)
        return jsonify(donnees_json)
    except Exception as e:
        return jsonify({"error": "L'IA n'a pas renvoyé un JSON valide"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)