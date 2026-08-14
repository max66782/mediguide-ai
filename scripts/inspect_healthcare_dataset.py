import pandas as pd

data = pd.read_csv("datasets/external/Healthcare.csv")

print(data["Disease"].value_counts())