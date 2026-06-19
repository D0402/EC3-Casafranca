def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b
if __name__ == "__main__":
    print("--- CALCULADORA UNTELS ---")
    print("Suma (5 + 3):", sumar(5, 3))
    print("División (10 / 0):", dividir(10, 0))

