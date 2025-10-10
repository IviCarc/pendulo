import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# plt.rcParams["font.family"] = "serif"
# plt.rcParams["font.serif"] = ["Times New Roman"]

tabla = np.loadtxt("mediciones_10_grados.txt")
tabla = np.round(tabla, decimals=2)

n, bins, edges = plt.hist(tabla, bins=20, edgecolor="black")

plt.xlabel("Tiempo [s]")
plt.ylabel("Frecuencia")
plt.xticks(np.round(bins, 2))

plt.grid(True)
plt.title("Histograma de períodos")

plt.savefig("histograma.png", dpi=600)
plt.show()

mean, std_dev = stats.norm.fit(tabla)

mean = round(mean, 2)
std_dev = round(std_dev, 5)
alpha = std_dev / 10
l = 1.02
delta_l = 0.004
g = 4 * np.pi**2 * l / mean**2
delta_g = delta_l / l + 2 * alpha / mean
print("PROMEDIO: ", mean)
print("STD", std_dev)
print("ALPHA", std_dev / 10)
print(f"G = {g}")
print(f"DELTA G / G = {delta_g}")
print(f"DELTA G = {delta_g * g}")
print(f"MAX G = {g + delta_g * g}")

# xmin, xmax = plt.xlim()
# x = np.linspace(xmin, xmax, 20)
# y = stats.norm.pdf(x, mean, std_dev)

# plt.plot(x, y, color='red', label='Standard Normal Distribution')

# Q Q GRAPH

# stats.probplot(tabla, dist="norm", plot=plt)
# plt.title("Q-Q Gráfico")

# plt.savefig("Q-Q.png", dpi=600)
# plt.show()


## SHAPIRO-WILK
# stat, p = stats.shapiro(tabla)
# print(f"Shapiro-Wilk ángulo 10°: estadístico={stat}, p-valor={p}")
# if p > 0.05:
#     print("→ No hay evidencia suficiente para rechazar la normalidad (p > 0.05).")
# else:
#     print("→ Se rechaza la normalidad (p ≤ 0.05). Considera prueba no paramétrica.\n")

# # One-sample t-test vs. t_teórico = 2.008s
# t = 2.008
# t_stat, p_valor_t = stats.ttest_1samp(tabla, popmean=t)
# print(f"\nOne-sample t-test vs. {t}s:")
# print(f"   Estadístico t = {t_stat}, p-valor = {p_valor_t}")
# if p_valor_t < 0.05:
#     print(f"→ Rechazamos H₀: el valor medio de t_est difiere significativamente de {t}s (α=0.05).")
# else:
#     print(f"→ No rechazamos H₀: no hay evidencia estadística para afirmar que t_est difiera de {t}s (α=0.05).")


# # Si Shapiro-Wilk indica no normalidad, ejecutar Wilcoxon signed-rank test

# if p <= 0.05:
#     # Restamos t_teórico para preparar la prueba
#     diferencias = tabla - t
#     # Usamos prueba de Wilcoxon de una muestra comparando contra 0
#     stat_wil, p_valor_wil = stats.wilcoxon(diferencias)
#     print(f"\nWilcoxon signed-rank test vs. {t}s:")
#     print(f"  Estadístico W = {stat_wil}, p-valor = {p_valor_wil}")
#     if p_valor_wil < 0.05:
#         print(f"→ Rechazamos H₀: la distribución de t_est no se centra en {t}s (α=0.05).")
#     else:
#         print(f"→ No rechazamos H₀: no hay evidencia estadística de que t_est se desvíe de {t}s (α=0.05).")

# # Dagostino test

# dagostino_test = stats.normaltest(tabla)

# print(f"\nDagostino-Pearson test")
# print(f"  p-valor = {dagostino_test.pvalue}")
# if dagostino_test.pvalue > 0.05:
#     print("→ No rechazamos H₀: no se rechaza la normalidad (parece normal).")
# else:
#     print("→ Rechazamos H₀:  La distribución no es normal.")
