"""Download and prepare the movie metadata."""
from pathlib import Path

import pandas as pd

URL = "https://raw.githubusercontent.com/rashida048/Datasets/master/movie_dataset.csv"
CACHE = Path(__file__).resolve().parents[1] / "data" / "movies.csv"
TEXT_COLUMNS = ["genres", "keywords", "cast", "director", "overview"]


def load_movies() -> pd.DataFrame:
    if not CACHE.exists():
        CACHE.parent.mkdir(exist_ok=True)
        pd.read_csv(URL).to_csv(CACHE, index=False)
    df = pd.read_csv(CACHE).fillna({c: "" for c in TEXT_COLUMNS})
    year = df["release_date"].astype(str).str[:4]
    df["name"] = df["title"] + " (" + year.where(year.str.isdigit(), "?") + ")"
    df = df.drop_duplicates(subset="name").reset_index(drop=True)
    df["soup"] = df[TEXT_COLUMNS].agg(" ".join, axis=1)
    return df
