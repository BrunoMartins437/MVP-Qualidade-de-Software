import os
import pandas as pd
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from flasgger import Swagger

# Inicialização do aplicativo Flask
app = Flask(__name__)
CORS(app)  # Habilita CORS para permitir requisições de diferentes origens

# Configuração do Flasgger (Swagger UI)
app.config['SWAGGER'] = {
    'title': 'API de Classificação de Qualidade de Vinhos',
    'uiversion': 3
}
swagger = Swagger(app)

# Carregamento embarcado do pipeline treinado (scaler + modelo)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CAMINHO_MODELO = os.path.join(BASE_DIR, 'modelo_vinho.pkl')
modelo = joblib.load(CAMINHO_MODELO)

CAMPOS_JSON = [
    'fixed_acidity', 'volatile_acidity', 'citric_acid', 'residual_sugar',
    'chlorides', 'free_sulfur_dioxide', 'total_sulfur_dioxide', 'density',
    'pH', 'sulphates', 'alcohol'
]

COLUNAS_MODELO = [
    'fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar',
    'chlorides', 'free sulfur dioxide', 'total sulfur dioxide', 'density',
    'pH', 'sulphates', 'alcohol'
]


@app.route('/')
def home():
    return jsonify({"mensagem": "API do MVP de Machine Learning rodando com Flask e Flasgger!"})


@app.route('/predict', methods=['POST'])
def predict():
    """
    Endpoint para predição da qualidade do vinho
    ---
    tags:
      - Predição de Machine Learning
    parameters:
      - name: body
        in: body
        required: true
        description: JSON contendo as 11 características físico-químicas do vinho
        schema:
          type: object
          required:
            - fixed_acidity
            - volatile_acidity
            - citric_acid
            - residual_sugar
            - chlorides
            - free_sulfur_dioxide
            - total_sulfur_dioxide
            - density
            - pH
            - sulphates
            - alcohol
          properties:
            fixed_acidity:
              type: number
              example: 7.4
            volatile_acidity:
              type: number
              example: 0.70
            citric_acid:
              type: number
              example: 0.00
            residual_sugar:
              type: number
              example: 1.9
            chlorides:
              type: number
              example: 0.076
            free_sulfur_dioxide:
              type: number
              example: 11.0
            total_sulfur_dioxide:
              type: number
              example: 34.0
            density:
              type: number
              example: 0.9978
            pH:
              type: number
              example: 3.51
            sulphates:
              type: number
              example: 0.56
            alcohol:
              type: number
              example: 9.4
    responses:
      200:
        description: Resultado da predição com sucesso
        schema:
          type: object
          properties:
            predicao:
              type: integer
              example: 0
            resultado_texto:
              type: string
              example: "Vinho de Qualidade Regular/Baixa"
      400:
        description: Requisição inválida ou campos faltando
    """
    try:
        dados = request.get_json(silent=True)
        if not isinstance(dados, dict):
            return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

        faltando = [campo for campo in CAMPOS_JSON if campo not in dados]
        if faltando:
            return jsonify({"erro": f"Campos obrigatórios ausentes: {', '.join(faltando)}"}), 400

        features = [float(dados[campo]) for campo in CAMPOS_JSON]
        df_entrada = pd.DataFrame([features], columns=COLUNAS_MODELO)

        pred = modelo.predict(df_entrada)
        resultado_int = int(pred[0])

        texto = (
            "Vinho de Boa Qualidade 🍷✨"
            if resultado_int == 1
            else "Vinho de Qualidade Regular/Baixa 📉"
        )

        return jsonify({
            "predicao": resultado_int,
            "resultado_texto": texto
        }), 200

    except (ValueError, TypeError) as e:
        return jsonify({"erro": f"Valor numérico inválido nos campos enviados: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"erro": str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True, port=5000)