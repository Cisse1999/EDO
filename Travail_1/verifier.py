import numpy as np
from modeles import MODELES, PAS
from solveur import simuler, METHODES, rk4

for nom in ("edo", "cercle"):
    m = MODELES[nom]
    erreurs = []
    for methode in METHODES.values():
        t, u, statut = simuler(m, methode, 0.1)
        assert statut == "OK"
        erreurs.append(abs(u[10]-m["exacte"](1)).max())
    assert erreurs[0] > erreurs[1] > erreurs[2]
    assert erreurs[2] < 3e-6
    print(nom, "erreurs à t=1", erreurs)

for h in PAS:
    for methode in METHODES.values():
        t, u, statut = simuler(MODELES["sir"], methode, h)
        np.testing.assert_allclose(u.sum(axis=1), 1000, atol=1e-8, rtol=0)

autre = dict(f=lambda t, x: [-2*x], initial={"x": 1}, fin=1)
t, u, statut = simuler(autre, rk4, 0.03)
assert t[-1] == 1 and abs(u[-1, 0]-np.exp(-2)) < 1e-7
print("Vérifications réussies sur les exemples fournis.")
