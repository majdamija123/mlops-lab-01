from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_PATH = DATA_DIR / "raw.csv"
PROCESSED_PATH = DATA_DIR / "processed.csv"

REQUIRED_COLUMNS = [
    "tenure_months",
    "num_complaints",
    "avg_session_minutes",
    "plan_type",
    "region",
    "churn",
]


def clean_raw_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Vérifier les colonnes nécessaires
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Colonnes manquantes : {missing_columns}")

    # Supprimer les doublons
    df = df.drop_duplicates()

    # Convertir les colonnes numériques
    numeric_columns = [
        "tenure_months",
        "num_complaints",
        "avg_session_minutes",
        "churn",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="raise")

    # Nettoyer les colonnes catégorielles
    df["plan_type"] = df["plan_type"].astype(str).str.strip().str.lower()
    df["region"] = df["region"].astype(str).str.strip().str.upper()

    return df[REQUIRED_COLUMNS]


def data_quality_checks(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Le dataset est vide.")

    if df.isnull().any().any():
        raise ValueError("Le dataset contient des valeurs manquantes.")

    if not set(df["churn"].unique()).issubset({0, 1}):
        raise ValueError("La colonne churn doit contenir uniquement 0 ou 1.")

    if not set(df["plan_type"].unique()).issubset({"basic", "premium"}):
        raise ValueError("Valeur invalide dans plan_type.")

    if not set(df["region"].unique()).issubset({"NA", "EU", "AF", "AS"}):
        raise ValueError("Valeur invalide dans region.")


def main() -> None:
    print("[INFO] Préparation des données en cours")

    if not RAW_PATH.exists():
        raise FileNotFoundError(
            f"Fichier brut introuvable : {RAW_PATH}. "
            "Exécutez d'abord le script de génération."
        )

    # Préserver le code région NA
    df_raw = pd.read_csv(
        RAW_PATH,
        keep_default_na=False,
        na_values=[""],
    )

    df_clean = clean_raw_data(df_raw)
    data_quality_checks(df_clean)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(PROCESSED_PATH, index=False)

    print(f"[OK] Fichier prétraité généré : {PROCESSED_PATH}")


if __name__ == "__main__":
    main()