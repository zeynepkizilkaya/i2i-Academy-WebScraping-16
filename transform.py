import pandas as pd
from datetime import datetime

def transform_data(books):
    df = pd.DataFrame(books)

    df["price"] = (
    df["price"]
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

    df["availability"] = df["availability"].str.strip()

    df["execution_time"] = datetime.now()

    df = df.dropna()

    return df