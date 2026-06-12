# 🎬 Movie Recommender System

A content-based movie recommendation system that suggests similar movies based on **genre similarity** using **TF-IDF Vectorization** and **Cosine Similarity**. Built with Python and deployed as a Flask web application.

---

## 🎯 Demo

**Input:** `Toy Story (1995)`

**Output:**
- Antz (1998)
- Toy Story 2 (1999)
- Monsters, Inc. (2001)
- Emperor's New Groove, The (2000)
- Shrek the Third (2007)
- Turbo (2013) *(and more...)*

---

## 🧠 How It Works

1. Movie genres are extracted from the MovieLens dataset
2. **TF-IDF Vectorizer** converts genre strings into numerical feature vectors
3. **Cosine Similarity** is computed between all movie vectors
4. Given an input movie, the top 10 most similar movies are returned based on similarity score

**Example:**
```
"Toy Story (1995)" → genres: Animation|Children|Comedy
→ Find all movies with similar genre vectors
→ Return top 10 closest matches
```

---

## 📁 Project Structure

```
movie-recommender/
│
├── data/
│   ├── movies.csv          # Movie titles and genres
│   └── ratings.csv         # User ratings (100K+ ratings)
│
├── templates/
│   └── index.html          # Flask UI template
│
├── recommender.py          # Core recommendation logic
├── app.py                  # Flask web application
├── requirements.txt        # Python dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/ksrikarsai/movie-recommender.git
cd movie-recommender
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the web app**
```bash
python app.py
```

Open `http://localhost:5000` in your browser.

---

## 🔍 How to Use

1. Enter a movie name **exactly** as it appears in the dataset
2. Include the year in brackets — e.g. `Toy Story (1995)`
3. Click **Recommend**
4. Get 10 similar movies instantly

**Sample inputs to try:**
```
Toy Story (1995)
Inception (2010)
The Dark Knight (2008)
Forrest Gump (1994)
```

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Python | Core language |
| Pandas | Data loading and processing |
| NumPy | Numerical operations |
| scikit-learn | TF-IDF Vectorizer, Cosine Similarity |
| Flask | Web application framework |
| Matplotlib | Data exploration and visualization |


---

## 📊 Dataset

**MovieLens Small Dataset**
- ~9,000 movies
- ~100,000 ratings
- 600 users
- Source: [GroupLens Research, University of Minnesota](https://grouplens.org/datasets/movielens/latest/)

> F. Maxwell Harper and Joseph A. Konstan (2015). The MovieLens Datasets: History and Context. ACM Transactions on Interactive Intelligent Systems.

---

## 📦 Requirements

```
pandas
numpy
scikit-learn
flask
matplotlib
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 🏗️ Real-World Application

Content-based filtering is used in production recommendation systems at Netflix, Amazon, and Spotify to suggest items based on feature similarity — this project demonstrates the core algorithm behind those systems.

---

