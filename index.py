animals = ["perro", "gato", "conejo", "caballo"]
print("lista inicial de animales:", animals)

while True:
    new_animal = input("Ingrese un  nuevo animal: ")
    animals.append(new_animal)
    print("lista actualizada:", animals)

    respuesta = input("Deseas añadir un nuevo animal? (si/no): ").lower()

    if respuesta == "no":
        borrar = input("Deseas borrar un animal? (si/no): ").lower()
        if borrar == "si":
            borra_animal = input(" Que animal desea borra?: ").lower()
        if borra_animal in animals:
            animals.remove(borra_animal)
            print("Animal eliminado. Lista actual:", animals)
        else:
            print("ese animal no esta en la lista.")
        print("programa finalizado. lista final:", animals)
        break