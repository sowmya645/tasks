import os
import pandas as pd


def read_csv_file(folder_path, filename):
    """
    Reads a CSV file safely.
    Raises FileNotFoundError if missing.
    """
    file_path = os.path.join(folder_path, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{filename} not found in {folder_path}")

    return pd.read_csv(file_path)


def ensure_output_folder(folder_path):
    """
    Creates output directory if it doesn't exist.
    """
    os.makedirs(folder_path, exist_ok=True)