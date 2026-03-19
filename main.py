from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    api_key = "02015b5311c74b39ba3232437260302"
    link_api = "http://api.weatherapi.com/v1/forecast.json"
    
    parametros = {
        "key": api_key,
        "q": "São Paulo",
        "days": 5,
        "lang": "pt",
        "dt": "2026-02-04"
    }
    
    resposta = requests.get(link_api, params=parametros)
    dados = resposta.json()
    print(dados)

    # Organizando os dados para enviar ao HTML
    clima = {
        "cidade": dados["location"]["name"],
        "temp": dados["current"]["temp_c"],
        "descricao": dados["current"]["condition"]["text"],
        "icone": dados["current"]["condition"]["icon"]
    }

    return render_template('index.html', clima=clima)

if __name__ == '__main__':
    app.run(debug=True)

    
