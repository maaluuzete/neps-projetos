import database
from init_db import init_database


def read_int(prompt: str) -> int | None:
	raw = input(prompt).strip()
	try:
		return int(raw)
	except ValueError:
		print("Erro: digite um número inteiro válido.")
		return None


def read_non_empty(prompt: str) -> str | None:
	value = input(prompt).strip()
	if not value:
		print("Erro: este campo não pode ficar vazio.")
		return None
	return value


def show_menu():
	print("\nMenu da Biblioteca")
	print("1. Adicionar Livro")
	print("2. Listar Todos os Livros")
	print("3. Atualizar Livro")
	print("4. Deletar Livro")
	print("5. Adicionar Leitor")
	print("6. Listar Todos os Leitores")
	print("7. Atualizar Leitor")
	print("8. Deletar Leitor")
	print("9. Emprestar Livro")
	print("10. Devolver Livro")
	print("11. Relatório: Livros Emprestados por Leitor")
	print("12. Relatório: Livros Atrasados (> 30 dias)")
	print("0. Sair")


def handle_add_book():
	title = read_non_empty("Digite o título: ")
	if title is None:
		return
	author = read_non_empty("Digite o autor: ")
	if author is None:
		return
	book_id = database.add_book(title, author)
	print(f"Sucesso: Livro '{title}' foi adicionado (ID: {book_id}).")


def handle_list_books():
	books = database.list_books()
	if not books:
		print("Nenhum livro cadastrado.")
		return
	print("\nLivros Cadastrados")
	for book in books:
		print(f"[{book['id']}] {book['title']} — {book['author']}")


def handle_update_book():
	book_id = read_int("Digite o ID do livro: ")
	if book_id is None:
		return
	title = read_non_empty("Digite o novo título: ")
	if title is None:
		return
	author = read_non_empty("Digite o novo autor: ")
	if author is None:
		return
	if database.update_book(book_id, title, author):
		print(f"Sucesso: Livro ID {book_id} atualizado.")
	else:
		print(f"Erro: Livro ID {book_id} não encontrado.")


def handle_delete_book():
	book_id = read_int("Digite o ID do livro a deletar: ")
	if book_id is None:
		return
	if database.delete_book(book_id):
		print(f"Sucesso: Livro ID {book_id} removido.")
	else:
		print(f"Erro: Livro ID {book_id} não encontrado.")


def handle_add_reader():
	name = read_non_empty("Digite o nome do leitor: ")
	if name is None:
		return
	reader_id = database.add_reader(name)
	print(f"Sucesso: Leitor '{name}' foi adicionado (ID: {reader_id}).")


def handle_list_readers():
	readers = database.list_readers()
	if not readers:
		print("Nenhum leitor cadastrado.")
		return
	print("\n  Leitores Cadastrados  ")
	for reader in readers:
		print(f"[{reader['id']}] {reader['name']}")


def handle_update_reader():
	reader_id = read_int("Digite o ID do leitor: ")
	if reader_id is None:
		return
	name = read_non_empty("Digite o novo nome do leitor: ")
	if name is None:
		return
	if database.update_reader(reader_id, name):
		print(f"Sucesso: Leitor ID {reader_id} atualizado.")
	else:
		print(f"Erro: Leitor ID {reader_id} não encontrado.")


def handle_delete_reader():
	reader_id = read_int("Digite o ID do leitor a deletar: ")
	if reader_id is None:
		return
	if database.delete_reader(reader_id):
		print(f"Sucesso: Leitor ID {reader_id} removido.")
	else:
		print(f"Erro: Leitor ID {reader_id} não encontrado.")


def handle_borrow_book():
	book_id = read_int("Digite o ID do livro: ")
	if book_id is None:
		return
	reader_id = read_int("Digite o ID do leitor: ")
	if reader_id is None:
		return
	result = database.borrow_book(book_id, reader_id)
	prefix = "Sucesso" if result["ok"] else "Aviso"
	print(f"{prefix}: {result['message']}")


def handle_return_book():
	loan_id = read_int("Digite o ID do empréstimo para devolver: ")
	if loan_id is None:
		return
	result = database.return_book(loan_id)
	prefix = "Sucesso" if result["ok"] else "Aviso"
	print(f"{prefix}: {result['message']}")


def handle_report_by_reader():
	reader_id = read_int("Digite o ID do leitor: ")
	if reader_id is None:
		return
	loans = database.get_active_loans_by_reader(reader_id)
	if not loans:
		print(f"Nenhum livro emprestado no momento para o leitor ID {reader_id}.")
		return
	print(f"\n  Livros Emprestados (Leitor ID {reader_id})  ")
	for item in loans:
		print(
			f"Empréstimo #{item['loan_id']} | Livro: '{item['book_title']}' "
			f"({item['book_author']}) | Retirado em: {item['loan_date']}"
		)


def handle_report_overdue():
	loans = database.get_overdue_loans(days=30)
	if not loans:
		print("Nenhum livro atrasado há mais de 30 dias.")
		return
	print("\n  Livros Atrasados (> 30 dias)  ")
	for item in loans:
		print(
			f"Empréstimo #{item['loan_id']} | Livro: '{item['book_title']}' "
			f"| Leitor: {item['reader_name']} (ID {item['reader_id']}) "
			f"| Retirado em: {item['loan_date']} ({item['days_elapsed']} dias)"
		)


def main():
	init_database()

	actions = {
		"1": handle_add_book,
		"2": handle_list_books,
		"3": handle_update_book,
		"4": handle_delete_book,
		"5": handle_add_reader,
		"6": handle_list_readers,
		"7": handle_update_reader,
		"8": handle_delete_reader,
		"9": handle_borrow_book,
		"10": handle_return_book,
		"11": handle_report_by_reader,
		"12": handle_report_overdue,
	}

	while True:
		show_menu()
		choice = input("Digite sua escolha: ").strip()

		if choice == "0":
			print("Encerrando o sistema da biblioteca. Até logo!")
			break

		action = actions.get(choice)
		if action:
			action()
		else:
			print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
	main()
