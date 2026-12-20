"""Modifier ici les équations et les réglages. Le temps commence à zéro."""
from math import exp, sin, cos

PAS = [0.1, 1, 10]

# Chaque fonction renvoie les dérivées dans l'ordre des valeurs initiales.
def edo(t, x):
    return [x + t]


def cercle(t, x, y):
    return [-y, x]


def populations(t, x, y):
    a, b, c, d = 0.1, 0.02, 0.01, 0.1
    return [a*x - b*x*y, c*x*y - d*y]


def sir(t, S, I, R):
    beta, gamma = 0.18, 0.08
    flux = beta*S*I/(S+I+R)
    return [-flux, flux - gamma*I, gamma*I]


# Si la solution est inconnue, remplacer exacte=lambda ... par exacte=None.
MODELES = {
    "edo": dict(f=edo, initial={"x": 0}, fin=10,
                exacte=lambda t: [exp(t)-t-1]),
    "cercle": dict(f=cercle, initial={"x": 1, "y": 0}, fin=10,
                   exacte=lambda t: [cos(t), sin(t)]),
    "proies": dict(f=populations, initial={"Proies": 20, "Prédateurs": 5},
                   fin=150, positif=True),
    "sir": dict(f=sir, initial={"S": 990, "I": 10, "R": 0},
                fin=120, positif=True),
}
