
import os
import joblib
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "modelo_appliances.pkl")
artifact = joblib.load(MODEL_PATH)

model = artifact["model"]
scaler = artifact["scaler"]
selected_features = artifact["selected_features"]
feature_columns = artifact["feature_columns"]
scenario = artifact["scenario"]
pca = artifact.get("pca")

# Posición de cada característica seleccionada dentro de las columnas usadas
# para entrenar el StandardScaler (necesario para reutilizar exactamente
# la misma media/desviación por columna que se usó en el entrenamiento).
feature_index = {name: feature_columns.index(name) for name in selected_features}

# Rangos aproximados (mín, máx, valor por defecto) tomados del dataset original,
# usados únicamente para poblar el formulario con valores razonables.
FIELD_INFO = {
    "lights": {"label": "Consumo de iluminación (Wh)", "min": 0, "max": 70, "default": 10},
    "RH_1": {"label": "Humedad - Cocina (%)", "min": 20, "max": 65, "default": 40},
    "RH_2": {"label": "Humedad - Sala (%)", "min": 20, "max": 65, "default": 40},
    "T3": {"label": "Temperatura - Lavandería (°C)", "min": 15, "max": 30, "default": 21},
    "RH_3": {"label": "Humedad - Lavandería (%)", "min": 25, "max": 55, "default": 40},
    "T6": {"label": "Temperatura - Exterior, lado norte (°C)", "min": -6, "max": 28, "default": 8},
    "RH_8": {"label": "Humedad - Cuarto adolescente (%)", "min": 25, "max": 60, "default": 42},
    "RH_out": {"label": "Humedad relativa exterior (%)", "min": 24, "max": 100, "default": 80},
}


def scale_value(name: str, raw_value: float) -> float:
    """Aplica la estandarización (z-score) usando la media/desviación que el
    StandardScaler aprendió para esta columna durante el entrenamiento."""
    idx = feature_index[name]
    mean = scaler.mean_[idx]
    std = scaler.scale_[idx]
    return (raw_value - mean) / std


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error = None
    input_values = {name: FIELD_INFO[name]["default"] for name in selected_features}

    if request.method == "POST":
        try:
            for name in selected_features:
                input_values[name] = float(request.form.get(name))

            scaled_row = [scale_value(name, input_values[name]) for name in selected_features]
            X = np.array(scaled_row).reshape(1, -1)
            pred = model.predict(X)[0]
            prediction = round(float(pred), 1)
        except (TypeError, ValueError):
            error = "Por favor ingresa valores numéricos válidos en todos los campos."

    return render_template(
        "index.html",
        fields=selected_features,
        field_info=FIELD_INFO,
        input_values=input_values,
        prediction=prediction,
        error=error,
        model_name=artifact["model_name"],
        scenario=scenario,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
