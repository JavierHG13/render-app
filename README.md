# Despliegue en Render — Appliances Energy Prediction

## Archivos incluidos
- `app.py` — aplicación Flask (carga el modelo y expone el formulario + predicción).
- `model/modelo_appliances.pkl` — modelo final (Random Forest) ya entrenado, junto con el
  StandardScaler y las características seleccionadas.
- `requirements.txt` — dependencias de Python.
- `templates/index.html` — formulario web.

## Pasos para desplegar en Render

1. **Sube esta carpeta a un repositorio de GitHub** (puede ser un repo nuevo, p. ej.
   `appliances-energy-app`). Asegúrate de incluir `app.py`, `requirements.txt`,
   `templates/index.html` y `model/modelo_appliances.pkl`.

2. **Crea un nuevo "Web Service" en Render** (https://dashboard.render.com):
   - Conecta tu repositorio de GitHub.
   - **Runtime:** Python 3.
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Plan:** Free está bien para una demo de proyecto escolar.

3. **Espera el despliegue.** Render mostrará una URL pública del tipo
   `https://appliances-energy-app.onrender.com`.

4. **Prueba el formulario** ingresando valores para las 8 variables seleccionadas
   (consumo de iluminación, humedades de varias habitaciones, temperatura de
   lavandería y temperatura exterior). El resultado mostrará el consumo de
   electrodomésticos estimado en Wh.

5. **Toma capturas de pantalla** del panel de Render (servicio activo) y del
   formulario con una predicción de ejemplo, y agrégalas a la sección 11
   ("Evidencias") del documento Word, junto con la URL final en la portada.

## Probar localmente antes de desplegar (opcional)

```bash
pip install -r requirements.txt
python app.py
```

Abre `http://localhost:5000` en el navegador.
