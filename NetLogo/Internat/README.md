# Internat 1978 • Simulation et capacité de soins

**Quelle différence y a-t-il entre prévenir des infections et augmenter le nombre de lits disponibles ?** Ce projet étudie les deux questions dans un internat fictif de 763 élèves. Les archives de 1978 servent à une étude descriptive séparée.

## Démarrage en deux minutes

1. Dans NetLogo Desktop 7.0.4, ouvrir [Internat.nlogox](Internat.nlogox). Le fichier fonctionne seul, hors ligne.
2. Choisir Reference, cliquer sur **Initialiser**, puis sur **Un jour** pour avancer ou **Lecture / Pause** pour dérouler les 30 jours.
3. Noter le pic, le jour du pic et le déficit cumulé. Choisir Lits limites, réinitialiser et rejouer avec la même graine.
4. Essayer Combinaison puis Libre. Réinitialiser après chaque modification, y compris pour revenir à la référence.

Les boutons sont en haut. À gauche se trouvent les paramètres. Au centre, chaque disque représente un élève. Les élèves susceptibles sont verts, les vaccinés protégés violets et les retirés bleus. Les infectieux au repos sont orange et ceux en infirmerie jaunes. Les positions changent pour illustrer les états. Des disques peuvent se superposer, les compteurs donnent les effectifs exacts.

Les graphiques de droite suivent la population, puis les lits. Le troisième présente uniquement les archives et leur ajustement. Il s'arrête au jour 13. Le jour 0 correspond au 22 janvier pour les archives. Le scénario simulé dispose de son propre calendrier.

## Paramètres et scénarios

| Curseur | Défaut | Interprétation |
|---|---:|---|
| population, initiaux | 763, 3 | Effectif et infectieux de départ |
| jours, graine | 30, 42 | Horizon et répétition des tirages |
| beta, gamma | 1,8 et 0,5 | Coefficient de transmission et probabilité quotidienne de retrait |
| vaccin-pct | 30 | Part des non-infectieux initialement protégée |
| masque-pct, isolement-pct | 20, 25 | Réductions supposées du coefficient, en % |
| soins-pct | 10 | Probabilité qu’un infectieux demande un lit |
| lits | 20 | Capacité, sauf dans Lits limites qui impose 5 |

Reference désactive la prévention. Vaccination, Masques et Isolement activent chacun le curseur correspondant. Combinaison et Libre utilisent les trois valeurs affichées. Libre sert à construire une variante en mettant les mesures inutilisées à zéro. Combinaison et Libre donnent donc le même résultat à réglages identiques. Les valeurs sont des hypothèses de cours.

## Documents

- [Rapport de simulation et trame de soutenance](Rapport.pdf)
- [Étude historique et références](Travail_2.md)
- [Données observées](grippe.csv) et [exécution de démonstration](demonstration.csv)
- [120 simulations](comparaison.csv) et [16 cas limites](limites.csv)

## Reproduire les contrôles

Dans Tools > BehaviorSpace, utiliser les expériences demonstration, comparaison et limites avec les réglages initiaux. Choisir une sortie Table et garder les mesures à chaque étape. Les fichiers fournis omettent les six lignes de métadonnées. Le script de vérification accepte les deux formats.

Pour refaire les contrôles dans ce dossier, lancer `python verifier.py`. Pour recréer la figure, installer NumPy et Matplotlib puis lancer `python graphique.py`. Python est facultatif pour utiliser NetLogo.

Pour changer les équations, modifier la procédure go dans l’onglet Code. setup configure les scénarios, mesurer affecte les lits et contrôle les effectifs. Les 14 relevés sont intégrés dans archives. Le rapporteur ajustement contient les coefficients de la courbe historique.
