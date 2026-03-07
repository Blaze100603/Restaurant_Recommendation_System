import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import re

# Download NLTK data
nltk.download('punkt')
nltk.download('stopwords')

def preprocess_text(text):
    """
    Preprocess the storyline text: lowercase, remove punctuation, remove stop words, tokenize.
    """
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word not in stop_words]
    return ' '.join(tokens)

def preprocess_data(csv_file='movies_2024.csv'):
    """
    Load data, preprocess storylines, vectorize with TF-IDF, save vectorizer and vectors.
    """
    df = pd.read_csv(csv_file)
    df['Processed_Storyline'] = df['Storyline'].apply(preprocess_text)
    
    # Vectorize
    vectorizer = TfidfVectorizer(max_features=5000)
    tfidf_matrix = vectorizer.fit_transform(df['Processed_Storyline'])
    
    # Save
    with open('vectorizer.pkl', 'wb') as f:
        pickle.dump(vectorizer, f)
    with open('tfidf_matrix.pkl', 'wb') as f:
        pickle.dump(tfidf_matrix, f)
    df.to_csv('processed_movies.csv', index=False)
    
    print("Preprocessing complete. Files saved: vectorizer.pkl, tfidf_matrix.pkl, processed_movies.csv")

if __name__ == "__main__":
    preprocess_data()