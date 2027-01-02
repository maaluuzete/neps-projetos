def is_even(n):
    """Retorna True se o número for par, senão False."""
    return n % 2 == 0

def greet(name):
    """Retorna uma saudação com o nome capitalizado."""
    if not name:
        return "Olá, visitante!"
    return f"Olá, {name.strip().capitalize()}!"

def divide(a, b):
    """Retorna a divisão entre dois números."""
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b
