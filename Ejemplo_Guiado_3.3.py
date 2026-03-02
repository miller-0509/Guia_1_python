print("--- Filtro de Seguridad ---")
edades_acceso = [15, 22, 17, 30, 14]
for edad in edades_acceso:
    if edad >= 18:
        print(f"Acceso permitido para {edad} años")
    else:
        print(f"Acceso denegado para {edad} años")
