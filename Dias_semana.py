dias_semana = ("Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo")
print(f"Los dias de la semana son: {dias_semana}")
dia_ingresado = int(input("Ingrese el numero del dia de la semana que desea mostrar en pantalla:"))
if dia_ingresado >= 1 and dia_ingresado <= 7:
    print(f"El dia {dia_ingresado} de la semana es: {dias_semana[dia_ingresado-1]}")
else:
    print("El numero ingresado no es valido")