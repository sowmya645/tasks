import pandas as pd

def process_file(file_path):
    total = 0
    count = 0

    for chunk in pd.read_csv(file_path, chunksize=1000):
        chunk = chunk.drop_duplicates()
        chunk = chunk.replace("", pd.NA)
        chunk = chunk.dropna()

        total += chunk.select_dtypes(include='number').sum().sum()
        count += len(chunk)

    return total, count