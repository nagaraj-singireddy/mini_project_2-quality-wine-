
from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load trained ML model
MODEL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Mini_project_2.pkl"
)

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Model input features (exact order)
features = [
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol"
]

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        values = []

        for feature in features:
            value = request.form.get(feature)

            if value is None or value.strip() == "":
                raise ValueError(f"Please enter {feature}.")

            number = float(value)

            if not pd.notna(number):
                raise ValueError(f"Invalid value for {feature}.")

            values.append(number)

        # Convert input into DataFrame
        input_data = pd.DataFrame(
            [values],
            columns=features
        )

        # Prediction
        prediction = model.predict(input_data)[0]

        return render_template(
            "index.html",
            prediction=str(prediction),
            success=True
        )

    except ValueError as error:
        return render_template(
            "index.html",
            error=str(error)
        )

    except Exception:
        return render_template(
            "index.html",
            error="Something went wrong. Please check your input values."
        )


if __name__ == "__main__":
    app.run(debug=True)
