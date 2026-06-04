import pandas as pd
import joblib


from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("data/cleaned_wineQT.csv")

X = df.drop(["quality", "Id"], axis=1)
y = df["quality"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("ML Model Accuracy:", accuracy)

joblib.dump(model, "models/random_forest_model.pkl")
#Graph
import matplotlib.pyplot as plt

plt.figure(figsize=(6,4))
plt.hist(df["quality"], bins=10)
plt.title("Wine Quality Distribution")
plt.xlabel("Quality")
plt.ylabel("Count")
plt.savefig("results/graphs/wine_quality_distribution.png")
plt.show()