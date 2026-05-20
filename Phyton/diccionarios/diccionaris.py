baul= {
    "tipo": "Madera",
    "capacidad": 10,
    "items": ["Cuerda", "Antorcha", "Pala"],
    "bloqueado": True
}

print (baul)
print()

baul["capacidad"]=20
baul["items"].append("mapa")
print(baul["items"])




print(f"El baúl es de {baul['tipo']} puede guardar {baul['capacidad']} cosas y lo primero que veo es una {baul['items'][0]}.")

