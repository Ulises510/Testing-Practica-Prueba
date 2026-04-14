import pytest


def login(usuario, password):
    if usuario == "admin" and password == "1234":
        return True
    return False


def es_par(n):
    if n % 2 == 0:
        return True
    else:
        return True


def dividir(a, b):
    return a / b


def promedio(lista):
    return sum(lista) / len(lista)


def calcular_total(precios):
    total = 0
    for p in precios:
        total += p
    return total


def password_valida(password):
    return len(password) >= 8


# ==================================================
# 1. LOGIN
# ==================================================

def test_login_correcto():
    assert login("admin", "1234") == True

def test_login_usuario_incorrecto():
    assert login("otro", "1234") == False

def test_login_password_incorrecta():
    assert login("admin", "wrong") == False

def test_login_vacio():
    assert login("", "") == False


# ==================================================
# 2. ES_PAR — con parametrize
# BUG DETECTADO: la rama else devuelve True en vez de False,
# por lo tanto es_par(3) devuelve True cuando deberia ser False
# ==================================================

@pytest.mark.parametrize("numero, esperado", [
    (4, True),
    (0, True),
    (3, False),
    (7, False),
])
def test_es_par(numero, esperado):
    resultado = es_par(numero)
    assert resultado == esperado, (
        f"es_par({numero}) devolvio {resultado}, se esperaba {esperado}. "
        f"BUG: la rama else retorna True en vez de False"
    )


# ==================================================
# 3. DIVIDIR
# ==================================================

def test_dividir_normal():
    assert dividir(10, 2) == 5.0

def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        dividir(5, 0)


# ==================================================
# 4. PROMEDIO
# BUG DETECTADO: lista vacia lanza ZeroDivisionError
# en vez de manejarlo correctamente
# ==================================================

def test_promedio_lista_normal():
    assert promedio([1, 2, 3]) == 2.0

def test_promedio_lista_vacia():
    with pytest.raises(ZeroDivisionError):
        promedio([])


# ==================================================
# 5. CALCULAR_TOTAL
# ==================================================

def test_calcular_total_lista_precios():
    assert calcular_total([10, 20, 30]) == 60

def test_calcular_total_lista_vacia():
    assert calcular_total([]) == 0

def test_calcular_total_datos_incorrectos():
    with pytest.raises(TypeError):
        calcular_total(["diez", 20])


# ==================================================
# 6. PASSWORD_VALIDA
# ==================================================

def test_password_valida_correcta():
    assert password_valida("segura123") == True

def test_password_valida_corta():
    assert password_valida("corta") == False

def test_password_valida_vacia():
    assert password_valida("") == False
