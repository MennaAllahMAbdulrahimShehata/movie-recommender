"""Streamlit demo:  streamlit run app.py"""
import streamlit as st

from src.train import recommend, train
from src.ui import pick_language

TEXT = {
    "English": {"title": "Movie recommender",
                "warning": "Suggestions are based on story, cast and genre, not on your ratings.",
                "pick": "Pick a movie you like", "count": "How many suggestions?",
                "columns": ["Movie", "Genres", "Average vote", "Similarity"]},
    "العربية": {"title": "مرشح الأفلام",
                "warning": "الترشيحات مبنية على القصة والممثلين والنوع، وليس على تقييماتك.",
                "pick": "اختر فيلمًا تحبه", "count": "كم ترشيحًا تريد؟",
                "columns": ["الفيلم", "النوع", "متوسط التقييم", "درجة التشابه"]},
}


@st.cache_resource
def get_model():
    return train()


t = pick_language(TEXT, "🎬")
movies, matrix = get_model()
names = sorted(movies["name"])
choice = st.selectbox(t["pick"], names, index=names.index("Avatar (2009)"))
count = st.slider(t["count"], 3, 10, 5)
result = recommend(movies, matrix, choice, count)
result.columns = t["columns"]
st.dataframe(result, hide_index=True)
