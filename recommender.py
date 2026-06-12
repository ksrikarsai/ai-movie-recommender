import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def content_based_recommend(movie_title, movies_df, top_n=10):
    # TF-IDF on genres
    tfidf = TfidfVectorizer(token_pattern=r"[^|]+")
    tfidf_matrix = tfidf.fit_transform(movies_df['genres'])
    
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    # Find movie index
    indices = pd.Series(movies_df.index, index=movies_df['title'])
    idx = indices[movie_title]
    
    # Get similarity scores
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]
    
    movie_indices = [i[0] for i in sim_scores]
    return movies_df['title'].iloc[movie_indices].tolist()