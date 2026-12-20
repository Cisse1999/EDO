# Grippe de 1978 • Simulation NetLogo

**Question.** Comment évoluent les trois groupes du modèle SIR et que peut-on réellement comparer aux archives de l’internat ?

## Démonstration

1. Décompresser le dossier. Dans NetLogo Desktop 7.0.4, ouvrir Grippe.nlogox avec File > Open. Le modèle contient les données nécessaires.
2. Cliquer sur Initialiser puis sur Un jour cinq fois. Au 27 janvier, le relevé atteint 298 alités. Observer le graphique inférieur.
3. Cliquer sur Lecture / Pause pour terminer au jour 13. Le suivi se termine le 4 février même si des agents restent infectieux.
4. Changer la graine, réinitialiser et recommencer. Comparer les pics simulés. Le graphique historique reste identique.

## Règles du modèle

Chaque disque représente un élève. Les positions servent à compter les élèves. Tous partagent la même probabilité de rencontre, indépendamment de leur position. Les états sont mis à jour simultanément une fois par jour.

- Turquoise S, susceptible. La probabilité quotidienne de passer à I vaut 1 − exp(−β I/763).
- Orange I, infectieux. La probabilité quotidienne de passer à R vaut γ.
- Bleu R, retiré. Cet état est définitif dans la simulation.

Le scénario démarre avec 760 susceptibles et 3 infectieux, par hypothèse. Les curseurs β = 1,8 et γ = 0,5 illustrent une dynamique possible. Ces valeurs ne sont pas estimées sur les archives. La graine 42 permet de rejouer le tirage.

## Résultats et limites

| Jour | S | I | R | Alités observés |
|---:|---:|---:|---:|---:|
| 0 | 760 | 3 | 0 | 3 |
| 5 | 601 | 109 | 53 | 298 |
| 7 | 270 | 290 | 203 | 233 |
| 13 | 17 | 28 | 718 | 4 |

Dans cette exécution, le nombre d’infectieux atteint son maximum au jour 7 puis diminue. Le modèle a fait passer 746 agents par I au jour 13, alors que les archives signalent 512 malades sur l’ensemble de l’épisode. Cet écart et la différence entre maladie déclarée et état infectieux limitent l’interprétation du scénario.

Le graphique inférieur applique une gaussienne aux observations. Elle place le maximum deux jours après le pic réel. Le [rapport historique](Travail_2.md) détaille cet ajustement, ses limites et les sources. Les coefficients sont intégrés dans le rapporteur ajustement.

## Reproduction et modifications

Dans Tools > BehaviorSpace, lancer controle avec les réglages initiaux. Comparer les résultats au fichier [resultats.csv](resultats.csv). La somme S + I + R doit rester égale à 763. Dans Code, la procédure go contient les règles de changement d’état. Le rapporteur ajustement contrôle la courbe descriptive. Les données de grippe.csv sont recopiées dans setup pour permettre une ouverture hors ligne. Modifier les deux et recalculer les coefficients si la série change.
