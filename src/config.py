# config.py
import os

# --- Configuration des Chemins ---
DATASET_FILE = "water_quality_dataset.csv"
MODEL_FILE = "water_quality_model.pkl"

# --- Seuils de Qualité de l'Eau (Règles métier pour la simulation) ---
# Une eau est considérée SAINE si elle respecte TOUS ces critères
PH_MIN = 6.5
PH_MAX = 8.0
TEMP_MIN = 20.0  # Degrés Celsius
TEMP_MAX = 30.0
TURBIDITE_MAX = 5.0 # NTU (Nephelometric Turbidity Unit)

# --- Paramètres de Simulation ---
DELAY_SECONDS = 2  # Temps entre chaque lecture de capteur