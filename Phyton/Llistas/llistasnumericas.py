temperaturas = [22, 25, 19, 30, 27, 23, 21]


Tprom= sum(temperaturas)/len(temperaturas)

for i,calor in enumerate(temperaturas):
    if calor>24:
        print(f"El dia {i+1} fue caluroso: {calor}")


print(f"La temperautra maxima fue de : {max(temperaturas)}")
print(f"La temperautra minima fue de : {min(temperaturas)}")
print(f"La temperatura promedio fue de: {Tprom}")
print(f"La temperatura del finde fue de: {temperaturas[-2:]}")


