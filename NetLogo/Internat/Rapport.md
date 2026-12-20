# Prévention et capacité de soins dans un internat

## 1. Objectif et données

L’épisode de grippe de 1978 en Angleterre concerne 763 élèves, dont 512 ont été malades. Les [14 relevés](grippe.csv) comptent les élèves alités chaque jour. Un élève peut figurer dans plusieurs relevés. Leur somme mesure des journées d’alitement. Les archives ne permettent pas de connaître directement le nombre d’élèves contagieux, la demande de soins ou l’efficacité des mesures.

L’[analyse historique](Travail_2.md) montre un maximum de 298 élèves alités le 27 janvier. La gaussienne ajustée sur les mêmes données atteint son maximum journalier le 29 janvier avec 271 élèves. Son erreur absolue moyenne vaut 21,5 élèves. Cet ajustement descriptif donne un repère distinct de l’expérience SIR.

![Série observée et ajustement](grippe.png)

## 2. Du système différentiel aux agents

Dans le modèle SIR continu, les variations sont données par

$$S'=-bSI/N,\qquad I'=bSI/N-\gamma I,\qquad R'=\gamma I.$$

NetLogo utilise une variante stochastique à pas journalier. Les vaccinés V sont supposés entièrement protégés dès le départ. Ils restent dans la population, avec S + I + R + V = N. Le nombre H de lits pris est inclus dans I. Le compter une seconde fois fausserait le bilan.

Au début du jour, chaque susceptible passe dans I avec la probabilité $1-\exp(-bI/N)$. Chaque infectieux déjà présent passe dans R avec la probabilité gamma. Les tirages précèdent les changements d’état. Ici gamma est une probabilité discrète, ce qui diffère d’un taux continu. Les facteurs de réduction actifs se multiplient. À titre d’exemple, les deux réductions fictives de 20 % et 25 % laissent 60 % du coefficient initial.

Chaque nouvel infectieux tire une seule fois son besoin de soins. Il le conserve jusqu’au retrait. Les lits libérés sont attribués au hasard parmi les demandes en attente. Le déficit journalier vaut max(demande − capacité, 0). Deux élèves qui attendent trois jours représentent six élèves-jours. Le bilan inclut le relevé initial. La fin de vague est le premier jour sans infectieux. Un tiret indique qu’elle reste inconnue à la date affichée.

## 3. Comparaison

Chaque scénario est simulé sur 30 jours avec les graines 1 à 20, soit 31 relevés par essai en incluant le départ. Le tableau donne les moyennes des maxima individuels, des cumuls à J30 et des déficits. La dernière colonne compte les essais avec au moins un infectieux à J30.

| Scénario | Pic moyen | Cas cumulés moyens | Déficit moyen en élèves-jours | Encore actifs sur 20 |
|---|---:|---:|---:|---:|
| Référence | 277,70 | 741,95 | 20,60 | 0 |
| Vaccination | 127,85 | 478,50 | 0,10 | 1 |
| Masques | 220,40 | 711,95 | 7,05 | 0 |
| Isolement | 205,95 | 696,80 | 4,40 | 0 |
| Combinaison | 33,35 | 206,95 | 0 | 11 |
| Cinq lits | 277,70 | 741,95 | 98,40 | 0 |

![Dispersion des résultats sur vingt graines](scenarios.png)

La comparaison la plus directe oppose les capacités de 20 et 5 lits. La pénurie augmente de 77,8 élèves-jours en moyenne. La trajectoire infectieuse reste inchangée car les soins ne modifient ni les contacts ni les retraits dans ce modèle.

La combinaison produit le plus petit pic moyen. Mais 11 essais sont encore actifs au dernier relevé. Les 206,95 cas à J30 constituent un bilan intermédiaire. On ne peut pas en déduire la taille finale de ces vagues.

## 4. Validation et limites

Dans la démonstration de graine 42, le pic vaut 272 infectieux au jour 7. Le dernier infectieux quitte I au jour 17. Les 739 cas cumulés dépassent les 512 malades historiques. Les paramètres n’ont pas été ajustés à cet épisode et les définitions diffèrent.

Le contrôle automatique vérifie les effectifs, la capacité, les cumuls et les extrêmes dont zéro infectieux ou zéro lit. Une graine reproduit une expérience. Les 20 graines illustrent la dispersion due au hasard, sans quantifier l’incertitude sur les hypothèses.

Les contacts sont homogènes. Les zones de l’écran ne décrivent aucune proximité réelle. La protection parfaite, la durée de soins liée au retrait et les effets fixes des mesures sont des simplifications. Les résultats servent à expliquer le fonctionnement du modèle. Ils ne constituent pas une estimation clinique ou une recommandation de santé publique.

## 5. Démonstration orale en trois minutes

1. Montrer les archives et expliquer pourquoi un élève alité peut être compté plusieurs jours.
2. Lancer la référence avec la graine 42. Faire une pause au jour 7 et distinguer infectieux, demande de soins et lits occupés.
3. Rejouer avec cinq lits. Expliquer pourquoi le déficit change alors que le pic reste stable.
4. Montrer le graphique des vingt essais et terminer sur la différence entre le bilan à J30 et la taille finale d’une vague.
