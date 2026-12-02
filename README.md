# RoboCachipun

Piedra, papel o tijeras contra una mano robótica: la cámara detecta el gesto de la mano del jugador (MediaPipe), un modelo de red neuronal (TensorFlow/Keras) lo clasifica, y el resultado se envía por puerto serie a un Arduino que mueve la mano robótica (servos vía módulo PCA9685).

## Requisitos

- **Python 3.11** (probado con 3.11.9). No usar Python 3.13+: TensorFlow/MediaPipe no siempre tienen wheels disponibles para versiones tan nuevas.
- Windows con al menos un puerto COM libre (para el Arduino) — el proyecto se desarrolló y probó en Windows.
- Cámara web.
- Arduino con el firmware de [RITA_HANDS/RITA_HANDS.ino](RITA_HANDS/RITA_HANDS.ino) cargado, conectado por USB, controlando los servos de la mano mediante un módulo PCA9685.

## Librerías (`requirements.txt`)

| Librería | Versión | Uso |
|---|---|---|
| numpy | 2.4.4 | Cálculo numérico / vectores de landmarks |
| pandas | 3.0.2 | Carga del dataset de entrenamiento |
| scikit-learn | 1.8.0 | `StandardScaler` y `LabelEncoder` (deben coincidir con la versión usada para generar `scaler.pkl` y `label_encoder.pkl`) |
| tensorflow | 2.21.0 | Carga y ejecución del modelo `gesture_model.keras` (Keras 3) |
| opencv-python | 4.13.0.92 | Captura de cámara y ventana de UI |
| mediapipe | 0.10.35 | Detección de landmarks de la mano (`hand_landmarker.task`) |
| pyserial | 3.5 | Comunicación serie con el Arduino |
| joblib | 1.5.3 | Carga de `scaler.pkl` / `label_encoder.pkl` |

> Las versiones de `scikit-learn` y `tensorflow` están fijadas para que coincidan exactamente con las que se usaron para generar `gesture_model.keras`, `scaler.pkl` y `label_encoder.pkl`. Si se reentrena el modelo con otras versiones, hay que actualizar este archivo junto con los `.pkl`/`.keras`.

## Instalación

```bash
# 1. Crear entorno virtual
python -m venv venv

# 2. Activarlo (Windows)
venv\Scripts\activate

# 3. Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt
```

## Ejecutar el juego

Conectar la cámara y el Arduino (el programa detecta automáticamente el puerto probando COM3, COM4, COM5 y COM6), luego:

```bash
python main.py
```

Controles dentro de la ventana del juego:
- **ENTER**: iniciar partida / continuar a la siguiente ronda.
- **ESC**: salir.

Si no se detecta el Arduino, el juego sigue funcionando en pantalla pero no mueve la mano robótica.

## Otros scripts útiles

```bash
# Probar solo la detección de manos (sin modelo ni Arduino)
python test_vision.py

# Probar el modelo de clasificación de gestos sobre la cámara
python test_ml_model.py

# Recolectar datos nuevos para el dataset (ml/dataset.csv)
python ml/collect_dataset.py

# Reentrenar el modelo de red neuronal
python ml/train_nn_model.py
```

## Estructura del proyecto

```
main.py                 # Punto de entrada del juego
serial_controller.py    # Comunicación con el Arduino
vision/detector.py      # Detección de landmarks con MediaPipe
ml/                      # Dataset, entrenamiento y predicción del modelo
ui/hud.py                # Overlay de texto en la ventana del juego
game/game_manager.py     # Lógica de piedra, papel o tijeras
RITA_HANDS/               # Firmware Arduino de la mano robótica
gesture_model.keras, scaler.pkl, label_encoder.pkl, hand_landmarker.task  # Artefactos del modelo, no regenerar sin actualizar requirements.txt
```

## Nota sobre Docker

Se evaluó containerizar el proyecto, pero se descartó: en Windows, Docker Desktop no tiene acceso directo a la cámara USB ni a los puertos COM del host (corre en una VM WSL2/Hyper-V), que son justamente los dos recursos que necesita esta app en tiempo real. Para desarrollo y ejecución, usar el entorno virtual local como se describe arriba.
