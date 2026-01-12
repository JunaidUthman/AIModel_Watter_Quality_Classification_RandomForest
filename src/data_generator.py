import pandas as pd
import random
import config

def generate_dataset(num_samples=2000):
    data = []
    print(f"Génération de {num_samples} échantillons équilibrés...")
    
    for i in range(num_samples):
        # Pour la moitié des données, on génère de l'eau SAINE (label 1)
        if i % 2 == 0:
            ph = round(random.uniform(config.PH_MIN, config.PH_MAX), 2)
            temp = round(random.uniform(config.TEMP_MIN, config.TEMP_MAX), 2)
            turb = round(random.uniform(0, config.TURBIDITE_MAX), 2)
            quality = 1
            
        # Pour l'autre moitié, on génère de l'eau POLLUÉE (label 0)
        else:
            # On force au moins un paramètre à être mauvais
            choice = random.choice(['bad_ph', 'bad_temp', 'bad_turb'])
            
            if choice == 'bad_ph':
                # pH soit trop bas, soit trop haut
                ph = round(random.choice([random.uniform(0, config.PH_MIN - 0.1), random.uniform(config.PH_MAX + 0.1, 14)]), 2)
                temp = round(random.uniform(15, 35), 2)
                turb = round(random.uniform(0, 10), 2)
            elif choice == 'bad_temp':
                ph = round(random.uniform(6.5, 8.0), 2)
                # Temp soit trop froide, soit trop chaude
                temp = round(random.choice([random.uniform(0, config.TEMP_MIN - 0.1), random.uniform(config.TEMP_MAX + 0.1, 40)]), 2)
                turb = round(random.uniform(0, 10), 2)
            else: # bad_turb
                ph = round(random.uniform(6.5, 8.0), 2)
                temp = round(random.uniform(20, 30), 2)
                turb = round(random.uniform(config.TURBIDITE_MAX + 0.1, 50), 2)
            
            quality = 0

        data.append({
            "ph": ph,
            "temperature": temp,
            "turbidite": turb,
            "label": quality
        })

    df = pd.DataFrame(data)
    # Mélanger les données pour ne pas avoir tout les sains puis tous les pollués
    df = df.sample(frac=1).reset_index(drop=True)
    
    df.to_csv(config.DATASET_FILE, index=False)
    print(f"Dataset sauvegardé dans '{config.DATASET_FILE}'")
    print("Répartition des classes :")
    print(df['label'].value_counts())

if __name__ == "__main__":
    generate_dataset()