import numpy as np

prix = [51.77, 53.74, 50.10, 47.82, 19.99, 35.50, 12.99, 22.50]
notes = [5, 4, 3, 5, 2, 4, 5, 1]

print("Moyenne des prix:", np.mean(prix))
print("Médiane des prix:", np.median(prix))
print("Minimum des prix:", np.min(prix))
print("Maximum des prix:", np.max(prix))
print("Écart-type des notes:", np.std(notes))
print("Variance des notes:", np.var(notes))