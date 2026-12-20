# Travail 2 — La grippe dans un internat anglais en 1978

**Une courbe en cloche permet-elle de retrouver le jour et la hauteur du pic d’absences pour maladie ?**

## Données

Dans cet internat de 763 élèves, 512 sont tombés malades au cours de l’épisode. Le [fichier de données](grippe.csv) reprend les 14 relevés quotidiens du 22 janvier au 4 février 1978. Chaque relevé compte les élèves alités ce jour-là. Un même élève peut donc apparaître plusieurs jours de suite. Additionner les relevés donnerait des journées d’alitement.

## Modèle choisi

On note $t$ le nombre de jours depuis le 22 janvier et $A(t)$ le nombre estimé d’élèves alités. Pour décrire la montée et la baisse des effectifs, on choisit une courbe gaussienne. Elle correspond à une EDO du premier ordre dont le taux de variation relatif décroît avec le temps.

$$A'(t)=(2at+b)A(t), \qquad A(0)=e^c.$$

En intégrant la dérivée de $\ln A$, on obtient

$$A(t)=\exp(at^2+bt+c).$$

Les 14 effectifs sont positifs. On ajuste donc un polynôme de degré 2 à leurs logarithmes par moindres carrés avec NumPy. On obtient $a=-0,10609$, $b=1,39189$ et $c=1,05803$. Ce choix privilégie les écarts relatifs et donne du poids aux petits effectifs.

## Résultats

![Comparaison des effectifs observés et de la courbe ajustée](grippe.png)

| Indicateur | Observations | Modèle aux dates de relevé |
|---|---:|---:|
| Jour du maximum | 27 janvier | 29 janvier |
| Élèves alités au maximum | 298 | 271 |

Le modèle situe le pic deux jours trop tard et le sous-estime de 27 élèves. Sur les 14 jours, l’écart absolu moyen atteint 21,5 élèves. Ces erreurs sont calculées sur les données qui ont servi à ajuster le modèle.

La symétrie imposée par la gaussienne limite sa précision. Les effectifs passent de 76 à 298 en deux jours, puis restent au-dessus de 76 pendant quatre jours après le pic. La courbe décrit la vague générale mais reproduit mal cette montée rapide.

## Lien avec le premier travail

Le modèle SIR du [premier travail](Travail_1/README.md) distingue les personnes susceptibles, infectieuses et retirées. Les relevés disponibles mesurent l’alitement. Assimiler tous les élèves alités aux élèves infectieux demanderait une hypothèse supplémentaire. Cette étude descriptive porte directement sur la quantité mesurée.

## Reproduire les calculs

Depuis le dossier du dépôt, exécuter les commandes suivantes.

```bash
python -m pip install -r Travail_1/requirements.txt
python etude.py
```

Le [script Python](etude.py) lit le CSV local, affiche les coefficients, le jour du pic compté depuis zéro, son effectif et l’erreur moyenne, puis recrée le graphique.

## Sources

- [British Medical Journal, *Influenza in a boarding school*, 1978, p. 578](https://pmc.ncbi.nlm.nih.gov/articles/PMC1603269/).
- [Documentation du jeu de données outbreaks](https://github.com/reconhub/outbreaks/blob/master/man/influenza_england_1978_school.Rd) et [fichier R utilisé](https://github.com/reconhub/outbreaks/blob/master/data/influenza_england_1978_school.RData). Les colonnes retenues sont date et in_bed. Les valeurs publiées peuvent varier légèrement selon la transcription du graphique original.
