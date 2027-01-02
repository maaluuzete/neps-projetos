from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

enquete = {
	"pergunta": "Qual personagem você escolheria para acompanhar na Terra-média?",
	"opcoes": [
		{"id": 1, "texto": "Gandalf", "votos": 0},
		{"id": 2, "texto": "Aragorn", "votos": 0},
		{"id": 3, "texto": "Legolas", "votos": 0},
		{"id": 4, "texto": "Samwise Gamgee", "votos": 0},
	],
}


@app.get("/")
def mostrar_enquete():
	total = sum(opcao["votos"] for opcao in enquete["opcoes"])
	resultados = []
	for opcao in enquete["opcoes"]:
		porcentagem = int((opcao["votos"] / total) * 100) if total > 0 else 0
		resultados.append({
			"id": opcao["id"],
			"texto": opcao["texto"],
			"votos": opcao["votos"],
			"porcentagem": porcentagem,
		})
	return render_template("poll.html", enquete=enquete, resultados=resultados, total=total)


@app.post("/")
def votar():
	escolha = request.form.get("opcao")
	if escolha:
		try:
			escolha_id = int(escolha)
			for opcao in enquete["opcoes"]:
				if opcao["id"] == escolha_id:
					opcao["votos"] += 1
					break
		except ValueError:
			pass
	return redirect(url_for("mostrar_enquete"))


if __name__ == "__main__":
	app.run(debug=True)
