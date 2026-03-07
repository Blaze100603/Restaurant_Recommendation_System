# IMDB Movie Recommendation System Using Storylines

## Project Overview

The **IMDB Movie Recommendation System Using Storylines** is a data-driven application that recommends movies based on storyline similarity. The system extracts movie data from IMDb for the year 2024 using Selenium and processes the storyline text using Natural Language Processing (NLP) techniques.

The processed data is converted into numerical representations using **TF-IDF or Count Vectorizer**, and **Cosine Similarity** is used to determine the similarity between movie storylines.

An interactive **Streamlit web application** allows users to input a storyline and receive the **top 5 recommended movies** with similar plots.

---

## Domain

Entertainment / Data Analytics / Recommender Systems

---

## Skills Gained

* Python Programming
* Selenium Web Scraping
* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Cosine Similarity
* Machine Learning Concepts
* Data Cleaning and Preprocessing
* Data Analysis with Pandas
* Data Visualization
* Streamlit Web Application Development
* GitHub Project Management

---

## Problem Statement

The project aims to build a recommendation system that suggests movies based on storyline similarity.

Movie data such as **movie names and storylines** will be scraped from IMDb for 2024 using Selenium. The storyline text will then be cleaned and processed using NLP techniques.

The processed text will be converted into numerical vectors using **TF-IDF or Count Vectorizer**, and similarity between movies will be calculated using **Cosine Similarity**.

A **Streamlit application** will allow users to input a storyline and receive the **top five most similar movies**.

---

## Business Use Cases

### Movie Recommendation

Users can input a storyline and the system will recommend the most similar movies based on storyline similarity.

### Entertainment Suggestions

The system provides personalized movie recommendations based on users' story preferences.

---

# Project Workflow

## 1. Data Scraping

Movie data is extracted from the IMDb 2024 movie list using **Selenium**.

### Data Source

IMDb 2024 Movies Page

### Extracted Fields

* Movie Name
* Storyline (Plot Summary)

### Storage Format

The scraped data is stored in a **CSV file** for further processing.

### Dataset Structure

| Column Name | Description               |
| ----------- | ------------------------- |
| Movie Name  | Title of the movie        |
| Storyline   | Plot summary of the movie |

---

## 2. Data Preprocessing

### Text Cleaning

The storyline text undergoes preprocessing using NLP techniques:

* Removing punctuation
* Removing stopwords
* Lowercasing text
* Removing unnecessary characters

### Tokenization

The storyline text is tokenized to prepare it for vectorization.

---

## 3. Text Representation

To analyze storyline similarity, the text is converted into numerical vectors using:

* **TF-IDF Vectorizer**
* **Count Vectorizer**

These techniques convert textual information into machine-readable format.

---

## 4. Cosine Similarity Calculation

Cosine Similarity measures the similarity between movie storylines by calculating the angle between two vectors.

Higher similarity scores indicate more similar storylines.

The similarity scores are used to **rank movies and generate recommendations**.

---

## 5. Recommendation System

### Algorithm

* TF-IDF / Count Vectorizer
* Cosine Similarity

### Process

1. User inputs a movie storyline
2. The system preprocesses the text
3. The storyline is vectorized
4. Cosine similarity is calculated with existing movie storylines
5. The **top 5 most similar movies** are returned

---

# Streamlit Web Application

## Features

* Interactive user interface
* User storyline input field
* Displays top 5 recommended movies
* Shows movie titles and storylines
* Dynamic and easy-to-use interface

### User Workflow

1. User enters a storyline in the Streamlit app.
2. The system processes the text.
3. Similarity scores are calculated.
4. The app displays the **top 5 recommended movies**.

---

# Dataset

## Source

Scraped IMDb movie data for **2024 movies**.

## Dataset Format

CSV File

### Columns

| Column     | Description        |
| ---------- | ------------------ |
| Movie Name | Movie title        |
| Storyline  | Movie plot summary |

---

# Project Structure

```
IMDB-Movie-Recommendation-System
│
├── data
│   └── imdb_movies_2024.csv
│
├── scraping
│   └── imdb_scraper.py
│
├── recommendation
│   └── movie_recommender.py
│
├── app
│   └── streamlit_app.py
│
├── notebooks
│   └── data_analysis.ipynb
│
├── README.md
└── requirements.txt
```

---

# Technologies Used

## Programming Language

Python

## Libraries and Tools

### Web Scraping

* Selenium

### Natural Language Processing

* NLTK
* SpaCy
* Scikit-learn

### Machine Learning

* TF-IDF Vectorizer
* Count Vectorizer
* Cosine Similarity

### Data Processing

* Pandas
* NumPy

### Visualization

* Matplotlib
* Seaborn
* Streamlit

### Development Environment

* VS Code
* Python Virtual Environment

---

# Installation and Setup

## Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/imdb-movie-recommendation-system.git
cd imdb-movie-recommendation-system
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 3: Run the Scraper

```bash
python imdb_scraper.py
```

This will generate the dataset CSV file.

## Step 4: Run the Streamlit Application

```bash
streamlit run streamlit_app.py
```

---

# Example Use Case

### User Input

```
A young wizard begins his journey at a magical school where he makes friends and enemies while facing dark forces.
```

### System Output

Top 5 Recommended Movies:

1. **The Wizard’s Journey**
   Storyline: A boy discovers magical abilities and confronts a powerful sorcerer.

2. **The Magic Academy**
   Storyline: A young student navigates life in a magical school filled with danger.

3. **The Dark Sorcerer**
   Storyline: A hero faces an ancient sorcerer threatening the magical world.

4. **Mystic Realm**
   Storyline: A magical kingdom is protected by a young wizard learning his powers.

5. **Spellbound Adventure**
   Storyline: A young mage must stop a dark magical uprising.

---

# Project Deliverables

* Scraped **IMDb movie dataset (CSV)**
* **Selenium Scraper Script**
* **NLP and Recommendation Engine**
* **Streamlit Web Application**
* **GitHub Repository**
* **Project Documentation**

---

# Coding Standards

The project follows **Python PEP 8 Coding Standards** for clean and maintainable code.

Reference:
https://www.python.org/dev/peps/pep-0008/

---

# GitHub Requirements

* Repository must be **public**
* Include **README documentation**
* Maintain **clean and modular code**
* Include project workflow and execution steps
* Follow proper version control practices

---

# Evaluation Metrics

### Maintainability

The codebase is structured and modular, allowing easy maintenance and scalability.

### Portability

The project runs consistently across different operating systems.

### Documentation

Clear documentation ensures ease of understanding and future improvements.

---

# Future Improvements

* Add **movie genre filtering**
* Improve recommendation accuracy using **advanced ML models**
* Deploy the application on **Streamlit Cloud**
* Integrate **real-time movie APIs**
* Add **user-based recommendation systems**

---

# Author

Jayanth Jeffrey

---

# License

This project is for educational and academic purposes.
