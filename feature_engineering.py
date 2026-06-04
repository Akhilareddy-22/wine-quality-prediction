import pandas as pd

df = pd.read_csv("data/cleaned_winequality.csv")

X = df.drop("quality", axis=1)
y = df["quality"]

print("Features:")
print(X.columns)

print("Target Variable:")
print(y.name)