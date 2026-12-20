import argparse
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from modeles import MODELES, PAS
from solveur import METHODES, simuler

DOSSIER = Path(__file__).parent / "resultats"


def produire(nom):
    m = MODELES[nom]
    noms = list(m["initial"])
    ref = m.get("exacte")
    dossier = DOSSIER / nom
    dossier.mkdir(parents=True, exist_ok=True)
    bilan = []
    for h in PAS:
        fig, axes = plt.subplots(1, 3, figsize=(14, 4.6), layout="constrained")
        fig.suptitle(f"{nom.upper()}   /   Pas de temps {h:g}", weight="bold", fontsize=16)
        for ax, (titre, methode) in zip(axes, METHODES.items()):
            t, u, statut = simuler(m, methode, h)
            colonnes = ["t"] + noms
            donnees = [t, u]
            erreur = ""
            if ref:
                exact = np.array([ref(s) for s in t])
                if exact.shape != u.shape or not np.allclose(exact[0], u[0]):
                    raise ValueError("Vérifier la solution exacte et les valeurs initiales.")
                ecarts = abs(u-exact)
                erreur = ecarts.max()
                donnees.extend([exact, ecarts])
                colonnes += [p+x for p in ("exact_", "erreur_") for x in noms]
                grille = np.linspace(0, m["fin"], 501)
                courbe = np.array([ref(s) for s in grille])
            bilan.append([h, titre, t[-1], erreur, statut])
            np.savetxt(dossier/f"{titre}_{h:g}.csv", np.column_stack(donnees),
                       delimiter=";", header=";".join(colonnes), comments="", fmt="%.16g")
            for j, variable in enumerate(noms):
                couleur = ["#007875", "#cf531c", "#5348af"][j%3]
                ax.plot(t, u[:, j], color=couleur, label=variable,
                        marker="o" if len(t)<=20 else None, markersize=4)
                if ref:
                    ax.plot(grille, courbe[:, j], "--", color=couleur, alpha=.7,
                            label=variable+" exact")
            ax.set_title(titre, weight="bold")
            ax.set_xlabel("Temps" if statut=="OK" else statut,
                          color="black" if statut=="OK" else "crimson")
            ax.set_xlim(0, m["fin"])
            ax.grid(alpha=.2)
            ax.legend(fontsize=8)
        fig.savefig(dossier/f"pas_{h:g}.png", dpi=135)
        plt.close(fig)
    with (dossier/"bilan.csv").open("w", encoding="utf-8-sig", newline="") as fichier:
        table = csv.writer(fichier, delimiter=";")
        table.writerow(["Pas", "Méthode", "Dernier temps", "Erreur absolue maximale", "Statut"])
        table.writerows(bilan)
    print(dossier)
    for ligne in bilan:
        if ligne[-1] != "OK":
            print(*ligne)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Comparer Euler, Heun et RK4")
    parser.add_argument("modele", nargs="?", choices=list(MODELES))
    choix = parser.parse_args().modele
    for nom in ([choix] if choix else MODELES):
        produire(nom)
