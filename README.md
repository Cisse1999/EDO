# Équations différentielles en Python et simulation avec NetLogo

- [Internat 1978 • Projet complet NetLogo 7.0.4](NetLogo/Internat/) — Comparer les six scénarios de prévention et de capacité de soins. [Lire le rapport](NetLogo/Internat/Rapport.pdf).
- [Travail 1](Travail_1/README.md) — Comparaison d’Euler, de Heun et de RK4 sur quatre modèles. Les équations et paramètres sont regroupés dans [modeles.py](Travail_1/modeles.py).
- [Travail 2](Travail_2.md) — Étude descriptive de la grippe dans un internat anglais en 1978.
- [Simulation NetLogo](NetLogo/README.md) — Ouvrir [Grippe.nlogox](NetLogo/Grippe.nlogox) avec NetLogo 7.0.4, puis cliquer sur **Initialiser** et **Lecture / Pause**.

## Reproduire les résultats

Avec Python 3.10 ou plus récent, lancer depuis la racine du dépôt

```bash
python -m pip install -r Travail_1/requirements.txt
python Travail_1/main.py
python Travail_1/verifier.py
python etude.py
```
