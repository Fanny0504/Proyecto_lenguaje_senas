import os
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

DATA_PATH = "data/senas_dataset.csv"
MODEL_PATH = "models/modelo_senas.pkl"
ENCODER_PATH = "models/label_encoder.pkl"
VALID_LABELS = set(list("ABCDEFGHIJKLMN") + ["Ñ"] + list("OPQRSTUVWXYZ"))

def main():
    if not os.path.exists(DATA_PATH):
        print("No existe data/senas_dataset.csv")
        return

    os.makedirs("models", exist_ok=True)
    os.makedirs("evidencias", exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    df = df[df["label"].isin(VALID_LABELS)]

    if df.empty:
        print("No hay datos válidos del abecedario.")
        return

    print("Muestras por letra:")
    print(df["label"].value_counts().sort_index())

    if df["label"].nunique() < 2:
        print("Necesitas al menos 2 letras para entrenar.")
        return

    if df["label"].value_counts().min() < 2:
        print("Cada letra debe tener mínimo 2 muestras.")
        return
#con 2 muestras por letra, el modelo no va a ser muy bueno, pero al menos se podrá entrenar y probar. 
    X = df.drop("label", axis=1)
    y = df["label"]

    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.25, random_state=42, stratify=y_encoded
    )

    model = MLPClassifier(hidden_layer_sizes=(256, 128, 64), activation="relu",
                          solver="adam", max_iter=1000, random_state=42)

    print("\nEntrenando modelo del abecedario...")
    model.fit(X_train, y_train)
#si se entreno y funciono no le muevas, ya quedo bien, no se que mas hacerle para mejorar el modelo.
    y_pred = model.predict(X_test)
    print("\nExactitud:", round(accuracy_score(y_test, y_pred), 4))
    print(classification_report(y_test, y_pred, target_names=encoder.classes_))

    joblib.dump(model, MODEL_PATH)
    joblib.dump(encoder, ENCODER_PATH)

    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred, display_labels=encoder.classes_, xticks_rotation=90
    )
    plt.title("Matriz de confusión - Abecedario")
    plt.tight_layout()
    plt.savefig("evidencias/matriz_confusion.png", dpi=200)
    plt.show()

    print("\nModelo guardado correctamente.")
#ya se fuardo es lo bueno.
if __name__ == "__main__":
    main()
