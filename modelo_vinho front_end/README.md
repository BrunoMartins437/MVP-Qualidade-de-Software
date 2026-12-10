# Classificador de Vinhos - Frontend SPA

Este projeto consiste na interface web (Single Page Application - SPA) da aplicação **Classificador Inteligente de Vinhos**, desenvolvida como parte do MVP da disciplina de **Qualidade de Software, Segurança e Sistemas Inteligentes**.

O objetivo do front-end é fornecer uma interface intuitiva, responsiva e moderna para a inserção dos parâmetros físico-químicos do vinho e visualização imediata da classificação de qualidade através da API RESTful de Machine Learning.

## 🚀 Funcionalidades

A aplicação opera de forma dinâmica sem recarregar a página, cobrindo o fluxo completo de inferência do modelo:

- **Formulário de Parâmetros Físico-Químicos**: Campos estruturados para entrada das 11 variáveis do vinho (`fixed_acidity`, `volatile_acidity`, `citric_acid`, `residual_sugar`, `chlorides`, `free_sulfur_dioxide`, `total_sulfur_dioxide`, `density`, `pH`, `sulphates` e `alcohol`), já preenchidos com valores iniciais de referência.
- **Classificação em Tempo Real (`POST /predict`)**: Envio assíncrono dos dados em formato JSON para o back-end Flask, que processa o `Pipeline` de Machine Learning (`StandardScaler` + classificador).
- **Feedback Visual Dinâmico**: Exibição instantânea do resultado da predição na própria tela, diferenciando visualmente vinhos de **Boa Qualidade** (alerta verde) e vinhos de **Baixa Qualidade** (alerta vermelho), além de tratamento de erros de conexão com a API.

## 🛠️ Tecnologias Utilizadas

- **HTML5**: Estrutura semântica da página e do formulário de entrada de dados (`index.html`).
- **CSS3 & Bootstrap 5**: Estilização personalizada (`styles.css`), paleta temática, responsividade e organização em grid sem barra de rolagem.
- **Vanilla JavaScript (ES6+)**:
  - Consumo assíncrono da API via `Fetch API` (`async/await`) no arquivo `script.js`.
  - Coleta e conversão numérica dos parâmetros do formulário e manipulação dinâmica do DOM para exibição dos resultados.

## 📋 Pré-requisitos

Para que a interface funcione corretamente e consiga realizar as predições, a API do **Classificador de Vinhos** (Flask + Flasgger) precisa estar em execução no endereço local padrão:

👉 `http://localhost:5000/apidocs/`

## ⚙️ Como Executar

A aplicação front-end é 100% cliente e não exige instalação de pacotes ou compiladores. Certifique-se de manter os arquivos `index.html`, `styles.css` e `script.js` na mesma pasta.

### Opção 1: Execução Direta (Navegador - Recomendado)
1. Faça o download ou clone o repositório em sua máquina.
2. Navegue até a pasta do projeto front-end.
3. Dê um duplo clique no arquivo `index.html` para abri-lo no seu navegador de preferência.

### Opção 2: Execução via Live Server (VS Code)
1. Abra a pasta do projeto no Visual Studio Code.
2. Certifique-se de ter a extensão **Live Server** instalada.
3. Clique com o botão direito sobre o arquivo `index.html` e selecione **Open with Live Server**.