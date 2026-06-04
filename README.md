# 🚢 Titanic Survival Predictor

Un proyecto de Machine Learning que predice la supervivencia de pasajeros del Titanic usando Random Forest y Logistic Regression. Incluye un backend Flask y un frontend minimalista con estilo en azules oscuros.

## 📋 Contenido del Proyecto

```
├── clean.ipynb                    # Notebook de limpieza de datos
├── EDA.ipynb                      # Exploratory Data Analysis
├── feature_engineering.ipynb      # Ingeniería de características y ML
├── app.py                         # Backend Flask
├── index.html                     # Frontend
├── requirements.txt               # Dependencias Python
├── data/
│   ├── titanic.csv               # Dataset original
│   ├── titanic_clean.csv         # Datos limpios
│   └── titanic_feature.csv       # Datos con características
└── models/
    ├── titanic_model.pkl         # Modelo guardado
    └── model_info.json           # Información del modelo
```

## 🚀 Instalación y Ejecución

### Paso 1: Instalar Dependencias

```bash
pip install -r requirements.txt
```

### Paso 2: Entrenar el Modelo

Ejecuta el notebook `feature_engineering.ipynb` en Jupyter:

```bash
jupyter notebook feature_engineering.ipynb
```

O usa VS Code con la extensión de Jupyter para ejecutar todas las celdas.

**Esto generará:**
- `models/titanic_model.pkl` - El modelo entrenado
- `models/model_info.json` - Metadatos del modelo

### Paso 3: Iniciar el Backend

```bash
python app.py
```

El servidor estará disponible en: `http://localhost:5000`

### Paso 4: Abrir el Frontend

1. Abre `index.html` en tu navegador
2. O sirve los archivos con un servidor local:

```bash
python -m http.server 8000
```

Luego accede a `http://localhost:8000/index.html`

## 📊 Características del Proyecto

### Backend (Flask)

**Endpoints disponibles:**

- `POST /api/predict` - Hace una predicción basada en los datos del pasajero
- `GET /api/model-info` - Obtiene información del modelo
- `GET /api/health` - Verifica que el servidor está funcionando

**Ejemplo de request:**

```json
{
    "Pclass": 3,
    "Age": 25,
    "Sex": 0,
    "SibSp": 1,
    "Parch": 0,
    "Fare": 30.5,
    "Embarked_C": 0,
    "Embarked_Q": 0,
    "Embarked_S": 1
}
```

### Frontend

- **Interfaz minimalista** con gradientes de azules oscuros
- **Formulario interactivo** para ingresar datos del pasajero
- **Predicción en tiempo real** con probabilidades
- **Indicadores visuales** de confianza
- **Información del modelo** integrada
- **Responsive design** para dispositivos móviles

## 🎨 Estilo Visual

El frontend utiliza:
- **Paleta de colores:** Azules oscuros (#0a1628 a #3b7dd9)
- **Efectos:** Glassmorphism, gradientes, animaciones suaves
- **Tipografía:** Segoe UI para claridad
- **Componentes:** Cards, inputs mejorados, barras de progreso

## 🤖 Modelos Utilizados

### Random Forest (Modelo seleccionado)
- **Ventajas:** Mejor precisión, maneja bien relaciones no-lineales
- **Parámetros:** 100 estimadores, max_depth=10

### Logistic Regression (Comparación)
- **Ventajas:** Modelo base, interpretable
- **Parámetros:** max_iter=1000

Ambos incluyen `StandardScaler` en el pipeline para normalización.

## 📈 Resultados Esperados

El modelo alcanza una precisión de aproximadamente **80-85%** en el conjunto de prueba (20% del dataset).

## 🛠️ Troubleshooting

### Error: "El modelo no se encuentra"
- Asegúrate de ejecutar todas las celdas del notebook `feature_engineering.ipynb`
- Verifica que la carpeta `models/` exista y contenga `titanic_model.pkl`

### Error: CORS
- El backend incluye CORS habilitado automáticamente
- Si persiste, asegúrate que Flask-CORS está instalado: `pip install flask-cors`

### Error: Puerto en uso
- El backend usa el puerto 5000 por defecto
- Cambia el puerto en `app.py`: `app.run(port=5001)`

## 📝 Estructura de Datos Esperada

| Campo | Tipo | Rango | Descripción |
|-------|------|-------|-------------|
| Pclass | int | 1-3 | Clase de pasajero |
| Age | float | 0-100 | Edad en años |
| Sex | int | 0-1 | 0=Masculino, 1=Femenino |
| SibSp | int | 0-10 | Hermanos/Cónyuge a bordo |
| Parch | int | 0-10 | Padres/Hijos a bordo |
| Fare | float | 0-500+ | Precio del boleto |
| Embarked_C | int | 0-1 | Puerto Cherbourg |
| Embarked_Q | int | 0-1 | Puerto Queenstown |
| Embarked_S | int | 0-1 | Puerto Southampton |

## 🔗 Recursos

- [Dataset Titanic (Kaggle)](https://www.kaggle.com/c/titanic)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Scikit-learn Pipelines](https://scikit-learn.org/stable/modules/compose.html)

## 📄 Licencia

Este proyecto es de propósito educativo.
