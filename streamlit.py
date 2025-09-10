# streamlit_app.py
import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Smart Campus Library", page_icon="📚")

st.title("📚 Smart Campus Library")

tab1, tab2 = st.tabs(["✨ Rekomendasi Buku", "💬 Tanya AI"])

# --- Tab 1: Rekomendasi Buku ---
with tab1:
    st.subheader("Top Rekomendasi Buku")
    if st.button("Ambil rekomendasi"):
        try:
            resp = requests.get(f"{API_URL}/recommendations")
            if resp.status_code == 200:
                books = resp.json()
                for book in books:
                    st.markdown(
                        f"**{book['title']}** — {book['author']}  \n"
                        f"Kategori: {book['category']} | Skor: {book['final_score']:.3f}"
                    )
                    st.divider()
            else:
                st.error("Gagal ambil rekomendasi dari API.")
        except Exception as e:
            st.error(f"Error: {e}")

# --- Tab 2: Tanya AI ---
with tab2:
    st.subheader("Tanya AI Library Assistant")
    question = st.text_input("Pertanyaan kamu:")
    if st.button("Tanya AI"):
        if question.strip():
            try:
                resp = requests.post(
                    f"{API_URL}/ask",
                    params={"question": question}
                )
                if resp.status_code == 200:
                    answer = resp.json().get("answer", "")
                    st.success(answer)
                else:
                    st.error("Gagal dapat jawaban dari API.")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Tolong masukkan pertanyaan dulu 🙏")
