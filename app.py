from flask import Flask, render_template, request
from classifier import prever_situacao

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    alerta = None

    if request.method == "POST":
        nota_admissao = float(request.form["nota_admissao"])
        media_1 = float(request.form["media_1"])
        media_2 = float(request.form["media_2"])
        aprovadas_1 = int(request.form["aprovadas_1"])
        aprovadas_2 = int(request.form["aprovadas_2"])

        resultado = prever_situacao(
            nota_admissao,
            media_1,
            media_2,
            aprovadas_1,
            aprovadas_2
        )

        if resultado == "Evadido":
            alerta = "Atenção: aluno com risco de evasão. Recomenda-se acompanhamento pedagógico."
        elif resultado == "Matriculado":
            alerta = "Aluno ainda matriculado. Recomenda-se acompanhar sua evolução acadêmica."
        else:
            alerta = "Aluno com perfil associado à conclusão do curso."

    return render_template("index.html", resultado=resultado, alerta=alerta)

if __name__ == "__main__":
    app.run(debug=True)