# Classificador de Vinhos API

Este projeto consiste na API RESTful do sistema **Classificador Inteligente de Vinhos**, desenvolvida como MVP da disciplina de **Qualidade de Software, Segurança e Sistemas Inteligentes**.

O objetivo desta API é disponibilizar o modelo de *Machine Learning* previamente treinado e serializado (`modelo_vinho.pkl`) para classificar a qualidade de vinhos tintos (binária: **Boa Qualidade** vs. **Baixa/Média Qualidade**) a partir de 11 atributos físico-químicos, integrando-se com o frontend web e oferecendo documentação interativa via Swagger.

---

## 🛠️ Tecnologias e Requisitos (`requirements.txt`)

Certifique-se de ter o **Python 3.9+** instalado na sua máquina.

O arquivo `requirements.txt` do projeto deve conter as seguintes dependências principais:

```text
Flask
flask-cors
flasgger
joblib
numpy
pandas
scikit-learn
pytest
```

- **Flask**: Framework web leve para construção das rotas da API.
- **flask-cors**: Gerenciamento das permissões de requisição de origens cruzadas (CORS) para comunicação com o frontend.
- **flasgger**: Geração automática da documentação interativa OpenAPI/Swagger (`/apidocs/`).
- **scikit-learn / joblib**: Carregamento e execução do `Pipeline` de *Machine Learning* (`StandardScaler` + classificador).
- **pandas / numpy**: Estruturação e manipulação dos atributos físico-químicos enviados na requisição.
- **pytest**: Execução dos testes automatizados de validação do desempenho do modelo.

---

## 🚀 Rotas Disponíveis

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `POST` | `/predict` | Recebe um JSON com os 11 parâmetros físico-químicos do vinho e retorna a classe prevista (`0` ou `1`) e o texto descritivo da qualidade. |
| `GET` | `/apidocs/` | Interface interativa do Swagger (Flasgger) para documentação e testes manuais da API. |

---

## ⚙️ Como Executar

Para executar a API na sua máquina local, siga os passos descritos abaixo.

### 1. Clonar o repositório
Acesse o diretório onde deseja armazenar o projeto e clone o repositório via terminal:
```bash
git clone <URL_DO_REPOSITORIO>
cd <NOME_DA_PASTA_DO_PROJETO>
```

### 2. Criar e ativar o ambiente virtual
É fortemente indicado o uso de ambientes virtuais do tipo `venv` para isolar as dependências:

- **Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\activate
  ```

### 3. Instalar as dependências
Com o ambiente virtual ativado `(.venv)`, execute o comando abaixo para instalar todas as bibliotecas necessárias:
```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação
Com as dependências instaladas, certifique-se de que o arquivo `modelo_vinho.pkl` esteja na mesma pasta do `app.py` e inicie o servidor executando:
```bash
python app.py
```

*(Alternativamente, você pode iniciar via CLI do Flask: `flask run --host 0.0.0.0 --port 5000`).*

### 5. Executar os testes automatizados (`PyTest`)
Para validar se o modelo serializado atende aos critérios mínimos (*thresholds*) de desempenho antes da implantação, execute:
```bash
pytest -v
```

---

## 📖 Documentação Interativa (Swagger)

Após iniciar o servidor, abra o seu navegador e acesse a URL abaixo para visualizar e testar o endpoint `/predict` através da interface interativa do Swagger:

👉 **[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)**