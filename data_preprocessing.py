import pandas as pd

df = pd.read_csv("data/wineQT.csv")

print("Missing Values:")
print(df.isnull().sum())

df.dropna(inplace=True)

df.to_csv("data/cleaned_wineQT.csv", index=False)

print("Preprocessing Completed")