import csv
import os
from datetime import datetime
from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "books.csv")
COLUNAS = ["id", "titulo", "autor", "genero", "capa", "nota", "data_leitura", "resenha"]

DESCRICOES_NOTA = {
	1: "Ruim",
	2: "Regular",
	3: "Bom",
	4: "Muito bom",
	5: "Excelente",
}


def capa_externa(capa):
	return capa.startswith(("http://", "https://"))


def ler_livros():
	if not os.path.exists(CSV_PATH):
		return []

	livros = []
	with open(CSV_PATH, mode="r", encoding="utf-8", newline="") as arq:
		leitor = csv.DictReader(arq)
		for linha in leitor:
			try:
				livro_id = int(linha["id"])
				nota = int(linha["nota"])
			except (ValueError, TypeError, KeyError):
				continue

			nota = max(1, min(5, nota))
			capa = (linha.get("capa") or "").strip()
			if not capa:
				capa = "assets/images/mulherzinhas.jpg"
			elif not capa_externa(capa) and capa.startswith("static/"):
				capa = capa.replace("static/", "", 1)

			livros.append({
				"id": livro_id,
				"titulo": (linha.get("titulo") or "").strip(),
				"autor": (linha.get("autor") or "").strip(),
				"genero": (linha.get("genero") or "").strip(),
				"capa": capa,
				"capa_url": capa_externa(capa),
				"nota": nota,
				"estrelas": "★" * nota + "☆" * (5 - nota),
				"descricao_nota": DESCRICOES_NOTA.get(nota, ""),
				"data_leitura": (linha.get("data_leitura") or "").strip(),
				"resenha": (linha.get("resenha") or "").strip(),
			})
	return livros


def proximo_id(livros):
	if not livros:
		return 1
	return max(livro["id"] for livro in livros) + 1


def formatar_data(data_str):
	data_limpa = (data_str or "").strip()
	if not data_limpa:
		return ""
	try:
		dt = datetime.strptime(data_limpa, "%Y-%m-%d")
		return dt.strftime("%d/%m/%Y")
	except ValueError:
		return data_limpa


@app.get("/")
def index():
	livros = ler_livros()
	return render_template("index.html", livros=livros)


@app.get("/book/<int:book_id>")
def book_details(book_id):
	livros = ler_livros()
	for livro in livros:
		if livro["id"] == book_id:
			return render_template("details.html", livro=livro)
	abort(404)


@app.get("/add")
def add_book_form():
	return render_template("add-book.html")


@app.post("/add")
def add_book_post():
	titulo = request.form.get("titulo", "").strip()
	autor = request.form.get("autor", "").strip()
	genero = request.form.get("genero", "").strip()
	capa_form = request.form.get("capa", "").strip()
	nota_str = request.form.get("nota", "").strip()
	data_form = request.form.get("data", "").strip()
	resenha = request.form.get("resenha", "").strip()

	if not titulo or not nota_str or not resenha:
		return redirect(url_for("add_book_form"))

	try:
		nota = int(nota_str)
	except ValueError:
		return redirect(url_for("add_book_form"))

	if nota < 1 or nota > 5:
		return redirect(url_for("add_book_form"))

	livros = ler_livros()
	novo_id = proximo_id(livros)
	data_formatada = formatar_data(data_form)

	if capa_form:
		if capa_externa(capa_form):
			capa_salva = capa_form
		else:
			capa_salva = capa_form.replace("static/", "", 1).lstrip("/")
	else:
		capa_salva = "assets/images/mulherzinhas.jpg"

	arquivo_vazio = not os.path.exists(CSV_PATH) or os.path.getsize(CSV_PATH) == 0

	with open(CSV_PATH, mode="a", encoding="utf-8", newline="") as arq:
		escritor = csv.DictWriter(arq, fieldnames=COLUNAS)
		if arquivo_vazio:
			escritor.writeheader()
		escritor.writerow({
			"id": novo_id,
			"titulo": titulo,
			"autor": autor,
			"genero": genero,
			"capa": capa_salva,
			"nota": nota,
			"data_leitura": data_formatada,
			"resenha": resenha,
		})

	return redirect(url_for("index"))


@app.errorhandler(404)
def nao_encontrado(erro):
	return render_template("details.html", livro=None, erro_404=True), 404


if __name__ == "__main__":
	app.run(debug=True)
