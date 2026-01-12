# simulation.py
import time
import random
import joblib
import pandas as pd
import config
import os
import sys

# Chargement du modèle IA
if not os.path.exists(config.MODEL_FILE):
    print(f"Erreur : Modèle '{config.MODEL_FILE}' introuvable. Lancez train_model.py d'abord.")
    sys.exit(1)

model = joblib.load(config.MODEL_FILE)

def get_simulated_sensor_data():
    """
    Simule les capteurs.
    - 90% du temps : Génère des valeurs STRICTEMENT dans les seuils (Saine).
    - 10% du temps : Génère une anomalie (Polluée).
    """
    # Probabilité d'avoir une eau saine (0.9 = 90%)
    PROBABILITE_EAU_SAINE = 0.9

    if random.random() < PROBABILITE_EAU_SAINE:
        # --- CAS EAU SAINE ---
        # On génère des valeurs strictement à l'intérieur des bornes de sécurité
        # On ajoute une petite marge (0.1) pour ne pas être pile sur la limite
        ph = round(random.uniform(config.PH_MIN + 0.1, config.PH_MAX - 0.1), 2)
        temp = round(random.uniform(config.TEMP_MIN + 1, config.TEMP_MAX - 1), 2)
        turb = round(random.uniform(0, config.TURBIDITE_MAX - 0.5), 2)
    else:
        # --- CAS EAU POLLUÉE ---
        # On force aléatoirement un des paramètres à être hors normes
        probleme = random.choice(['ph', 'temp', 'turb'])
        
        # Valeurs par défaut (saines)
        ph = round(random.uniform(config.PH_MIN, config.PH_MAX), 2)
        temp = round(random.uniform(config.TEMP_MIN, config.TEMP_MAX), 2)
        turb = round(random.uniform(0, config.TURBIDITE_MAX), 2)

        if probleme == 'ph':
            # pH acide (< 6.5) ou basique (> 8.0)
            ph = round(random.choice([random.uniform(4.0, config.PH_MIN - 0.5), random.uniform(config.PH_MAX + 0.5, 10.0)]), 2)
        elif probleme == 'temp':
            # Trop froid ou trop chaud
            temp = round(random.choice([random.uniform(10.0, config.TEMP_MIN - 2), random.uniform(config.TEMP_MAX + 2, 40.0)]), 2)
        elif probleme == 'turb':
            # Eau trouble
            turb = round(random.uniform(config.TURBIDITE_MAX + 2, 20.0), 2)
            
    return [ph, temp, turb]

def main():
    print("--- Démarrage de la Simulation IoT ---")
    print(f"Critères de qualité (Config): pH[{config.PH_MIN}-{config.PH_MAX}], Temp[{config.TEMP_MIN}-{config.TEMP_MAX}], Turb[<{config.TURBIDITE_MAX}]")
    print("Appuyez sur CTRL+C pour arrêter.\n")

    try:
        while True:
            # 1. Acquisition
            raw_data = get_simulated_sensor_data()
            
            # 2. Formatage pour l'IA (DataFrame pour éviter le Warning)
            input_df = pd.DataFrame([raw_data], columns=['ph', 'temperature', 'turbidite'])
            
            # 3. Prédiction IA
            prediction = model.predict(input_df)[0]
            
            # 4. Affichage
            ph, temp, turb = raw_data
            
            if prediction == 1:
                status = "✅ SAINE"
                color_code = "\033[92m" # Vert pour le terminal
            else:
                status = "⚠️ POLLUÉE"
                color_code = "\033[91m" # Rouge pour le terminal
            
            reset_code = "\033[0m" # Reset couleur

            print(f"{color_code}[Capteurs] pH: {ph:<5} | Temp: {temp:<5}°C | Turb: {turb:<5} NTU  ==>  Diagnostic: {status}{reset_code}")
            
            time.sleep(config.DELAY_SECONDS)

    except KeyboardInterrupt:
        print("\nArrêt de la simulation.")

if __name__ == "__main__":
    main()