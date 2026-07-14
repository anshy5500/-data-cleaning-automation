import pandas as pd
from sqlalchemy import create_engine
import os

def load_from_database(connection_string, query):
    engine = create_engine(connection_string)
    df = pd.read_sql(query, engine)
    print(f"Loaded from database. Shape: {df.shape}")
    return df

def load_from_file(file_path, chunk_size=None):
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return None
    
    if chunk_size:
        chunks = pd.read_csv(file_path, chunksize=chunk_size)
        df = pd.concat(chunks, ignore_index=True)
    else:
        df = pd.read_csv(file_path)
    
    print(f"Loaded from file. Shape: {df.shape}")
    return df