import sqlite3

con = sqlite3.connect("neps_records.db")
cur = con.cursor()

sab = cur.execute("""
    SELECT u.full_name
    FROM problem_edits pe
    JOIN problems p ON p.id = pe.problem_id
    JOIN users u ON u.id = pe.editor_user_id
    WHERE p.code = 'G' AND pe.field_changed = 'checker'
    ORDER BY pe.edited_at DESC
    LIMIT 1
""").fetchone()[0]

eq = cur.execute("""
    SELECT t.name
    FROM submissions s
    JOIN teams t ON t.id = s.team_id
    JOIN problems p ON p.id = s.problem_id
    WHERE p.code = 'G'
      AND s.verdict = 'AC'
      AND s.submitted_at >= '2026-03-21 17:54:12'
    ORDER BY s.submitted_at ASC
    LIMIT 1
""").fetchone()[0]

con.close()

conteudo = f"{sab}\nG\n{eq}\n"
with open("answer.txt", "w", encoding="utf-8") as f:
    f.write(conteudo)

print(conteudo)
