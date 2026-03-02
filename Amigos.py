mis_amigos = []
for i in range(3):
    amigo = input(f"Ingrese el nombre de su {i+1} amigo: ")
    mis_amigos.append(amigo)

for i in range(3):
    print(f"Hola {mis_amigos[i]}!")