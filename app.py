from fastapi import FastAPI
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
import os
import pickle

from dotenv import load_dotenv
load_dotenv()

# Initialize FastAPI app
app = FastAPI()

# Load book metadata
with open("book_metadata.pkl", "rb") as f:
    book_metadata = pickle.load(f)

books_df = pd.DataFrame(book_metadata)

# Load popularity scores
with open("popularity.pkl", "rb") as f:
    popularity_df = pickle.load(f)

popularity_dict = dict(zip(popularity_df['book_id'], popularity_df['pop_score']))
books_df['pop_score'] = books_df['book_id'].map(popularity_dict).fillna(0.0)

# Load category boost scores
with open("category_boost.pkl", "rb") as f:
    category_boost = pickle.load(f)

category_boost = {k: v for k, v in category_boost.items() if v > 0.0}
books_df['cat_boost'] = books_df['category'].map(category_boost).fillna(0.0)
books_df['final_score'] = books_df['pop_score'] * (1 + books_df['cat_boost'])
books_df = books_df.sort_values(by='final_score', ascending=False)
top_books = books_df.head(100).to_dict(orient='records')

# Initialize Google Generative AI model
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
chat_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
prompt_template = ChatPromptTemplate.from_template(
    "You are a helpful library assistant. Provide concise and informative answers based on the following book information:\n"
    "{book_info}\n"
    "User question: {question}\n"
    "Answer:"
)

@app.get("/recommendations")
def get_recommendations():
    return top_books

@app.post("/ask")
def ask_question(question: str):
    book_info = "\n".join([f"- {book['title']} by {book['author']} ({book['category']})" for book in top_books])
    prompt = prompt_template.format_prompt(book_info=book_info, question=question)
    response = chat_model.invoke(prompt.to_string())
    return {"answer": response.content}

# run the app with: uvicorn app:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

