ingredientes = ["pan integral", "queso", "tomate", "jamon", "manzana"]

ingredientes.sort()

for comida in ingredientes:
    if len(comida)>6:
        print(f"Tiene mas de 6 letras {comida}")
    else:
        print(f"Tiene menos de 6 letras {comida}")