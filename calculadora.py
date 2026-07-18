def somar(a, b):
    return a + b


def dividir(a, b):
    if b == 0:
        raise ValueError("não é possível dividir por zero")
    return a / b
