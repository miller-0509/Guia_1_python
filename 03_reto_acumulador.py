variable_acumuladora = 0
for i in range(1, 6):
    precio = float(input(f"Ingrese el precio de su producto {i}: "))
    variable_acumuladora += precio
print(f"El total de su compra es: {variable_acumuladora}")