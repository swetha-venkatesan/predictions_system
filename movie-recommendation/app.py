from flask import Flask, render_template, request
import pandas as pd
from recommendations import get_recommendations

app = Flask(__name__)
movies= pd.read_csv(r'dataset/tmdb_5000_movies.csv')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    movie = request.form.get('movie')
    recommendations = get_recommendations(movie,movies)
    return render_template('index.html', recommendations=recommendations, movie=movie)
    
if __name__ == '__main__':
    app.run(debug=True)
