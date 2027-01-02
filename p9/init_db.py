import sqlite3

DB_NAME = "library.db"


def get_connection():
	conn = sqlite3.connect(DB_NAME)
	conn.row_factory = sqlite3.Row
	conn.execute("PRAGMA foreign_keys = ON;")
	return conn


def init_database():
	conn = get_connection()
	cursor = conn.cursor()

	cursor.execute("""
		CREATE TABLE IF NOT EXISTS book (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			title TEXT NOT NULL,
			author TEXT NOT NULL
		);
	""")

	cursor.execute("""
		CREATE TABLE IF NOT EXISTS reader (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			name TEXT NOT NULL
		);
	""")

	cursor.execute("""
		CREATE TABLE IF NOT EXISTS loan (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			book_id INTEGER NOT NULL,
			reader_id INTEGER NOT NULL,
			loan_date TEXT NOT NULL,
			return_date TEXT,
			FOREIGN KEY (book_id) REFERENCES book (id) ON DELETE CASCADE,
			FOREIGN KEY (reader_id) REFERENCES reader (id) ON DELETE CASCADE
		);
	""")

	conn.commit()
	conn.close()


if __name__ == "__main__":
	init_database()
	print("Banco de dados 'library.db' inicializado com sucesso.")
