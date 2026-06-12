from flask import Flask, request, render_template
import pandas as pd
from recommender import content_based_recommend

app = Flask(__name__)
movies = pd.read_csv('data/movies.csv')


@app.route('/', methods=['GET', 'POST'])
def index():
    recommendations = None
    movie_title = ''
    if request.method == 'POST':
        movie_title = request.form['movie']
        content = content_based_recommend(movie_title, movies)
        recommendations = {'content': content}
    return render_template('index.html',
                           recommendations=recommendations,
                           movie_title=movie_title)

if __name__ == '__main__':
    app.run(debug=True)
