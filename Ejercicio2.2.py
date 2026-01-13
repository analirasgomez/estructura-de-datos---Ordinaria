
# Ejercicio 2.2 

def resolver_mochila(d):
    # (a) Capacidad
    W = 14 + (d % 4)

    # Objetos: (nombre, peso, valor)
    objetos = [
        ("Libro de Geometría Diferencial (tapa dura)", 5, 11),
        ("Portátil con MATLAB (batería al 12%)", 6, 12),
        ("Tablet con apuntes offline", 4, 9),
        ("Póster enrollado del Teorema de Stokes", 2, 5),
        ('Patito de goma "debugger"', 1, 3),
        ('Memoria USB "Ecuaciones diferenciales para vagos"', 1, 4),
        ('Calculadora programable "casi un ordenador"', 3, 7),
        ('Taza térmica "café = convergencia"', 2, 4),
    ]

    n = len(objetos)

    # (b) Formulación (comentario):
    # Problema clásico: Mochila 0/1 (0-1 Knapsack).
    # Variables: x_i ∈ {0,1} indica si coges el objeto i.
    # Maximizar: sum(valor_i * x_i)
    # Sujeto a: sum(peso_i * x_i) <= W
    # Cada objeto como máximo una vez.

    # (c) Programación dinámica:
    # dp[i][w] = valor máximo usando los primeros i objetos con capacidad w
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        nombre, peso, valor = objetos[i - 1]
        for w in range(W + 1):
            # No coger el objeto i-1
            dp[i][w] = dp[i - 1][w]
            # Cogerlo si cabe
            if peso <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - peso] + valor)

    # Reconstrucción de la solución (qué objetos se eligen)
    w = W
    elegidos = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            nombre, peso, valor = objetos[i - 1]
            elegidos.append((nombre, peso, valor))
            w -= peso

    elegidos.reverse()

    peso_total = sum(p for _, p, _ in elegidos)
    valor_total = sum(v for _, _, v in elegidos)

    return W, dp[n][W], elegidos, peso_total, valor_total


if __name__ == "__main__":
    # Pide solo el último dígito para no tener que introducir el DNI completo
    d = int(input("Introduce el último dígito numérico de tu DNI/NIE (0-9): ").strip())

    W, valor_max, elegidos, peso_total, valor_total = resolver_mochila(d)

    print("\n(a) Capacidad de la mochila")
    print(f"   W = 14 + (d mod 4) = 14 + ({d} mod 4) = {W}")

    print("\n(b) Formulación del problema")
    print("   Es un problema clásico de 'mochila 0/1 (0-1 knapsack)'.")
    print("   Una solución es un subconjunto de objetos (cada uno 0 o 1 vez).")
    print("   Se maximiza el valor total sin superar el peso máximo W.")

    print("\n(c) Solución óptima")
    print(f"   Valor máximo alcanzable: {valor_max}")
    print(f"   Peso total usado: {peso_total} (capacidad {W})")
    print("   Objetos seleccionados:")
    for nombre, peso, valor in elegidos:
        print(f"   - {nombre} | peso={peso}, valor={valor}")
