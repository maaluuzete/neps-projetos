import pytest
from utils import is_even, greet, divide


def test_par():
	assert is_even(4) is True
	assert is_even(7) is False
	assert is_even(0) is True
	assert is_even(-2) is True
	assert is_even(-5) is False


def test_saudacao():
	assert greet("ana") == "Olá, Ana!"
	assert greet(" joão ") == "Olá, João!"
	assert greet("") == "Olá, visitante!"
	assert greet(None) == "Olá, visitante!"


def test_divisao():
	assert divide(10, 2) == 5
	assert divide(7.5, 2.5) == 3.0
	with pytest.raises(ValueError) as exc:
		divide(10, 0)
	assert str(exc.value) == "Divisão por zero não é permitida."
