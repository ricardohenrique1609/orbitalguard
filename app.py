from flask import Flask, render_template

app = Flask(__name__)

debris_data = [
    {
        "id": "OD-1042",
        "object": "Fragmento de satélite",
        "orbit": "LEO",
        "altitude": "720 km",
        "speed": "27.400 km/h",
        "risk": "Alto",
        "status": "Monitoramento crítico"
    },
    {
        "id": "OD-2088",
        "object": "Estágio de foguete",
        "orbit": "MEO",
        "altitude": "12.500 km",
        "speed": "14.200 km/h",
        "risk": "Médio",
        "status": "Acompanhamento preventivo"
    },
    {
        "id": "OD-3319",
        "object": "Painel solar inativo",
        "orbit": "LEO",
        "altitude": "540 km",
        "speed": "28.100 km/h",
        "risk": "Baixo",
        "status": "Risco controlado"
    }
]

@app.route("/")
def home():
    high_risk = sum(1 for item in debris_data if item["risk"] == "Alto")
    medium_risk = sum(1 for item in debris_data if item["risk"] == "Médio")
    low_risk = sum(1 for item in debris_data if item["risk"] == "Baixo")

    return render_template(
        "index.html",
        debris_data=debris_data,
        high_risk=high_risk,
        medium_risk=medium_risk,
        low_risk=low_risk,
        total=len(debris_data)
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)