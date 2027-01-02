import pytest
from lib.converter import (
	celsius_to_fahrenheit,
	fahrenheit_to_celsius,
	celsius_to_kelvin,
	kelvin_to_celsius,
	fahrenheit_to_kelvin,
	kelvin_to_fahrenheit,
	is_water_freezing,
	is_water_boiling,
	get_water_state,
)


def test_c_para_f():
	assert celsius_to_fahrenheit(0) == pytest.approx(32.0)
	assert celsius_to_fahrenheit(25) == pytest.approx(77.0)
	assert celsius_to_fahrenheit(100) == pytest.approx(212.0)
	assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0)


def test_f_para_c():
	assert fahrenheit_to_celsius(32) == pytest.approx(0.0)
	assert fahrenheit_to_celsius(77) == pytest.approx(25.0)
	assert fahrenheit_to_celsius(212) == pytest.approx(100.0)
	assert fahrenheit_to_celsius(-40) == pytest.approx(-40.0)


def test_c_para_k():
	assert celsius_to_kelvin(0) == pytest.approx(273.15)
	assert celsius_to_kelvin(25) == pytest.approx(298.15)
	assert celsius_to_kelvin(-10) == pytest.approx(263.15)
	with pytest.raises(ValueError) as erro:
		celsius_to_kelvin(-274)
	assert str(erro.value) == "A temperatura não pode estar abaixo do zero absoluto."


def test_k_para_c():
	assert kelvin_to_celsius(273.15) == pytest.approx(0.0)
	assert kelvin_to_celsius(300.0) == pytest.approx(26.85)
	assert kelvin_to_celsius(0) == pytest.approx(-273.15)
	with pytest.raises(ValueError) as erro:
		kelvin_to_celsius(-1)
	assert str(erro.value) == "A temperatura não pode estar abaixo do zero absoluto."


def test_f_para_k():
	assert fahrenheit_to_kelvin(32) == pytest.approx(273.15)
	assert fahrenheit_to_kelvin(68) == pytest.approx(293.15)
	assert fahrenheit_to_kelvin(-4) == pytest.approx(253.15)
	with pytest.raises(ValueError) as erro:
		fahrenheit_to_kelvin(-460)
	assert str(erro.value) == "A temperatura não pode estar abaixo do zero absoluto."


def test_k_para_f():
	assert kelvin_to_fahrenheit(273.15) == pytest.approx(32.0)
	assert kelvin_to_fahrenheit(373.15) == pytest.approx(212.0)
	assert kelvin_to_fahrenheit(0) == pytest.approx(-459.67)
	with pytest.raises(ValueError) as erro:
		kelvin_to_fahrenheit(-5)
	assert str(erro.value) == "A temperatura não pode estar abaixo do zero absoluto."


def test_congelamento():
	assert is_water_freezing(0, "celsius") is True
	assert is_water_freezing(32, "fahrenheit") is True
	assert is_water_freezing(273.15, "kelvin") is True
	assert is_water_freezing(10, "celsius") is False


def test_ebulicao():
	assert is_water_boiling(100, "celsius") is True
	assert is_water_boiling(212, "fahrenheit") is True
	assert is_water_boiling(373.15, "kelvin") is True
	assert is_water_boiling(50, "celsius") is False


def test_estado_agua():
	assert get_water_state(-10, "celsius") == "Sólido"
	assert get_water_state(0, "celsius") == "Sólido/Líquido (ponto de congelamento)"
	assert get_water_state(25, "celsius") == "Líquido"
	assert get_water_state(100, "celsius") == "Líquido/Gasoso (ponto de ebulição)"
	assert get_water_state(120, "celsius") == "Gasoso"


def test_erros_estados():
	with pytest.raises(TypeError):
		get_water_state("texto", "celsius")
	with pytest.raises(TypeError):
		is_water_freezing("abc", "celsius")
	with pytest.raises(TypeError):
		is_water_boiling("xyz", "celsius")
	with pytest.raises(ValueError):
		is_water_freezing(0, "litros")
	with pytest.raises(ValueError):
		is_water_boiling(100, "litros")
	with pytest.raises(ValueError):
		get_water_state(20, "litros")
	with pytest.raises(ValueError) as erro:
		get_water_state(-300, "celsius")
	assert str(erro.value) == "A temperatura não pode estar abaixo do zero absoluto."
