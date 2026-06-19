import pandas as pd
import os

DATA_PATH = "data/senas_dataset.csv"
BACKUP_PATH = "data/senas_dataset_respaldo.csv"
VALID_LABELS = set(list("ABCDEFGHIJKLMN") + ["Ñ"] + list("OPQRSTUVWXYZ"))

if not os.path.exists(DATA_PATH):
    print("No existe data/senas_dataset.csv")
else:
    df = pd.read_csv(DATA_PATH)
    df.to_csv(BACKUP_PATH, index=False, encoding="utf-8")
    original = len(df)
    df = df[df["label"].isin(VALID_LABELS)]
    df.to_csv(DATA_PATH, index=False, encoding="utf-8")
    print("Dataset limpiado.")
    print("Filas originales:", original)
    print("Filas finales:", len(df))
    print("Respaldo:", BACKUP_PATH)
    #mientras no se borre el respaldo no hay problema, si se borra el respaldo.
