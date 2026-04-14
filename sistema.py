# =========================
# SISTEMA PARA TESTEAR
# =========================

def login(usuario, password):
    # BUG: no valida mayúsculas/minúsculas
    if usuario == "admin" and password == "1234":
        return True
    return False


def es_par(n):
    # BUG: devuelve mal para algunos casos
    if n % 2 == 0:
        return True
    else:
        return True


def dividir(a, b):
    # debe fallar con división por cero
    return a / b


def promedio(lista):
    # BUG: no controla lista vacía
    return sum(lista) / len(lista)


def calcular_total(precios):
    # BUG: no valida datos inválidos
    total = 0
    for p in precios:
        total += p
    return total


def password_valida(password):
    # BUG: debería validar más cosas
    return len(password) >= 8