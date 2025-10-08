import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"]

fig, ax = plt.subplots()

tabla = np.loadtxt("mediciones_angulos.txt", skiprows=1)

# for columna in tabla[:, 0:]:
angulos = [5,10,15,20,25,30,40,50,60]

colors = ["red","tan", "lime", "green", "blue", "grey", "black", "purple", "brown"]
limite = 9

plt.hist(tabla[:, 0:limite], bins=27, edgecolor=colors[0:limite], label=angulos[0:limite], color=colors[0:limite], fill=False)
    
# data = tabla.flatten()

## Cálculo de los promedios

# promedios = np.mean(tabla, axis=0)
# angulos = [5,10,15,20,25,30,40,50,60]

plt.xlabel("Tiempo [s]")
plt.ylabel("Frecuencia")
plt.legend()
plt.axhline(y=0, color='black', linewidth=1)

plt.grid(True)
plt.title("Histograma de períodos")

plt.savefig("histograma-comparativa.png", dpi=600)
plt.show()
