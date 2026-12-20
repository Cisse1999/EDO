# Équations différentielles en Python

Depuis le dossier décompressé, avec Python 3.10 ou plus récent, lancer

    python -m pip install -r requirements.txt
    python main.py

Pour un seul modèle, utiliser par exemple `python main.py cercle`. Les autres noms sont `edo`, `proies` et `sir`. La commande `python verifier.py` teste les exemples d’origine avant modification.

## Changer une équation

Dans modeles.py, remplacer la fonction edo par

```python
def edo(t, x):
    return [-2*x]
```

Dans MODELES, remplacer toute l’entrée "edo" par

```python
    "edo": dict(f=edo, initial={"x": 1}, fin=10, exacte=lambda t: [exp(-2*t)]),
```

Enregistrer et relancer `python main.py edo`. Si la solution est inconnue, écrire `exacte=None`. Pour garder les deux versions, donner un nouveau nom à la fonction et à la clé du dictionnaire, puis adapter f. Chaque fonction reçoit t puis les variables dans l’ordre du dictionnaire initial. Elle renvoie une liste de dérivées dans ce même ordre. Utiliser ** pour les puissances. Le dernier pas est raccourci si nécessaire.

## Lire les résultats

Chaque dossier contient trois graphiques, neuf tableaux CSV et un bilan. Le bilan mesure la plus grande erreur absolue sur tous les instants calculés et toutes les composantes si une solution exacte est fournie. OK indique que le calcul a atteint la fin. Il ne garantit pas la précision.

Les deux premiers exercices suivent les photos. Les durées et les coefficients des deux derniers exemples sont des choix pédagogiques. RK2 utilise Heun. Les traits entre les points servent de repères visuels. Avec un pas de 10 sur [0,10], il n’y a qu’une itération.

Pour le cercle, comparer x²+y² à 1. Pour le SIR, vérifier S+I+R. Pour les populations, positif=True interrompt le calcul au premier effectif négatif en conservant la ligne fautive. Sur l’exemple proies avec RK2 et un pas de 10, cette anomalie à t=130 montre pourquoi il faut réduire le pas.
