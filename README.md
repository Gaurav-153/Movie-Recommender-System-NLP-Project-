# 🎬 Movie Recommendation System (Content-Based NLP + Flask)

This is a **Content-Based Movie Recommendation System** built using  
**Python, Machine Learning, NLP, and Flask**.

It recommends movies similar to the one you search for by analyzing movie **cast, crew, genre, and overview text** using **NLP** and **Cosine Similarity**.
---

## 🧠 ML & NLP Concepts Used

| Concept | Purpose |
|--------|---------|
| Bag-of-Words (CountVectorizer) | Convert text to numerical vector |
| Text Cleaning & Preprocessing | Prepare movie metadata |
| Cosine Similarity | Measure similarity between movies | NLTK |
| Content-Based Filtering | Recommend similar movies based on content |

---

## 🚀 Features

- 🔎 Search any movie name  
- 🎥 Get top recommended similar movies  
- 🧠 Content-based filtering 
- 🗂 NLP Bag-of-Words + Cosine similarity  
- 🌐 Flask web interface    
- 🎨 Clean UI with Bootstrap  

---

## 🛠️ Tech Stack

| Technology | Usage |
|-----------|-------|
| Python | Core Logic |
| Pandas, NumPy | Data handling |
| NLP | Converting Words To Vectors |
| Scikit-Learn | NLP vectorization & similarity |
| Flask | Web backend |
| HTML, CSS, Bootstrap | Frontend |

---

## 📂 Project Structure

📦 movie-recommender
┣ 📂 templates
┃ ┗ index.html
┣ 📂 static
┃ ┗ styles.css
┣ 📜 app.py
┣ 📜 movie_recommender_system.ipynb
┣ 📜 movies.pkl
┣ 📜 similarity.pkl
┣ 📜 .gitignore
┗ 📜 README.md


---

## ⚙️ Installation

### 1️⃣ Clone repo
```bash
git clone https://github.com/yourusername/movie-recommender-system.git
cd movie-recommender-system
```
### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
### 3️⃣Run App
```bash
python app.py
Open browser:
http://127.0.0.1:5000/
```
