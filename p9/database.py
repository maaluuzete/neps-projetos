from datetime import datetime
import sqlite3
from init_db import get_connection

def add_book(title: str, author: str) -> int:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute(
			"INSERT INTO book (title, author) VALUES (?, ?);",
			(title.strip(), author.strip()),
		)
		conn.commit()
		return cursor.lastrowid
	finally:
		conn.close()


def list_books() -> list[dict]:
	conn = get_connection()
	try:
		rows = conn.execute("SELECT id, title, author FROM book ORDER BY id ASC;").fetchall()
		return [dict(row) for row in rows]
	finally:
		conn.close()


def update_book(book_id: int, title: str, author: str) -> bool:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute(
			"UPDATE book SET title = ?, author = ? WHERE id = ?;",
			(title.strip(), author.strip(), book_id),
		)
		conn.commit()
		return cursor.rowcount > 0
	finally:
		conn.close()


def delete_book(book_id: int) -> bool:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute("DELETE FROM book WHERE id = ?;", (book_id,))
		conn.commit()
		return cursor.rowcount > 0
	finally:
		conn.close()


def add_reader(name: str) -> int:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute("INSERT INTO reader (name) VALUES (?);", (name.strip(),))
		conn.commit()
		return cursor.lastrowid
	finally:
		conn.close()


def list_readers() -> list[dict]:
	conn = get_connection()
	try:
		rows = conn.execute("SELECT id, name FROM reader ORDER BY id ASC;").fetchall()
		return [dict(row) for row in rows]
	finally:
		conn.close()


def update_reader(reader_id: int, name: str) -> bool:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute("UPDATE reader SET name = ? WHERE id = ?;", (name.strip(), reader_id))
		conn.commit()
		return cursor.rowcount > 0
	finally:
		conn.close()


def delete_reader(reader_id: int) -> bool:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		cursor.execute("DELETE FROM reader WHERE id = ?;", (reader_id,))
		conn.commit()
		return cursor.rowcount > 0
	finally:
		conn.close()


def borrow_book(book_id: int, reader_id: int) -> dict:
	conn = get_connection()
	try:
		cursor = conn.cursor()

		book = cursor.execute("SELECT id, title FROM book WHERE id = ?;", (book_id,)).fetchone()
		if not book:
			return {"ok": False, "status": "book_not_found", "message": "Livro não encontrado."}

		reader = cursor.execute("SELECT id, name FROM reader WHERE id = ?;", (reader_id,)).fetchone()
		if not reader:
			return {"ok": False, "status": "reader_not_found", "message": "Leitor não encontrado."}

		active_loan = cursor.execute(
			"SELECT id FROM loan WHERE book_id = ? AND return_date IS NULL;",
			(book_id,),
		).fetchone()
		if active_loan:
			return {
				"ok": False,
				"status": "unavailable",
				"message": f"Livro '{book['title']}' já está emprestado e ainda não foi devolvido.",
			}

		loan_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
		cursor.execute(
			"INSERT INTO loan (book_id, reader_id, loan_date, return_date) VALUES (?, ?, ?, NULL);",
			(book_id, reader_id, loan_date),
		)
		conn.commit()
		return {
			"ok": True,
			"status": "borrowed",
			"loan_id": cursor.lastrowid,
			"loan_date": loan_date,
			"message": f"Empréstimo registrado com sucesso para '{reader['name']}'.",
		}
	finally:
		conn.close()


def return_book(loan_id: int) -> dict:
	conn = get_connection()
	try:
		cursor = conn.cursor()
		loan = cursor.execute(
			"SELECT id, return_date FROM loan WHERE id = ?;",
			(loan_id,),
		).fetchone()
		if not loan:
			return {"ok": False, "message": "Empréstimo não encontrado."}

		if loan["return_date"] is not None:
			return {"ok": False, "message": "Este livro já foi devolvido anteriormente."}

		return_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
		cursor.execute(
			"UPDATE loan SET return_date = ? WHERE id = ?;",
			(return_date, loan_id),
		)
		conn.commit()
		return {
			"ok": True,
			"return_date": return_date,
			"message": f"Devolução registrada em {return_date}.",
		}
	finally:
		conn.close()

def get_active_loans_by_reader(reader_id: int) -> list[dict]:
	conn = get_connection()
	try:
		rows = conn.execute(
			"""
			SELECT
				l.id AS loan_id,
				l.book_id,
				b.title AS book_title,
				b.author AS book_author,
				l.reader_id,
				r.name AS reader_name,
				l.loan_date,
				l.return_date
			FROM loan l
			JOIN book b ON b.id = l.book_id
			JOIN reader r ON r.id = l.reader_id
			WHERE l.reader_id = ? AND l.return_date IS NULL
			ORDER BY l.loan_date ASC, l.id ASC;
			""",
			(reader_id,),
		).fetchall()
		return [dict(row) for row in rows]
	finally:
		conn.close()


def get_overdue_loans(days: int = 30) -> list[dict]:
	conn = get_connection()
	try:
		rows = conn.execute(
			"""
			SELECT
				l.id AS loan_id,
				l.book_id,
				b.title AS book_title,
				b.author AS book_author,
				l.reader_id,
				r.name AS reader_name,
				l.loan_date,
				l.return_date,
				CAST(julianday('now', 'localtime') - julianday(l.loan_date) AS INTEGER) AS days_elapsed
			FROM loan l
			JOIN book b ON b.id = l.book_id
			JOIN reader r ON r.id = l.reader_id
			WHERE l.return_date IS NULL
			  AND (julianday('now', 'localtime') - julianday(l.loan_date)) > ?
			ORDER BY l.loan_date ASC, l.id ASC;
			""",
			(days,),
		).fetchall()
		return [dict(row) for row in rows]
	finally:
		conn.close()
