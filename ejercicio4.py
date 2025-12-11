ingreso = float(input("Ingrese ingreso mensual: "))

if ingreso < 0:
    print("El ingreso no puede ser negativo.")
    exit()

ingreso_anual = ingreso * 12 + ingreso * 2 
print("Ingreso anual:", ingreso_anual)

tramos = [
    (0, 20000, 0.0),
    (20000, 50000, 0.10),
    (50000, 100000, 0.20),
    (100000, float("inf"), 0.30)
]

total_impuesto = 0

for inicio, fin, tasa in tramos:
    if ingreso_anual > inicio:
        monto = min(ingreso_anual, fin) - inicio
        impuesto = monto * tasa
        print(f"Tramo {inicio}-{fin}: impuesto = {impuesto}")
        total_impuesto += impuesto

tasa_efectiva = (total_impuesto / ingreso_anual) * 100

print("Total impuesto:", total_impuesto)
print("Tasa efectiva real:", tasa_efectiva, "%")
