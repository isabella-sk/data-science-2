import pandas as pd
import numpy as np

data = {
    "categorie": ["Poetry", "Poetry", "Fiction", "Fiction", "Mystery", "Poetry"],
    "prix": [12.99, 15.50, 25.00, 30.00, 22.50, 9.99]
}

df = pd.DataFrame(data)

print("\nPrix moyen par catégorie :\n", df.groupby("categorie")["prix"].mean())
print("\nPrix médian par catégorie :\n", df.groupby("categorie")["prix"].median())