import math
def normalizar(lista, modo):
    if modo not in ["minmax", "zscore", "unit"]:
        print("Modo inválido. Opciones: minmax, zscore, unit")
        return None

    if len(lista) == 0:
        print("No se puede normalizar una lista vacía.")
        return None

    if modo == "minmax":
        mn, mx = min(lista), max(lista)
        if mn == mx:
            print("No se puede normalizar con minmax: max = min (división entre 0).")
            return None
        return [(x - mn) / (mx - mn) for x in lista]

    elif modo == "zscore":
        media = sum(lista) / len(lista)
        var = sum((x - media)**2 for x in lista) / len(lista)
        desv = math.sqrt(var)
        if desv == 0:
            print("No se puede normalizar con zscore: desviación estándar = 0.")
            return None
        return [(x - media) / desv for x in lista]

    elif modo == "unit":
        norma = math.sqrt(sum(x*x for x in lista))
        if norma == 0:
            print("No se puede normalizar con unit: norma = 0.")
            return None
        return [x / norma for x in lista]


print("=== NORMALIZADOR DE DATOS ===")

entrada = input("Ingrese números separados por comas (ej: 10,20,30): ")

try:
    lista = [float(x.strip()) for x in entrada.split(",")]
except:
    print("Entrada inválida. Debe ingresar solo números.")
    exit()

modo = input("Modo de normalización (minmax, zscore, unit): ").lower()

resultado = normalizar(lista, modo)

if resultado is not None:
    print("Resultado:", resultado)
print("Original:", lista)
