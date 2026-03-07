import streamlit as st
from recommendation import get_recommendations

st.title("Movie Recommendation System")
st.write("Enter a movie storyline to get recommendations based on similarity.")

input_storyline = st.text_area("Movie Storyline", height=150)

if st.button("Get Recommendations"):
    if input_storyline.strip():
        recs = get_recommendations(input_storyline)
        st.subheader("Top 5 Recommended Movies:")
        for i, rec in enumerate(recs, 1):
            st.write(f"**{i}. {rec['Movie Name']}** (Similarity: {rec['Similarity']:.2f})")
            st.write(f"Storyline: {rec['Storyline']}")
            st.write("---")
    else:
        st.error("Please enter a storyline.")