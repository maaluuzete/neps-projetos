import main


def test_opcao_1(monkeypatch, capsys):
	entradas = iter(["1", "25", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "25.0°C equivale a 77.00°F" in saida


def test_opcao_2(monkeypatch, capsys):
	entradas = iter(["2", "77", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "77.0°F equivale a 25.00°C" in saida


def test_opcao_3_c(monkeypatch, capsys):
	entradas = iter(["3", "25", "c", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "Líquido" in saida


def test_opcao_3_f(monkeypatch, capsys):
	entradas = iter(["3", "212", "f", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "Líquido/Gasoso (ponto de ebulição)" in saida


def test_opcao_invalida(monkeypatch, capsys):
	entradas = iter(["9", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "Opção inválida, por favor tente novamente." in saida


def test_numero_invalido(monkeypatch, capsys):
	entradas = iter(["1", "abc", "4"])
	monkeypatch.setattr("builtins.input", lambda _: next(entradas))
	main.main()
	saida = capsys.readouterr().out
	assert "Erro: Por favor, insira um valor numérico válido." in saida
