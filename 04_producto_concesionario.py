concesionario = []
for i in range(3):
    print("Vehiculo #", i + 1)
    marca = input("Ingrese la marca del vehiculo: ")
    modelo = input("Ingrese el modelo del vehiculo: ")
    precio = float(input("Ingrese el precio del vehiculo: "))
    concesionario.append({"marca": marca, "modelo": modelo, "precio": precio})
print(concesionario)
for i in range(3):
    print("Vehiculo #", i + 1)
    print("Marca: ", concesionario[i]["marca"])
    print("Modelo: ", concesionario[i]["modelo"])
    print("Precio: ", concesionario[i]["precio"])
    