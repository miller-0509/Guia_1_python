print("Bienvenido a nuestra mostaña rusa!!!")
print("Por favor, responde las siguientes preguntas para determinar si puedes subirte a la montaña rusa")


edad = 0
edad = int(input("¿Cuántos años tienes? "))

altura = 0
altura = int(input("¿Cuánto mides? "))

if altura >= 1.50 and edad >= 12:
    print("Puedes subirte a la montaña rusa")
else:
    print("Lo siento, no puedes subirte a la montaña rusa") 
