"""Content-based recommender: TF-IDF vectors compared with cosine similarity.

Run from the project root:  python -m src.train
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from .data import load_movies


def train() -> tuple:
    movies = load_movies()
    matrix = TfidfVectorizer(stop_words="english", min_df=2).fit_transform(movies["soup"])
    return movies, matrix


def recommend(movies, matrix, name: str, n: int = 5):
    """Return the n movies whose description is closest to `name`."""
    i = movies.index[movies["name"] == name][0]
    scores = linear_kernel(matrix[i], matrix).ravel()  # cosine: rows are unit length
    order = [j for j in scores.argsort()[::-1] if j != i][:n]
    return movies.loc[order, ["name", "genres", "vote_average"]].assign(similarity=scores[order])


def main() -> None:
    movies, matrix = train()
    for name in ["Avatar (2009)", "The Dark Knight Rises (2012)", "Toy Story (1995)"]:
        print(f"\n{name}\n{recommend(movies, matrix, name).to_string(index=False)}")


if __name__ == "__main__":
    main()
