import faiss
import numpy as np
import os
from sentence_transformers import SentenceTransformer
import pickle

# Configuration
MODEL_NAME = 'all-MiniLM-L6-v2'  # Pre-trained model for embeddings
BOOKS_CSV = 'books.csv'
INDEX_FILE = 'books_faiss.index'
EMBEDDINGS_FILE = 'book_embeddings.pkl'
METADATA_FILE = 'book_metadata.pkl'

# build the FAISS index
def build_faiss_index():
    # Load the pre-trained model
    model = SentenceTransformer(MODEL_NAME)

    # Load book data
    import pandas as pd
    books_df = pd.read_csv(BOOKS_CSV)

    # Generate embeddings for book titles and authors
    book_texts = (books_df['title'] + ' ' + books_df['author']).tolist()
    embeddings = model.encode(book_texts, convert_to_numpy=True)

    # Create a FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    # Save the FAISS index
    faiss.write_index(index, INDEX_FILE)

    # Save embeddings and metadata
    with open(EMBEDDINGS_FILE, 'wb') as f:
        pickle.dump(embeddings, f)
    
    metadata = books_df.to_dict(orient='records')
    with open(METADATA_FILE, 'wb') as f:
        pickle.dump(metadata, f)

    print(f"FAISS index built and saved to {INDEX_FILE}")
    print(f"Embeddings saved to {EMBEDDINGS_FILE}")
    print(f"Metadata saved to {METADATA_FILE}")

if __name__ == "__main__":
    build_faiss_index()
