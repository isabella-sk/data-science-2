import numpy as np

pages = [120, 150, 200, 180, 90, 300, 250, 400, 130]

"""print("Moyenne des pages:", np.mean(pages))
print("Médiane des pages:", np.median(pages))
print("Minimum des pages:", np.min(pages))
print("Maximum des pages:", np.max(pages))
print("Écart-type des pages:", np.std(pages))
print("Variance des pages:", np.var(pages))"""

print(f"Le premier quartile des pages : {np.percentile(pages, 25)}")
print(f"La médiane Q2 des pages : {np.percentile(pages, 50)}")
print(f"Le troisième quartile Q3 des pages : {np.percentile(pages, 75)}")
print(f"L'étendue interquartile (IQR) des pages : {np.percentile(pages, 75) - np.percentile(pages, 25)}")