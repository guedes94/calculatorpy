from enum import nonmember

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        try:
            numero1 = float(request.form.get("numero1", 0))
            numero2 = float(request.form.get("numero2", 0))
            operacao = request.form.get("operacao")

            if operacao == "somar":
                resultado = numero1 + numero2
            elif operacao == "subtrair":
                resultado = numero1 - numero2
            elif operacao == "multiplicar":
                resultado = numero1 * numero2
            elif operacao == "dividir":
                resultado = numero1 / numero2
        except Exception as e:
            resultado = f"Erro: {e}"

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)