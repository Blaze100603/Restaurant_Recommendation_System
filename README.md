# Movie Recommendation System

This project scrapes movie data from IMDb for 2024, preprocesses the storylines using NLP, and provides movie recommendations based on storyline similarity using Cosine Similarity.

## Features

- **Data Scraping**: Extracts movie names and storylines from IMDb using Selenium.
- **NLP Preprocessing**: Cleans and vectorizes text using TF-IDF.
- **Recommendation Engine**: Calculates similarity and recommends top 5 movies.
- **Interactive UI**: Streamlit app for user input and recommendations.

## Installation

1. Clone the repository:
   ```
   git clone <your-repo-url>
   cd Movie_Recommendation
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Download SpaCy model (if using SpaCy):
   ```
   python -m spacy download en_core_web_sm
   ```

## Usage

1. **Scrape Data**:
   ```
   python scraper.py
   ```
   This will create `movies_2024.csv`.

2. **Preprocess Data**:
   ```
   python preprocess.py
   ```
   This will create `processed_movies.csv`, `vectorizer.pkl`, `tfidf_matrix.pkl`.

3. **Run Streamlit App**:
   ```
   streamlit run app.py
   ```
   Open the provided URL in your browser.

## Project Structure

- `scraper.py`: Scrapes IMDb data.
- `preprocess.py`: Preprocesses text and vectorizes.
- `recommendation.py`: Computes recommendations.
- `app.py`: Streamlit interface.
- `requirements.txt`: Python dependencies.
- `movies_2024.csv`: Scraped data.
- `processed_movies.csv`: Processed data.

## Evaluation Metrics

- **Maintainable**: Modular code structure.
- **Portable**: Works on any OS with Python.
- **GitHub**: Public repo with proper README.

## License

MIT License