"""Ajustement descriptif de la courbe des élèves alités."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

base = Path(__file__).parent
y = np.loadtxt(base/"grippe.csv", delimiter=",", skiprows=1, usecols=1)
t = np.arange(len(y))
# Le logarithme d'une gaussienne est un polynôme du second degré.
coef = np.polyfit(t, np.log(y), 2)

def modele(jour):
    return np.exp(np.polyval(coef, jour))

print(coef, modele(t).argmax(), modele(t).max(), abs(y-modele(t)).mean())
fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
grille = np.linspace(0, t[-1], 300)
ax.plot(grille, modele(grille), color="#007970", label="Modèle gaussien")
ax.scatter(t, y, color="#b63917", label="Observations", zorder=3)
ax.set(title="Grippe dans un internat anglais en 1978", xlabel="Jours depuis le premier relevé", ylabel="Élèves alités", xticks=t)
ax.legend()
fig.savefig(base/"grippe.png", dpi=160)
