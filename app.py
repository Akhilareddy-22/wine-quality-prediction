import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load trained model
model = joblib.load("models/random_forest_model.pkl")

# App Title
st.set_page_config(page_title="Wine Quality Prediction", layout="wide")
st.title("🍷 Wine Quality Prediction System")

st.write("Enter the wine parameters below and click Predict.")

# Input Fields
fixed_acidity = st.number_input("Fixed Acidity", value=7.4)
volatile_acidity = st.number_input("Volatile Acidity", value=0.7)
citric_acid = st.number_input("Citric Acid", value=0.0)
residual_sugar = st.number_input("Residual Sugar", value=1.9)
chlorides = st.number_input("Chlorides", value=0.076)
free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide", value=11.0)
total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide", value=34.0)
density = st.number_input("Density", value=0.9978)
ph = st.number_input("pH", value=3.51)
sulphates = st.number_input("Sulphates", value=0.56)
alcohol = st.number_input("Alcohol", value=9.4)

# Predict Button
if st.button("Predict Wine Quality"):

    # Create DataFrame
    data = pd.DataFrame({
        'fixed acidity': [fixed_acidity],
        'volatile acidity': [volatile_acidity],
        'citric acid': [citric_acid],
        'residual sugar': [residual_sugar],
        'chlorides': [chlorides],
        'free sulfur dioxide': [free_sulfur_dioxide],
        'total sulfur dioxide': [total_sulfur_dioxide],
        'density': [density],
        'pH': [ph],
        'sulphates': [sulphates],
        'alcohol': [alcohol]
    })

    # Prediction
    prediction = model.predict(data)[0]

    st.success(f"Predicted Wine Quality: {prediction}")

    # Quality Category
    if prediction <= 4:
        st.error("🍷 Quality Category: Poor Quality Wine")
    elif prediction <= 6:
        st.warning("🍷 Quality Category: Good/Average Quality Wine")
    else:
        st.success("🍷 Quality Category: Excellent Quality Wine")

    # Display Input Data
    st.subheader("Input Values")

    st.dataframe(data)

    # Automatic Graph
    st.subheader("Wine Feature Analysis Graph")

    features = [
        "Fixed Acidity",
        "Volatile Acidity",
        "Citric Acid",
        "Residual Sugar",
        "Chlorides",
        "Free Sulfur Dioxide",
        "Total Sulfur Dioxide",
        "Density",
        "pH",
        "Sulphates",
        "Alcohol",  
        "Quality"
    ]

    values = [
        fixed_acidity,
        volatile_acidity,
        citric_acid,
        residual_sugar,
        chlorides,
        free_sulfur_dioxide,
        total_sulfur_dioxide,
        density,
        ph,
        sulphates,
        alcohol,
        prediction
    ]

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.bar(features, values)

    ax.set_title(f"Wine Feature Analysis (Predicted Quality = {prediction})")
    ax.set_xlabel("Wine Features")
    ax.set_ylabel("Values")

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)

    # Summary
    st.subheader("Prediction Summary")

    if prediction <= 4:
        st.write(
            "This wine is predicted to be of poor quality. "
            "The chemical properties indicate a lower-quality wine."
        )
    elif prediction <= 6:
        st.write(
            "This wine is predicted to be of average/good quality. "
            "The chemical properties are within normal ranges."
        )
    else:
        st.write(
            "This wine is predicted to be of excellent quality. "
            "The chemical properties suggest a premium-quality wine."
        )

st.markdown("---")
st.caption("Wine Quality Prediction using Random Forest Machine Learning Model")