ingredientes = ["pan", "queso", "tomate"]

print()
print (ingredientes)
ingredientes.append("jamon")
print (ingredientes)

print()
ingredientes[0]= "pan integral"
print(ingredientes)

print()
eliminado= ingredientes.pop()
print(f"Ahora el chef esta revisando : {eliminado}")

print()
posicion= ingredientes.index("tomate")
print(f"El tomate esta en posicion: {posicion}")

print()
if "tomate" in ingredientes:
    print("El tomate esta en la lista")
else:
    print("No esta en la lista")