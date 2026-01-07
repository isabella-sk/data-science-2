"""
4-probabilites.exo-1
Probabilité empirique (fréquences)

Estimer une probabilité à partir de données observées.

Travail : 
1/ Calculer la probabilité empirique qu’un livre soit disponible.
2/ Calculer la probabilité empirique qu’un livre soit indisponible.
3/ Vérifier que la somme des deux probabilités vaut 1.
"""

import numpy as np
from scipy.stats import binom

disponibilite = np.array([1, 1, 0, 1, 0, 1, 1, 0, 1, 1])  
# 1=disponible, 0=indisponible

p = np.mean(disponibilite)
print(f"Probabilité empirique qu'un livre soit disponible : {p:.2f} soit {p * 100:.1f}%")

q = 1 - p
print(f"Probabilité empirique qu'un livre soit indisponible : {q:.2f} soit {q * 100:.1f}%")

print(f"Vérification que la somme des deux probabilités vaut 1 : {p + q:.2f} soit {(p + q) * 100:.1f}%")