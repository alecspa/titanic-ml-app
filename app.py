from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import json
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Cargar el modelo
MODEL_PATH = 'models/titanic_model.pkl'
INFO_PATH = 'models/model_info.json'

# Verificar que los modelos existan
if not os.path.exists(MODEL_PATH):
    print("ERROR: El modelo no se encuentra. Ejecuta primero el notebook feature_engineering.ipynb")
else:
    modelo = joblib.load(MODEL_PATH)
    with open(INFO_PATH, 'r') as f:
        model_info = json.load(f)
    print(f"✓ Modelo cargado exitosamente")
    print(f"✓ Precisión del modelo: {model_info['accuracy']:.4f}")

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Endpoint para hacer predicciones
    Espera datos en formato JSON con los atributos del pasajero
    """
    try:
        data = request.json
        
        # Crear el vector de características en el orden correcto
        features = [
            data.get('Pclass', 3),
            data.get('Age', 30),
            data.get('SibSp', 0),
            data.get('Fare', 30),
            data.get('Sex', 0),  # 0: male, 1: female
            data.get('Emb_C', 0),
            data.get('Emb_Q', 0),
            data.get('Emb_S', 0)
        ]
        
        # Hacer predicción
        input_data = np.array([features])
        prediction = modelo.predict(input_data)[0]
        probability = modelo.predict_proba(input_data)[0]
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'survived': 'Sí' if prediction == 1 else 'No',
            'probability_no_survived': float(probability[0]),
            'probability_survived': float(probability[1]),
            'confidence': float(max(probability))
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    """
    Endpoint para obtener información del modelo
    """
    try:
        return jsonify({
            'success': True,
            'accuracy': model_info['accuracy'],
            'model_type': model_info['model_type'],
            'features': model_info['features']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/health', methods=['GET'])
def health():
    """
    Endpoint de salud para verificar que el servidor está funcionando
    """
    return jsonify({
        'status': 'OK',
        'message': 'Servidor disponible'
    })

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Servidor iniciado en http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
