import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
from preprocess import preprocess_text

def get_recommendations(input_storyline, top_n=5):
    """
    Get top N movie recommendations based on storyline similarity.
    """
    # Load data
    df = pd.read_csv('processed_movies.csv')
    with open('vectorizer.pkl', 'rb') as f:
        vectorizer = pickle.load(f)
    with open('tfidf_matrix.pkl', 'rb') as f:
        tfidf_matrix = pickle.load(f)
    
    # Preprocess input
    processed_input = preprocess_text(input_storyline)
    
    # Vectorize input
    input_vector = vectorizer.transform([processed_input])
    
    # Compute similarities
    similarities = cosine_similarity(input_vector, tfidf_matrix).flatten()
    
    # Get top N indices
    top_indices = similarities.argsort()[-top_n:][::-1]
    
    recommendations = []
    for idx in top_indices:
        recommendations.append({
            'Movie Name': df.iloc[idx]['Movie Name'],
            'Storyline': df.iloc[idx]['Storyline'],
            'Similarity': similarities[idx]
        })
    
    return recommendations

if __name__ == "__main__":
    # Example
    input_story = "A young wizard begins his journey at a magical school where he makes friends and enemies, facing dark forces along the way."
    recs = get_recommendations(input_story)
    for rec in recs:
        print(f"{rec['Movie Name']}: {rec['Similarity']:.2f}")
        print(rec['Storyline'][:100] + "...\n")