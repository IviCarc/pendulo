import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"]

fig, ax = plt.subplots()

tabla = np.loadtxt("mediciones_angulos.txt", skiprows=1)

data = tabla.flatten()

## Cálculo de los promedios

promedios = np.round(np.mean(tabla, axis=0), decimals=0)
angulos = [5,10,15,20,25,30,40,50,60]

## np.std calcula la desviación estandar.
# axis = 0 para que lo realice por columna
# ddof = 1 para que la desviación se calcule como una Sample y no población (Divide por N-1)
# Dividido por 5 para que sea el alpha, sigma / sqrt(N) = sigma / 5

y_err = np.round(np.std(tabla, axis=0, ddof=1, mean=promedios) / 5, decimals=1)


## BEST FIT
dominio = np.linspace(0,60)
 # Ordenada y pendiente de la mejor aproximación lineal
b, m = np.polynomial.polynomial.polyfit(angulos, promedios, 1)

ax.errorbar(angulos, promedios, y_err, fmt='o', linewidth=1, capsize=6, ecolor="red")
ax.plot(dominio, b + m*dominio, color="blue", linewidth=1, label="Aprox. lineal")


## BEST FIT HASTA 15
dominio = np.linspace(0,15)
# Ordenada y pendiente de la mejor aproximación lineal
b, m = np.polynomial.polynomial.polyfit(angulos[0:3], promedios[0:3], 1)

ax.plot(dominio, b + m*dominio, color="green", linewidth=1, label="Aprox. lineal 5-15")


ax.set(xlim=(0, 65), xticks=np.arange(0, 65, 5), xlabel="Ángulos [°]",
       ylim=(1900, 2200), yticks=np.arange(1900, 2200, 20), ylabel="Tiempo [ms]", title="Tiempo vs Ángulo")
ax.grid(True)
ax.legend()

plt.savefig("comparativa.png", dpi=600)
plt.show()

## ACERCAMIENTO A 5-15 GRADOS

# ax.set_xlim(0, 17)
# ax.set_ylim(2000, 2020)
# ax.set_yticks(np.arange(2000, 2020, 1))


# plt.savefig("5-15grados.png", dpi=600)
# plt.show()

print("PROM - SIGMA - ALPHA")
for i in range(len(promedios)):
    print(f"{promedios[i]}\t{y_err[i] * 5}\t{y_err[i]}")