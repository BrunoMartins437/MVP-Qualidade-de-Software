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

# Carregamento embarcado do modelo e do scaler treinados
# (Certifique-se de salvar o scaler junto ou embutido no pipeline no Colab)
modelo = joblib.load('modelo_vinho.pkl')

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
    """
    try:
        dados = request.get_json()
        
        # Criação do DataFrame na mesma ordem esperada pelo modelo
        features = [
            dados['fixed_acidity'],
            dados['volatile_acidity'],
            dados['citric_acid'],
            dados['residual_sugar'],
            dados['chlorides'],
            dados['free_sulfur_dioxide'],
            dados['total_sulfur_dioxide'],
            dados['density'],
            dados['pH'],
            dados['sulphates'],
            dados['alcohol']
        ]
        
        colunas = [
            'fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar',
            'chlorides', 'free sulfur dioxide', 'total sulfur dioxide', 'density',
            'pH', 'sulphates', 'alcohol'
        ]
        
        df_entrada = pd.DataFrame([features], columns=colunas)
        
        # Executa a predição usando o modelo carregado
        pred = modelo.predict(df_entrada)
        resultado_int = int(pred[0])
        
        texto = "Vinho de Boa Qualidade 🍷✨" if resultado_int == 1 else "Vinho de Qualidade Regular/Baixa 📉"
        
        return jsonify({
            "predicao": resultado_int,
            "resultado_texto": texto
        })
        
    except Exception as e:
        return jsonify({"erro": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)