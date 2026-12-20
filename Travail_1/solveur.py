import numpy as np


def euler(f, t, u, h):
    return u + h*f(t, u)


def heun(f, t, u, h):
    k1 = f(t, u)
    k2 = f(t+h, u+h*k1)
    return u + h*(k1+k2)/2


def rk4(f, t, u, h):
    k1 = f(t, u)
    k2 = f(t+h/2, u+h*k1/2)
    k3 = f(t+h/2, u+h*k2/2)
    k4 = f(t+h, u+h*k3)
    return u + h*(k1+2*k2+2*k3+k4)/6


METHODES = {"Euler": euler, "RK2": heun, "RK4": rk4}


def simuler(modele, methode, h):
    fin = modele["fin"]
    if not (h > 0 and fin > 0 and np.isfinite([h, fin]).all()):
        raise ValueError("Le pas et le temps final doivent être positifs et finis.")
    u = np.array(list(modele["initial"].values()), dtype=float)

    def pente(t, etat):
        v = np.asarray(modele["f"](t, *etat), dtype=float)
        if v.shape != etat.shape:
            raise ValueError("Prévoir une dérivée par variable.")
        return v

    temps, valeurs = [0.0], [u]
    statut = "OK"
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        for n in range(1, int(np.ceil(fin/h))+1):
            t = temps[-1]
            suivant = min(n*h, fin)
            if suivant <= t:
                break
            try:
                u = methode(pente, t, u, suivant-t)
                if not np.isfinite(u).all():
                    raise FloatingPointError
            except ArithmeticError:
                statut = f"Arrêt avant t={suivant:g} (erreur numérique)"
                break
            temps.append(suivant)
            valeurs.append(u)
            if modele.get("positif") and min(u) < 0:
                statut = f"Arrêt à t={suivant:g} (effectif négatif)"
                break
    return np.array(temps), np.array(valeurs), statut
