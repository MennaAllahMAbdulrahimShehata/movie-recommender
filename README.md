# Movie Recommender | مرشح الأفلام

Content-based recommendations: pick a movie, get the closest ones by genre, keywords, cast, director and overview (TF-IDF + cosine similarity).

## Data
About 4,800 movies (TMDB metadata) with title, genres, keywords, cast, director, overview and vote average.

## Run it
```bash
pip install -r requirements.txt
python -m src.train
streamlit run app.py
jupyter notebook notebooks/movie_recommender.ipynb
```

## Limitations
No user ratings, so it cannot learn personal taste and has no accuracy metric. New movies need a description to be recommended.

---

<div dir="rtl">

## بالعربي
بتختاري فيلم، فيطلعلك أقرب الأفلام ليه في النوع والقصة والممثلين والمخرج.

**الداتا:** حوالي 4,800 فيلم، ولكل فيلم اسمه ونوعه وكلمات مفتاحية وممثلينه ومخرجه وملخص قصته.

**القيود:** مفيش تقييمات مستخدمين، فمش بيتعلم ذوقك ومفيش رقم دقة.

</div>
