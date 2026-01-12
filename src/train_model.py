# train_model.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import config
import os

def train():
    if not os.path.exists(config.DATASET_FILE):
        print(f"Erreur : Le fichier {config.DATASET_FILE} n'existe pas. Lancez data_generator.py d'abord.")
        return

    # 1. Chargement des données
    df = pd.read_csv(config.DATASET_FILE)
    
    # Séparation Features (X) et Cible (y)
    X = df[['ph', 'temperature', 'turbidite']]
    y = df['label']

    # 2. Séparation Entraînement / Test (80% / 20%)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 3. Création et entraînement du modèle
    print("Entraînement du modèle en cours...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 4. Évaluation
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"--> Précision du modèle : {accuracy * 100:.2f}%")
    print("\nRapport de classification :")
    print(classification_report(y_test, y_pred))

    # 5. Sauvegarde
    joblib.dump(model, config.MODEL_FILE)
    print(f"Modèle sauvegardé sous '{config.MODEL_FILE}'")

if __name__ == "__main__":
    train()