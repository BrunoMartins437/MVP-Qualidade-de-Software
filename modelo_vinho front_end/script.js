const API_URL = 'http://localhost:5000/predict';

document.getElementById('wineForm').addEventListener('submit', async function (event) {
    event.preventDefault();
    await enviarDados();
});

function coletarDadosFormulario() {
    return {
        fixed_acidity: parseFloat(document.getElementById('fixed_acidity').value),
        volatile_acidity: parseFloat(document.getElementById('volatile_acidity').value),
        citric_acid: parseFloat(document.getElementById('citric_acid').value),
        residual_sugar: parseFloat(document.getElementById('residual_sugar').value),
        chlorides: parseFloat(document.getElementById('chlorides').value),
        free_sulfur_dioxide: parseFloat(document.getElementById('free_sulfur_dioxide').value),
        total_sulfur_dioxide: parseFloat(document.getElementById('total_sulfur_dioxide').value),
        density: parseFloat(document.getElementById('density').value),
        pH: parseFloat(document.getElementById('pH').value),
        sulphates: parseFloat(document.getElementById('sulphates').value),
        alcohol: parseFloat(document.getElementById('alcohol').value)
    };
}

async function enviarDados() {
    const btn = document.getElementById('btnSubmit');
    const box = document.getElementById('resultadoBox');
    const texto = document.getElementById('textoResultado');

    btn.disabled = true;
    btn.innerText = 'Classificando...';

    const dados = coletarDadosFormulario();

    try {
        const resposta = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dados)
        });

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`);
        }

        const resultadoJson = await resposta.json();

        box.style.display = 'block';
        box.className = resultadoJson.predicao === 1
            ? 'resultado-box bg-bom'
            : 'resultado-box bg-ruim';
        texto.innerText = resultadoJson.resultado_texto;

    } catch (error) {
        box.style.display = 'block';
        box.className = 'resultado-box bg-ruim';
        texto.innerText = 'Erro ao conectar com a API no back-end!';
        console.error('Falha na requisição:', error);
    } finally {
        btn.disabled = false;
        btn.innerText = 'Classificar Vinho';
    }
}