import matplotlib.pyplot as plt
import numpy as np

# plt.rcParams["font.family"] = "serif"
# plt.rcParams["font.serif"] = ["Times New Roman"]

fig, ax = plt.subplots(nrows=3, ncols=3)

tabla = np.loadtxt("mediciones_angulos.txt", skiprows=1)
# tabla = np.round(tabla, decimals = 0)
angulos = [5,10,15,20,25,30,40,50,60]

k = 0
for i in range(3):
    for j in range(3):
        ax[i,j].hist(tabla[:, k], bins=15, edgecolor="black")
        ax[i,j].set_title(f"{angulos[k]}°")
        k += 1
        print(k)

    
# plt.title("Histograma de períodos")
fig.tight_layout()

plt.savefig("histograma-comparativa.png", dpi=600)
plt.show()
